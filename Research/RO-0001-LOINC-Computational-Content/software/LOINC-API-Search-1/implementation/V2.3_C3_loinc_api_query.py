#!/usr/bin/env python3
"""C3Atlas LOINC research query utility, v2.3.0 (Python 3.9+).

Run: python3 C3_loinc_api_query.py
Offline screening: --screen-run CHARACTERIZED_RUN_FOLDER
Offline characterization: --characterize-run COMPLETE_RUN_FOLDER
Offline refinement: --refine-run PREVIOUS_V2_RUN_FOLDER
Optional: --queries queries.json --output-dir PATH --page-size 50
Comparison: --baseline PREVIOUS_RUN_FOLDER (or auto-select newest complete sibling).
Use --no-baseline to disable comparison. Open candidate_inventory.html for review.
Query file: [{"id":"name", "scope":"loincs|parts", "query":"...",
              "purpose":"..."}]
Uses certifi automatically when installed; otherwise Python's default TLS trust.
Automatically downloads and caches the matching official release for Part links.
Never stores credentials. All matches are candidates, not adjudicated capabilities.
"""

# Copyright (c) 2026 Knowledge Systems Lab, University of Michigan
# SPDX-License-Identifier: MIT

import argparse
import base64
import csv
import getpass
import hashlib
import html
import io
import zipfile
import json
import platform
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

VERSION = '2.3.0'
QUERY_LIBRARY_VERSION = '2.1.0'
BASE = 'https://loinc.regenstrief.org/searchapi/'
QUERIES = [
    dict(id='method_calculated', scope='loincs', query='Method:Calculated', purpose='Discover calculation-related Methods, including named variants.'),
    dict(id='methodless_candidates', scope='loincs', query='Component:(score OR risk OR index) Methodless:true', purpose='Discover candidate results lacking a Method.'),
    dict(id='method_parts', scope='parts', query='Type:Method DisplayName:Calculated', purpose='Discover calculation-related Method Parts.'),
    dict(id='component_parts', scope='parts', query='Type:Component DisplayName:risk', purpose='Discover risk-related Component Parts.'),
    dict(id='challenge_parts', scope='parts', query='Type:Challenge DisplayName:calculation', purpose='Discover calculation-related Challenge Parts.'),
]


# Previously executed queries remain, for direct comparison to version 1.
for _q in QUERIES:
    _q['verification'] = 'previously_executed_LOINC_2.83_2026-12-09'
BASE_VOCABULARY = ('calculated', 'calculation', 'computed', 'derived', 'estimated',
              'predicted', 'risk', 'probability', 'score', 'index', 'corrected',
              'adjusted', 'normalized', 'ratio', 'difference', 'formula',
              'algorithm', 'model', 'calculator')
ADDED_VOCABULARY = ('inferred', 'inference')
VOCABULARY = BASE_VOCABULARY + ADDED_VOCABULARY
# Added vocabulary is searched in the release table below; retained API queries stay unchanged.
for _field in ('Component', 'Method', 'Description'):
    for _word in BASE_VOCABULARY:
        if _field == 'Method' and _word == 'calculated':
            continue
        QUERIES.append(dict(id=_field.lower() + '_' + _word, scope='loincs',
                            query=_field + ':' + _word,
                            purpose='Discover ' + _word + ' in ' + _field + ' without Method/status restrictions.',
                            verification='experimental_pending_live_checks'))
QUERIES.extend([
    dict(id='input_qualifier', scope='loincs', query='Component:"for peak half-time calculation"', purpose='Discover explicitly qualified computational inputs.'),
    dict(id='instrument_bcrat', scope='loincs', query='Component:"Breast Cancer Risk Assessment Tool"', purpose='Instrument positive control via Component.'),
    dict(id='named_method_bcrat', scope='loincs', query='Method:BCRAT', purpose='Discover a named Method lacking calculated.'),
    dict(id='formula_concentration', scope='loincs', query='Formula:Concentration', purpose='Discover formulas containing concentration.'),
    dict(id='formula_loinc', scope='loincs', query='Formula:LOINC', purpose='Discover formula text referencing LOINC.'),
])
for _q in QUERIES:
    _q.setdefault('verification', 'experimental_pending_live_checks')

# Each field receives a known positive and a deliberately nonmatching negative.
# These test field behavior, not the precision/recall of every vocabulary query.
CONTROL_TESTS = [
    ('method_positive', 'loincs', '90802-0 Method:Calculated', '90802-0'),
    ('method_negative', 'loincs', '90802-0 Method:BCRAT', None),
    ('component_positive', 'loincs', '90802-0 Component:"medication volume of distribution"', '90802-0'),
    ('component_negative', 'loincs', '90802-0 Component:zzzxqnonmatchingtoken', None),
    ('description_positive', 'loincs', '90802-0 Description:concentration', '90802-0'),
    ('description_negative', 'loincs', '90802-0 Description:zzzxqnonmatchingtoken', None),
    ('formula_positive', 'loincs', '90802-0 Formula:Concentration', '90802-0'),
    ('formula_negative', 'loincs', '90802-0 Formula:zzzxqnonmatchingtoken', None),
    ('methodless_positive', 'loincs', '24125-7 Methodless:true', '24125-7'),
    ('methodless_negative', 'loincs', '90802-0 Methodless:true', None),
    ('part_positive', 'parts', 'LP6165-7 Type:Method DisplayName:Calculated', 'LP6165-7'),
    ('part_negative', 'parts', 'LP6165-7 Type:Challenge', None),
    ('part_display_negative', 'parts', 'LP6165-7 DisplayName:zzzxqnonmatchingtoken', None),
]
DISCOVERY_CONTROLS = ('90802-0', '20276-2', '115636-3', '24125-7')
GROUPS = ('method_mentions_calculated', 'other_method', 'method_empty')


def now():
    return datetime.now(timezone.utc).isoformat()


def save_json(path, value):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temp.replace(path)


def write_csv(path, rows, fields):
    with path.open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v for k, v in row.items()})


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch(opener, url, authorization, output, relative, manifest, timeout, delay):
    """Save all response bodies and record every attempt, including failures."""
    for attempt in range(1, 4):
        entry = dict(url=url, method='GET', started_utc=now(), attempt=attempt,
                     request_headers={'Accept': 'application/json'}, status=None,
                     response_file=None, error=None)
        manifest['requests'].append(entry)
        retry = False
        started = time.monotonic()
        try:
            request = urllib.request.Request(url, headers={'Authorization': authorization, 'Accept': 'application/json'})
            with opener.open(request, timeout=timeout) as response:
                body = response.read()
                entry['status'] = response.status
                entry['content_type'] = response.headers.get('Content-Type')
            path = output / (relative + '_attempt' + str(attempt) + '.json')
            path.write_bytes(body)
            entry['response_file'] = path.name
            entry['sha256'] = hashlib.sha256(body).hexdigest()
            payload = json.loads(body)
            if not isinstance(payload, dict):
                raise ValueError('Expected JSON object')
            return payload
        except urllib.error.HTTPError as exc:
            entry['status'] = exc.code
            body = exc.read()
            path = output / (relative + '_attempt' + str(attempt) + '.error.txt')
            path.write_bytes(body)
            entry['response_file'] = path.name
            entry['sha256'] = hashlib.sha256(body).hexdigest()
            entry['error'] = 'HTTP ' + str(exc.code)
            retry = exc.code in (429, 500, 502, 503, 504) and attempt < 3
            # Respect a numeric Retry-After; stop rather than ignore long waits.
            wait = 2 ** attempt
            hint = exc.headers.get('Retry-After')
            if hint:
                entry['retry_after'] = hint
                if hint.isdigit():
                    wait = max(wait, int(hint))
                    if wait > 60:
                        retry = False
                else:
                    retry = False
            if not retry:
                raise
        except Exception as exc:
            entry['error'] = type(exc).__name__ + ': ' + str(exc)
            raise
        finally:
            entry['ended_utc'] = now()
            entry['duration_seconds'] = round(time.monotonic() - started, 3)
            entry['retry_scheduled'] = retry
            save_json(output / 'run_manifest.json', manifest)
        if retry:
            entry['retry_wait_seconds'] = wait
            time.sleep(wait)
    raise RuntimeError('Retry limit reached')


def collect(query, opener, authorization, output, manifest, args, inventory, hits):
    result = dict(query, status='running', started_utc=now(), pages=0,
                  retrieved_rows=0, unique_records=0, reported_total=None,
                  release=None, errors=[], warnings=[])
    manifest['queries'].append(result)
    key = 'LOINC_NUM' if query['scope'] == 'loincs' else 'PartNumber'
    offset = 0
    seen = set()
    try:
        while True:
            params = dict(query=query['query'], rows=args.page_size, offset=offset,
                          includefiltercounts='true' if offset == 0 else 'false')
            if query['scope'] == 'loincs':
                params['sortorder'] = 'loinc_num'
            url = BASE + query['scope'] + '?' + urllib.parse.urlencode(params)
            payload = fetch(opener, url, authorization, output,
                            query['id'] + '_offset' + str(offset), manifest, args.timeout, args.delay)
            summary = payload.get('ResponseSummary')
            rows = payload.get('Results')
            if not isinstance(summary, dict) or not isinstance(rows, list):
                raise ValueError('Missing ResponseSummary or Results')
            total = summary.get('RecordsFound')
            count = summary.get('RowsReturned')
            if not isinstance(total, int) or total < 0:
                raise ValueError('Invalid RecordsFound')
            if summary.get('StartingOffset') != offset or count != len(rows):
                raise ValueError('Offset or returned-row count mismatch')
            if offset == 0:
                result['reported_total'] = total
                result['release'] = summary.get('LoincVersion')
                if not result['release']:
                    raise ValueError('Missing LOINC release')
            elif total != result['reported_total'] or summary.get('LoincVersion') != result['release']:
                raise ValueError('Total or release changed during pagination')
            page_ids = [r.get(key) if isinstance(r, dict) else None for r in rows]
            if any(not isinstance(i, str) or not i for i in page_ids):
                raise ValueError('Record identifier missing')
            if len(set(page_ids)) != len(page_ids) or seen.intersection(page_ids):
                raise ValueError('Duplicate identifiers across or within pages; completeness cannot be asserted')
            for identifier, row in zip(page_ids, rows):
                identity = (query['scope'], identifier)
                if identity in inventory and inventory[identity]['record'] != row:
                    result['warnings'].append('Content differs across queries for ' + identifier + '; first record retained, raw responses preserve variants.')
                inventory.setdefault(identity, dict(scope=query['scope'], identifier=identifier, query_ids=[], record=row))
                if query['id'] not in inventory[identity]['query_ids']:
                    inventory[identity]['query_ids'].append(query['id'])
                hits.append(dict(query_id=query['id'], scope=query['scope'], identifier=identifier, offset=offset))
            seen.update(page_ids)
            result['pages'] += 1
            result['retrieved_rows'] += len(rows)
            result['unique_records'] = len(seen)
            offset += len(rows)
            print('  ' + query['id'] + ': ' + str(offset) + '/' + str(total), flush=True)
            if offset > total:
                raise ValueError('Retrieved more rows than reported')
            if offset == total:
                if summary.get('Next'):
                    raise ValueError('Next link remains after reported total reached')
                result['status'] = 'complete'
                break
            if not rows:
                raise ValueError('Empty page before total reached')
            next_url = summary.get('Next')
            if not next_url:
                raise ValueError('Missing Next link before total reached')
            parsed = urllib.parse.urlsplit(next_url)
            next_params = urllib.parse.parse_qs(parsed.query)
            if parsed.scheme != 'https' or parsed.netloc != 'loinc.regenstrief.org' or parsed.path != '/searchapi/' + query['scope']:
                raise ValueError('Unexpected Next endpoint')
            if next_params.get('offset') != [str(offset)] or next_params.get('query') != [query['query']]:
                raise ValueError('Unexpected Next query or offset')
            save_json(output / 'run_manifest.json', manifest)
            time.sleep(args.delay)
    except BaseException as exc:
        result['status'] = 'incomplete'
        result['errors'].append(type(exc).__name__ + ': ' + str(exc))
        raise
    finally:
        result['ended_utc'] = now()
        save_json(output / 'run_manifest.json', manifest)


def finish(output, manifest, inventory, hits):
    manifest['ended_utc'] = now()
    releases = sorted({q['release'] for q in manifest['queries'] if q.get('release')})
    manifest['observed_releases'] = releases
    complete = len(manifest['queries']) == len(manifest['planned_queries']) and all(q['status'] == 'complete' for q in manifest['queries'])
    controls_ok = all(t['passed'] for t in manifest.get('verification_tests', [])) and len(manifest.get('verification_tests', [])) == len(CONTROL_TESTS)
    manifest['retrieval_status'] = 'complete' if complete and len(releases) == 1 and controls_ok and manifest.get('part_traversal',{}).get('status') == 'complete' and manifest.get('refinement',{}).get('status') == 'complete' else 'incomplete'
    manifest['status'] = manifest['retrieval_status']
    if len(releases) > 1:
        manifest['warnings'].append('Multiple releases observed across queries.')
    for scope, filename in [('loincs', 'terms'), ('parts', 'parts')]:
        entries = [entry for (kind, _), entry in sorted(inventory.items()) if kind == scope]
        save_json(output / (filename + '.json'), entries)
        flat = [dict(identifier=e['identifier'], query_ids=e['query_ids'], discovery_paths=e.get('discovery_paths',[]), **e['record']) for e in entries]
        fields = ['identifier', 'query_ids'] + sorted({k for row in flat for k in row} - {'identifier', 'query_ids'})
        write_csv(output / (filename + '.csv'), flat, fields)
    write_csv(output / 'query_hits.csv', hits, ['query_id', 'scope', 'identifier', 'offset', 'accepted_pathway'])
    save_json(output / 'run_manifest.json', manifest)
    lines = ['# C3Atlas LOINC API query methods report', '',
             '**Run:** ' + manifest['run_id'], '',
             '**Status:** ' + manifest['status'], '',
             '**Started (UTC):** ' + manifest['started_utc'], '',
             '**Ended (UTC):** ' + manifest['ended_utc'], '',
             '**Local start with timezone offset:** ' + manifest['started_local'], '',
             '**Utility:** ' + VERSION + '; SHA-256 ' + manifest['script_sha256'], '',
             '**LOINC releases observed:** ' + ', '.join(releases), '',
             '## Planned query methods', '',
             'HTTPS GET with Basic Authentication. Credentials and authorization headers are excluded from logs. '
             'Query text is preserved exactly. No status or laboratory exclusions are added. '
             'Language is omitted (server default). Terms use sortorder=loinc_num; Parts use server-default sorting. '
             'Parts sorting stability is not established by this run. Filter counts are requested on the first page only.', '',
             'Page size requested: ' + str(manifest['settings']['page_size']) + '. '
             'Timeout: ' + str(manifest['settings']['timeout']) + ' seconds. '
             'Inter-page/query delay: ' + str(manifest['settings']['delay']) + ' seconds.', '',
             'Up to three attempts for HTTP 429/500/502/503/504; exponential waits of 2^attempt seconds. '
             'Numeric Retry-After is respected up to 60 seconds; longer or date-form values stop the run. '
             'Other errors stop the run. Redirects are not followed. TLS certificate verification remains enabled.', '']
    executed = {q['id']: q for q in manifest['queries']}
    for q in manifest['planned_queries']:
        actual = executed.get(q['id'])
        lines.extend(['### ' + q['id'], '', q['purpose'], '',
                      '- Source: ' + ('official release table (local)' if q.get('mechanism') == 'release_table' else BASE + q['scope']),
                      '- Exact query: `' + q['query'] + '`',
                      '- Execution: ' + (('reused baseline execution; ' if manifest.get('execution_mode') == 'refine_previous_run' and q.get('mechanism') != 'release_table' else '') + actual['status'] if actual else 'not executed')])
        if actual:
            lines.extend(['- Start/end UTC: ' + actual['started_utc'] + ' / ' + actual.get('ended_utc', ''),
                          '- Reported / retrieved / unique: ' + str(actual['reported_total']) + ' / ' + str(actual['retrieved_rows']) + ' / ' + str(actual['unique_records']),
                          '- Pages: ' + str(actual['pages']) + '; release: ' + str(actual['release'])])
            lines.extend('- Error: ' + e for e in actual['errors'])
            lines.extend('- Warning: ' + e for e in actual['warnings'])
        lines.append('')
    lines.extend(['## Processing and completeness', '',
                  'Pagination checks starting offsets, row counts, stable total and release, identifiers, '
                  'Next endpoint/query/offset, and final count reconciliation. A complete query has unique retrieved '
                  'identifiers equal to its reported total and no remaining Next link. This does not establish '
                  'search-strategy recall or a frozen server snapshot.', '',
                  'Deduplication key: (entity scope, original identifier). Terms and Parts remain separate. '
                  'The first record is retained when content differs; differences are flagged and original responses preserved. '
                  'All returned record fields are retained in JSON and CSV; nested CSV values are JSON encoded. '
                  'Description pathways are post-filtered as documented below. No automatic clinical classification is applied. Matches are research candidates.', '',
                  '## Request execution log', '',
                  'Exact request URLs, parameters, UTC timestamps, durations, HTTP statuses, retries, errors, '
                  'response filenames and SHA-256 hashes are in run_manifest.json. Raw responses are preserved beside it.', '',
                  '| Attempt start (UTC) | Status | Attempt | Response file | Error |',
                  '|---|---|---|---|---|'])
    for r in manifest['requests']:
        cells = [r['started_utc'], r['status'], r['attempt'], r['response_file'], r['error']]
        lines.append('| ' + ' | '.join(str(v or '').replace('|', '\\|').replace('\n', ' ') for v in cells) + ' |')
    lines.extend(['', '## Limitations', '',
                  'The query library is exploratory, not an exhaustive computation vocabulary. '
                  'Groups and Answer Lists are not queried. Defaults may change at the server. '
                  'Counts refer to matching LOINC entities, not distinct C3Atlas capabilities. '
                  'Incomplete runs retain partial exports; inspect status before analysis.', ''])
    lines.extend('- ' + w for w in manifest['warnings'])
    (output / 'methods_report.md').write_text('\n'.join(lines), encoding='utf-8')


def method_group(record):
    method = str(record.get('METHOD_TYP') or '').strip()
    if not method:
        return 'method_empty'
    return 'method_mentions_calculated' if 'calculated' in method.casefold() else 'other_method'


def verify_fields(opener, authorization, output, manifest, args):
    print('Checking search fields with positive and negative controls...', flush=True)
    for name, scope, query, expected in CONTROL_TESTS:
        params = dict(query=query, rows=2, offset=0, includefiltercounts='false')
        url = BASE + scope + '?' + urllib.parse.urlencode(params)
        payload = fetch(opener, url, authorization, output, 'verification_' + name,
                        manifest, args.timeout, args.delay)
        summary = payload.get('ResponseSummary', {})
        rows = payload.get('Results', [])
        key = 'LOINC_NUM' if scope == 'loincs' else 'PartNumber'
        returned = [r.get(key) for r in rows if isinstance(r, dict)]
        passed = summary.get('RecordsFound') == (1 if expected else 0)
        passed = passed and (returned == [expected] if expected else not rows)
        manifest['verification_tests'].append(dict(id=name, scope=scope, query=query,
            expected_identifier=expected, expected_count=1 if expected else 0,
            reported_count=summary.get('RecordsFound'), returned_identifiers=returned,
            release=summary.get('LoincVersion'), passed=passed, checked_utc=now()))
        save_json(output / 'run_manifest.json', manifest)
        print('  ' + name + ': ' + ('PASS' if passed else 'FAIL'), flush=True)
        if not passed:
            raise ValueError('Field control failed: ' + name + '; bulk retrieval not started.')
        time.sleep(args.delay)


def load_baseline(args):
    if args.no_baseline:
        return None
    if args.baseline:
        folders = [args.baseline.expanduser().resolve()]
    else:
        folders = sorted(args.output_dir.expanduser().resolve().glob('C3_loinc_*'), reverse=True)
    for folder in folders:
        try:
            raw_manifest = (folder / 'run_manifest.json').read_bytes()
            old = json.loads(raw_manifest)
            if old.get('status') != 'complete':
                if args.baseline:
                    raise ValueError('Explicit baseline is not a complete run.')
                continue
            inventory = {}
            hashes = {'run_manifest.json': hashlib.sha256(raw_manifest).hexdigest()}
            for filename, scope, key in [('terms.json', 'loincs', 'LOINC_NUM'), ('parts.json', 'parts', 'PartNumber')]:
                raw = (folder / filename).read_bytes()
                hashes[filename] = hashlib.sha256(raw).hexdigest()
                entries = json.loads(raw)
                if not isinstance(entries, list):
                    raise ValueError('Baseline inventory is not an array')
                for entry in entries:
                    identity = (entry['scope'], entry['identifier'])
                    if identity[0] != scope or entry['record'].get(key) != identity[1] or identity in inventory:
                        raise ValueError('Invalid or duplicate baseline identifier')
                    inventory[identity] = entry
            print('Comparison baseline:', folder)
            return dict(metadata=dict(path=str(folder), run_id=old.get('run_id'),
                releases=old.get('observed_releases', []), hashes=hashes,
                selection='explicit' if args.baseline else 'newest complete sibling run'),
                inventory=inventory, manifest=old)
        except (OSError, ValueError, KeyError, TypeError):
            if args.baseline:
                raise
            continue
    return None


def safe_review_csv(path, rows, fields):
    # Spreadsheet formula protection is applied only to the review copy.
    # Lossless original records remain in terms.json/parts.json and raw responses.
    clean = []
    for row in rows:
        clean.append({k: ("'" + v if isinstance(v, str) and v.lstrip().startswith(('=', '+', '-', '@')) else v)
                      for k, v in row.items()})
    write_csv(path, clean, fields)


def analysis_exports(output, manifest, inventory, baseline):
    old = baseline['inventory'] if baseline else {}
    changes = []
    comparison_by_id = {}
    for identity in sorted(set(inventory) | set(old)):
        current, previous = inventory.get(identity), old.get(identity)
        if not baseline:
            state = 'baseline_not_provided'
        elif current is None:
            state = 'not_retrieved_this_run' if manifest['retrieval_status'] == 'complete' else 'not_observed_in_partial_run'
        elif previous is None:
            state = 'new_to_inventory'
        else:
            state = 'record_changed' if current['record'] != previous['record'] else 'record_unchanged'
        record = (current or previous)['record']
        changed_fields = sorted(k for k in set(current['record']) | set(previous['record'])
                                if current['record'].get(k) != previous['record'].get(k)) if current and previous else []
        item = dict(scope=identity[0], identifier=identity[1], comparison=state,
                    name=record.get('LONG_COMMON_NAME') or record.get('PartDisplayName', ''),
                    method_group=method_group(record) if identity[0] == 'loincs' else '',
                    changed_fields=changed_fields,
                    previous_query_ids=previous['query_ids'] if previous else [],
                    current_query_ids=current['query_ids'] if current else [],
                    previous_discovery_paths=previous.get('discovery_paths',[]) if previous else [],
                    current_discovery_paths=current.get('discovery_paths',[]) if current else [])
        changes.append(item)
        comparison_by_id[identity] = state
    save_json(output / 'run_comparison.json', dict(baseline=manifest['baseline'],
        current_run=manifest['run_id'], current_retrieval_status=manifest['retrieval_status'],
        caution='Inventory differences may reflect query/release changes; not evidence of LOINC additions/deletions.',
        records=changes))
    write_csv(output / 'run_comparison.csv', changes,
              ['scope', 'identifier', 'name', 'comparison', 'method_group', 'changed_fields', 'previous_query_ids', 'current_query_ids','previous_discovery_paths','current_discovery_paths'])
    rows = []
    for identity, e in sorted(inventory.items()):
        if identity[0] != 'loincs':
            continue
        r = e['record']
        descriptions = [r.get('DefinitionDescription') or '']
        # The review description is exactly DefinitionDescription; API enrichments remain in JSON.
        descriptions = list(dict.fromkeys(d for d in descriptions if d))
        rows.append(dict(loinc=e['identifier'], name=r.get('LONG_COMMON_NAME') or '',
            method_group=method_group(r), comparison=comparison_by_id[identity],
            discovery_routes='; '.join(sorted({p['route'] for p in e.get('discovery_paths',[])})),
            source_parts='; '.join(sorted({p['part_number'] for p in e.get('discovery_paths',[]) if p.get('part_number')})),
            originating_queries='; '.join(sorted({p['query_id'] for p in e.get('discovery_paths',[])})),
            component=r.get('COMPONENT') or '', method=r.get('METHOD_TYP') or '',
            formula=r.get('FORMULA') or '', description='\n\n'.join(descriptions),
            property=r.get('PROPERTY') or '', system=r.get('SYSTEM') or '',
            time=r.get('TIME_ASPCT') or '', scale=r.get('SCALE_TYP') or '',
            units=r.get('EXAMPLE_UCUM_UNITS') or r.get('EXAMPLE_UNITS') or '',
            loinc_class=r.get('CLASS') or '', class_type=r.get('CLASSTYPE'), status=r.get('STATUS') or '',
            panel_type=r.get('PanelType') or '', query_ids='; '.join(e['query_ids']),
            link='https://loinc.org/' + e['identifier'],
            review_relationship='', review_input_evidence='', review_capability_identity='', review_uncertainty='', review_notes=''))
    fields = ['loinc','name','method_group','comparison','discovery_routes','source_parts','originating_queries','component','method','formula','description',
              'property','system','time','scale','units','loinc_class','class_type','status','panel_type',
              'query_ids','link','review_relationship','review_input_evidence','review_capability_identity','review_uncertainty','review_notes']
    safe_review_csv(output / 'candidate_inventory.csv', rows, fields)
    # A self-contained searchable browser view; review edits belong in CSV.
    body = []
    for row in rows:
        e = lambda value: html.escape(str(value or ''))
        detail = ''.join('<p><b>' + e(k) + ':</b> ' + e(row[k]) + '</p>' for k in
                         ('component','method','formula','description','property','system','units','loinc_class','status','query_ids','discovery_routes','source_parts','originating_queries'))
        body.append('<tr data-group="' + e(row['method_group']) + '"><td><a href="' + e(row['link']) + '">' + e(row['loinc']) + '</a></td><td><details><summary>' + e(row['name']) + '</summary>' + detail + '</details></td><td>' + e(row['method_group']) + '</td><td>' + e(row['comparison']) + '</td></tr>')
    page = '''<!doctype html><html lang="en"><meta charset="utf-8"><title>C3Atlas Candidate LOINC Records</title>
<style>body{font:16px system-ui;margin:2rem;color:#183042}input,select{padding:.6rem;margin:.3rem}table{border-collapse:collapse;width:100%}th,td{padding:.7rem;border-bottom:1px solid #ccd6de;text-align:left;vertical-align:top}th{background:#eaf1f5;position:sticky;top:0}summary{cursor:pointer}p{white-space:pre-wrap;max-width:70rem}a{color:#075b9d}</style>
<h1>Candidate LOINC Records Inventory</h1><p>Research candidates, not confirmed capabilities. Expand a name for source fields. Use candidate_inventory.csv for review notes.</p>
<input id="search" placeholder="Search any displayed source field" size="48"><select id="group"><option value="">All Method groups</option><option>method_mentions_calculated</option><option>other_method</option><option>method_empty</option></select><span id="count"></span>
<table><thead><tr><th>LOINC</th><th>Name / details</th><th>Method group</th><th>Comparison</th></tr></thead><tbody>''' + ''.join(body) + '''</tbody></table>
<script>const rows=[...document.querySelectorAll('tbody tr')],s=document.getElementById('search'),g=document.getElementById('group');function filter(){let n=0;for(const r of rows){const ok=(!g.value||r.dataset.group===g.value)&&r.textContent.toLowerCase().includes(s.value.toLowerCase());r.hidden=!ok;if(ok)n++}document.getElementById('count').textContent=n+' of '+rows.length+' records'}s.addEventListener('input',filter);g.addEventListener('change',filter);filter()</script></html>'''
    (output / 'candidate_inventory.html').write_text(page, encoding='utf-8')
    contributions = []
    query_sets = {}
    prior_seen = set()
    for q in manifest['planned_queries']:
        if q.get('role') == 'linked_term_retrieval':
            continue
        found = {identity for identity, entry in inventory.items() if q['id'] in entry['query_ids']}
        query_sets[q['id']] = found
        item = dict(query_id=q['id'], scope=q['scope'], retrieved=len(found),
                    additional_in_query_order=len(found - prior_seen),
                    exclusive_to_query=sum(len(inventory[i]['query_ids']) == 1 for i in found),
                    new_vs_baseline=len(found - set(old)) if baseline else '',
                    query_status=next((x['status'] for x in manifest['queries'] if x['id']==q['id']), 'not_executed'))
        for group in GROUPS:
            subset = {i for i in found if i[0] == 'loincs' and method_group(inventory[i]['record']) == group}
            item[group] = len(subset)
            item[group + '_new_vs_baseline'] = len(subset - set(old)) if baseline else ''
        contributions.append(item)
        prior_seen.update(found)
    write_csv(output / 'query_productivity.csv', contributions, list(contributions[0]) if contributions else ['query_id'])
    overlaps = []
    ids = list(query_sets)
    for i, left in enumerate(ids):
        for right in ids[i+1:]:
            if next(q['scope'] for q in manifest['planned_queries'] if q['id']==left) != next(q['scope'] for q in manifest['planned_queries'] if q['id']==right):
                continue
            overlaps.append(dict(query_a=left,query_b=right,shared_records=len(query_sets[left]&query_sets[right])))
    write_csv(output / 'query_overlap.csv', overlaps, ['query_a','query_b','shared_records'])
    regression = [dict(identifier=code, found=('loincs',code) in inventory,
                       discovery_query_ids=sorted({p['query_id'] for p in inventory.get(('loincs',code),{}).get('discovery_paths',[])})) for code in DISCOVERY_CONTROLS]
    manifest['discovery_controls'] = regression
    manifest['discovery_status'] = 'passed' if all(x['found'] for x in regression) else 'needs_review'
    if manifest['retrieval_status'] == 'complete' and manifest['discovery_status'] != 'passed':
        manifest['status'] = 'needs_review'
    manifest['inventory_counts'] = dict(terms=len(rows), parts=sum(i[0]=='parts' for i in inventory),
        method_groups={g:sum(r['method_group']==g for r in rows) for g in GROUPS})
    manifest['outputs'] = ['candidate_inventory.csv','candidate_inventory.html','query_productivity.csv',
        'query_overlap.csv','run_comparison.json','run_comparison.csv','terms.json','parts.json',
        'terms.csv','parts.csv','query_hits.csv','queries.json','utility_source.py','methods_report.md','run_manifest.json']
    save_json(output / 'run_manifest.json', manifest)
    report_path = output / 'methods_report.md'
    report = report_path.read_text().replace('**Status:** ' + manifest['retrieval_status'], '**Status:** ' + manifest['status'])
    lines = ['','## Query verification and discovery controls','',
             'Library version: ' + QUERY_LIBRARY_VERSION + '; query-library SHA-256: ' + manifest['query_library_sha256'], '',
             'Field controls run before bulk retrieval; a failure stops execution. Successful field tests and HTTP responses '
             'do not establish clinical relevance, exhaustive recall, or every query operator\'s semantics. '
             'Control requests never add records to the inventory. Linked-term identifier retrieval is derived only from actual Part-link rows. Original experimental labels remain in queries.json; '
             'execution evidence is recorded separately in the manifest.', '',
             '| Field test | Result |','|---|---|']
    lines += ['| ' + t['id'] + ' | ' + ('PASS' if t['passed'] else 'FAIL') + ' |' for t in manifest['verification_tests']]
    lines += ['', 'Discovery regression checks (direct queries or authoritative Part links):', '']
    lines += ['- ' + t['identifier'] + ': ' + ('found via ' + ', '.join(t['discovery_query_ids']) if t['found'] else 'NOT FOUND') for t in regression]
    lines += ['', '## Inventory and comparison', '',
              'Counts: ' + json.dumps(manifest['inventory_counts']), '',
              'Baseline: ' + (baseline['metadata']['path'] if baseline else 'none; no new/absent claims are made.'), '',
              'The executed utility is preserved as utility_source.py. Baseline hashes, release and run ID are in the manifest. Comparison uses (scope, identifier). '
              'Source-field changes and discovery-query changes are recorded separately. Absence means not retrieved '
              'under this run\'s queries, not deletion from LOINC. Partial runs cannot establish absence. '
              'Different release/query libraries can affect comparisons.', '',
              'Method groups use returned METHOD_TYP: empty; populated containing calculated (case-insensitive substring); '
              'other populated Method. These labels are not clinical classifications.', '',
              'query_productivity.csv reports unique-per-query, exclusive-to-query, order-dependent additional records, '
              'new-versus-baseline records and Method groups. query_overlap.csv reports pairwise intersections. '
              'All productivity results are provisional if the run is incomplete.', '',
              'candidate_inventory.csv is a review copy with blank review columns; existing reviewer notes are not migrated. '
              'Leading spreadsheet formula characters are escaped in this copy. Original JSON retains exact source values. '
              'candidate_inventory.html is a searchable read-only view. No new clinical classifications are inferred.', '',
              'Part-to-Term traversal uses release-matched official identifier link files; see the Part-to-Term discovery section.', '']
    report_path.write_text(report + '\n'.join(lines), encoding='utf-8')


# Exact associations come from release-matched official link files, never names.
PART_LINK_CONTROLS = [('LP453185-3', '115636-3'), ('LP71933-3', '20276-2')]
DOWNLOAD_BASE = 'https://loinc.regenstrief.org/api/v1/Loinc'
BUILD = '2.3.0-screening-1'


def file_digest(path, algorithm='sha256'):
    digest = hashlib.new(algorithm)
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def release_archive(opener, authorization, output, manifest, args, release):
    """Cache the authenticated, version-specific official release and verify MD5."""
    if not re.fullmatch(r'[0-9]+\.[0-9]+', release):
        raise ValueError('Unexpected release identifier')
    cache = output.parent / 'loinc_release_cache'
    cache.mkdir(exist_ok=True)
    archive = cache / ('Loinc_' + release + '.zip')
    metadata_path = cache / ('Loinc_' + release + '.metadata.json')
    if archive.exists() and metadata_path.exists():
        metadata = json.loads(metadata_path.read_text())
        expected = metadata.get('downloadMD5Hash', '').lower()
        if metadata.get('version') == release and re.fullmatch(r'[a-f0-9]{32}', expected) and file_digest(archive, 'md5') == expected:
            source = dict(version=release, archive_path=str(archive), cache_reused=True,
                          sha256=file_digest(archive), md5=expected, bytes=archive.stat().st_size,
                          metadata=metadata, checked_utc=now())
            manifest['part_traversal']['release_source'] = source
            save_json(output / 'release_metadata.json', metadata)
            return archive
        raise ValueError('Cached LOINC release failed integrity/version validation; remove the invalid cache files before retrying.')
    url = DOWNLOAD_BASE + '?' + urllib.parse.urlencode({'version': release})
    metadata = fetch(opener, url, authorization, output, 'release_metadata', manifest, args.timeout, args.delay)
    if metadata.get('version') != release:
        raise ValueError('Download API release differs from Search API release')
    download_url = metadata.get('downloadUrl', '')
    parsed = urllib.parse.urlsplit(download_url)
    if (parsed.scheme != 'https' or parsed.netloc != 'loinc.regenstrief.org'
            or parsed.path.rstrip('/') != '/api/v1/Loinc/Download'
            or urllib.parse.parse_qs(parsed.query).get('version') != [release]):
        raise ValueError('Unexpected official download URL; credentials will not be forwarded')
    expected = metadata.get('downloadMD5Hash', '').lower()
    if not re.fullmatch(r'[a-f0-9]{32}', expected):
        raise ValueError('Official download MD5 missing or malformed')
    print('Downloading official LOINC ' + release + ' release once for exact Part links (may take several minutes)...', flush=True)
    attempt = dict(url=download_url, method='GET', started_utc=now(), attempt=1,
                   request_headers={'Accept':'application/zip'}, status=None, response_file=None,
                   error=None, retry_scheduled=False)
    manifest['requests'].append(attempt)
    temporary = archive.with_suffix('.partial')
    started = time.monotonic()
    try:
        request = urllib.request.Request(download_url, headers={'Authorization':authorization, 'Accept':'application/zip'})
        with opener.open(request, timeout=max(args.timeout, 120)) as response, temporary.open('wb') as target:
            attempt['status'] = response.status
            attempt['content_type'] = response.headers.get('Content-Type')
            size, last_print = 0, time.monotonic()
            while True:
                block = response.read(1024 * 1024)
                if not block:
                    break
                target.write(block)
                size += len(block)
                if time.monotonic() - last_print > 10:
                    print('  Downloaded ' + str(size // (1024*1024)) + ' MiB', flush=True)
                    last_print = time.monotonic()
        if file_digest(temporary, 'md5') != expected:
            raise ValueError('Official release checksum mismatch')
        if not zipfile.is_zipfile(temporary):
            raise ValueError('Official release response is not a ZIP')
        temporary.replace(archive)
        save_json(metadata_path, metadata)
        save_json(output / 'release_metadata.json', metadata)
        attempt['response_file'] = str(archive)
        attempt['sha256'] = file_digest(archive)
        manifest['part_traversal']['release_source'] = dict(version=release,
            archive_path=str(archive), cache_reused=False, sha256=attempt['sha256'],
            md5=expected, bytes=archive.stat().st_size, metadata=metadata, checked_utc=now())
        return archive
    except BaseException as exc:
        attempt['error'] = type(exc).__name__ + ': ' + str(exc)
        if isinstance(exc, urllib.error.HTTPError):
            attempt['status'] = exc.code
        if temporary.exists():
            temporary.unlink()
        raise
    finally:
        attempt['ended_utc'] = now()
        attempt['duration_seconds'] = round(time.monotonic() - started, 3)
        save_json(output / 'run_manifest.json', manifest)


def read_part_links(archive, selected_parts, stage):
    """Read both authoritative CSVs, retaining the source row for each exact edge."""
    wanted = ('LoincPartLink_Primary.csv', 'LoincPartLink_Supplementary.csv')
    edges, seen, controls = [], set(), set()
    source_files = []
    with zipfile.ZipFile(archive) as bundle:
        for filename in wanted:
            matching = [n for n in bundle.namelist() if n.split('/')[-1].casefold() == filename.casefold()]
            if len(matching) != 1:
                raise ValueError('Expected exactly one ' + filename + ' in release ZIP')
            member = matching[0]
            digest = hashlib.sha256()
            with bundle.open(member) as binary:
                for block in iter(lambda: binary.read(1024*1024), b''):
                    digest.update(block)
            source_files.append(dict(member=member, sha256=digest.hexdigest()))
            with bundle.open(member) as binary, io.TextIOWrapper(binary, encoding='utf-8-sig', newline='') as text:
                reader = csv.DictReader(text)
                required = {'LoincNumber','PartNumber','PartTypeName','LinkTypeName'}
                if not required.issubset(reader.fieldnames or []):
                    raise ValueError('Unexpected link CSV columns in ' + member)
                for number, row in enumerate(reader, start=1):
                    part, code = row['PartNumber'], row['LoincNumber']
                    pair = (part,code)
                    if pair in PART_LINK_CONTROLS:
                        controls.add(pair)
                    if part not in selected_parts:
                        continue
                    if not re.fullmatch(r'LP\d+-\d', part) or not re.fullmatch(r'\d+-\d', code):
                        raise ValueError('Malformed identifier in official Part link row')
                    code_system = row.get('PartCodeSystem')
                    if code_system and code_system != 'http://loinc.org':
                        continue
                    signature = (member,part,code,row['LinkTypeName'],row.get('Property') or row.get('PropertyName'),row['PartTypeName'])
                    if signature in seen:
                        continue
                    seen.add(signature)
                    edges.append(dict(part_number=part, loinc_number=code,
                        part_type=row['PartTypeName'], link_type=row['LinkTypeName'],
                        property=row.get('Property') or row.get('PropertyName') or '',
                        source_member=member, source_record_number=number, source_row=row,
                        discovery_query_ids=list(selected_parts[part]['query_ids'])))
    stage['source_files'] = source_files
    stage['association_controls'] = [dict(part_number=p,loinc_number=c,passed=(p,c) in controls)
                                     for p,c in PART_LINK_CONTROLS]
    if any(not c['passed'] for c in stage['association_controls']):
        raise ValueError('Release Part-link control failed: BCRAT or Challenge association missing')
    return edges


def attach_paths(inventory, manifest):
    """Keep actual retrieval query IDs distinct from Part-origin discovery IDs."""
    retrieval_ids = {q['id'] for q in manifest['planned_queries'] if q.get('role') == 'linked_term_retrieval'}
    for (scope,code), entry in inventory.items():
        if scope != 'loincs':
            continue
        paths = entry.setdefault('discovery_paths', [])
        for query_id in entry['query_ids']:
            if query_id not in retrieval_ids:
                path = dict(route='direct_query',query_id=query_id)
                if path not in paths:
                    paths.append(path)
    for edge in manifest.get('part_traversal',{}).get('edges',[]):
        entry = inventory.get(('loincs',edge['loinc_number']))
        if entry is None:
            continue
        for query_id in edge['discovery_query_ids']:
            path = dict(route='part_link',query_id=query_id,part_number=edge['part_number'],
                        link_type=edge['link_type'],property=edge['property'],
                        source_member=edge['source_member'],source_record_number=edge['source_record_number'])
            if path not in entry['discovery_paths']:
                entry['discovery_paths'].append(path)


def expand_parts(opener, authorization, output, manifest, args, inventory, hits):
    stage = manifest['part_traversal']
    stage.update(status='running',started_utc=now(),edges=[],errors=[])
    try:
        releases = {q['release'] for q in manifest['queries'] if q.get('release')}
        if len(releases) != 1:
            raise ValueError('Part traversal requires one consistent Search API release')
        release = next(iter(releases))
        stage['release'] = release
        parts = {code:e for (scope,code),e in inventory.items() if scope=='parts'}
        stage['discovered_parts'] = len(parts)
        stage['direct_term_ids'] = sorted(code for scope,code in inventory if scope=='loincs')
        if not parts:
            raise ValueError('No Parts discovered; cannot complete required Part traversal')
        archive = release_archive(opener, authorization, output, manifest, args, release)
        stage['edges'] = read_part_links(archive, parts, stage)
        linked = {edge['loinc_number'] for edge in stage['edges']}
        direct = set(stage['direct_term_ids'])
        missing = sorted(linked-direct)
        stage['linked_term_count'] = len(linked)
        stage['additional_term_ids'] = missing
        linked_parts = {edge['part_number'] for edge in stage['edges']}
        stage['parts_with_no_links'] = sorted(set(parts)-linked_parts)
        print('Part links: ' + str(len(linked)) + ' associated Terms; ' + str(len(missing)) + ' additional Terms to retrieve.', flush=True)
        # Derived requests are recorded separately and added to executed-query plan.
        for offset in range(0,len(missing),20):
            batch = missing[offset:offset+20]
            query = dict(id='part_link_fetch_' + str(offset//20+1),scope='loincs',
                query='LOINC:(' + ' OR '.join(batch) + ')',
                purpose='Retrieve exact Terms discovered through official Part-link rows.',
                role='linked_term_retrieval', expected_ids=batch,
                verification='identifier association from release-matched official CSV')
            if any(q['id']==query['id'] for q in manifest['planned_queries']):
                raise ValueError('Reserved part_link_fetch_ query ID collision')
            manifest['planned_queries'].append(query)
            collect(query,opener,authorization,output,manifest,args,inventory,hits)
            returned = {h['identifier'] for h in hits if h['query_id']==query['id']}
            if returned != set(batch) or manifest['queries'][-1]['release'] != release:
                manifest['queries'][-1]['status']='incomplete'
                raise ValueError('Linked-term lookup did not return exactly the expected IDs/release')
            time.sleep(args.delay)
        stage['path_controls'] = []
        for part,code in PART_LINK_CONTROLS:
            applicable = part in parts
            expected_query = 'component_parts' if part == 'LP453185-3' else 'challenge_parts'
            if not applicable and any(q['id'] == expected_query and q['query'] == ('Type:Component DisplayName:risk' if part == 'LP453185-3' else 'Type:Challenge DisplayName:calculation') for q in manifest['planned_queries']):
                raise ValueError('Expected control Part was not discovered: ' + part)
            passed = applicable and any(e['part_number']==part and e['loinc_number']==code for e in stage['edges']) and ('loincs',code) in inventory
            stage['path_controls'].append(dict(part_number=part,loinc_number=code,
                applicable=applicable,passed=passed if applicable else None))
            if applicable and not passed:
                raise ValueError('Part-to-Term end-to-end control failed for ' + part)
        if not linked.issubset({code for scope,code in inventory if scope=='loincs'}):
            raise ValueError('Some associated Terms remain unretrieved')
        stage['status']='complete'
    except BaseException as exc:
        stage['status']='incomplete'
        stage['errors'].append(type(exc).__name__ + ': ' + str(exc))
        raise
    finally:
        stage['ended_utc']=now()
        attach_paths(inventory,manifest)
        save_json(output/'run_manifest.json',manifest)


def export_part_provenance(output, manifest, inventory, baseline):
    stage = manifest.get('part_traversal',{})
    edges = stage.get('edges',[])
    save_json(output/'part_term_links.json',edges)
    write_csv(output/'part_term_links.csv',edges,
        ['part_number','loinc_number','part_type','link_type','property','discovery_query_ids','source_member','source_record_number','source_row'])
    paths = [dict(loinc_number=code,**path) for (scope,code),entry in inventory.items() if scope=='loincs'
             for path in entry.get('discovery_paths',[])]
    write_csv(output/'discovery_paths.csv',paths,
        ['loinc_number','route','query_id','part_number','link_type','property','source_member','source_record_number'])
    direct = set(stage.get('direct_term_ids',[]))
    old = baseline['inventory'] if baseline else {}
    rows=[]
    for q in manifest['planned_queries']:
        if q['scope']!='parts':
            continue
        codes={e['loinc_number'] for e in edges if q['id'] in e['discovery_query_ids']}
        fetched={c for c in codes if ('loincs',c) in inventory}
        row=dict(query_id=q['id'],associated_terms=len(codes),retrieved_terms=len(fetched),
                 additional_beyond_direct=len(fetched-direct),
                 new_vs_baseline=sum(('loincs',c) not in old for c in fetched) if baseline else '')
        for group in GROUPS:
            row[group]=sum(method_group(inventory[('loincs',c)]['record'])==group for c in fetched)
        rows.append(row)
    write_csv(output/'part_discovery_productivity.csv',rows,
        ['query_id','associated_terms','retrieved_terms','additional_beyond_direct','new_vs_baseline',*GROUPS])
    linked={e['loinc_number'] for e in edges}
    stage['contribution_summary']=dict(associated_unique_terms=len(linked),
        additional_retrieved_beyond_direct=sum(c not in direct and ('loincs',c) in inventory for c in linked),
        overlap_with_direct=len(linked & direct),
        unretrieved_terms=sorted(c for c in linked if ('loincs',c) not in inventory))
    manifest['outputs'] += ['part_term_links.json','part_term_links.csv','discovery_paths.csv',
                           'part_discovery_productivity.csv','release_metadata.json']
    save_json(output/'run_manifest.json',manifest)
    with (output/'methods_report.md').open('a',encoding='utf-8') as report:
        report.write('\n## Part-to-Term discovery\n\nBuild: ' + BUILD + '\n\n')
        report.write('Status: ' + stage.get('status','not_started') + '\n\n')
        report.write('Mechanism: exact PartNumber → LoincNumber associations from both official '
                     'LoincPartLink_Primary.csv and LoincPartLink_Supplementary.csv. '
                     'The release ZIP is obtained using the authenticated LOINC Download API with the Search API release explicitly requested. '
                     'Official MD5, local SHA-256, ZIP member hashes, source rows, link types and discovery queries are retained. '
                     'No text-name matching or hierarchy ancestry is substituted for these links. '
                     'All link types are retained and labeled; a Search link is not asserted to be a primary defining Part.\n\n')
        report.write('Source documentation: https://loinc.org/kb/api/download and '
                     'https://loinc.org/kb/enriched-linkages-between-loinc-terms-and-loinc-parts\n\n')
        report.write('Already retrieved Terms are reused; additional IDs are fetched through the Search API in batches of 20. '
                     'Returned identifiers and release must exactly match expectations. '
                     'Dynamic retrieval queries are marked linked_term_retrieval and are not counted as independent discovery searches. '
                     'Complete status requires completion of the Part traversal stage as well as keyword queries.\n\n')
        report.write('Release source: ' + json.dumps(stage.get('release_source',{}),ensure_ascii=False) + '\n\n')
        report.write('Contribution summary: ' + json.dumps(stage['contribution_summary']) + '\n\n')
        report.write('Association controls: ' + json.dumps(stage.get('association_controls',[])) + '\n\n')
        report.write('End-to-end path controls: ' + json.dumps(stage.get('path_controls',[])) + '\n\n')
        report.write('Parts with no released links: ' + json.dumps(stage.get('parts_with_no_links',[])) + '\n\n')
        report.write('Errors: ' + json.dumps(stage.get('errors',[])) + '\n\n')
        report.write('ZIP downloads use a 120-second minimum socket timeout, stream to disk, and are not automatically retried. '
                     'The version-specific archive is cached and its checksum rechecked on reuse. '
                     'part_term_links and discovery_paths preserve the full query → Part → Term chain. '
                     'Part productivity counts can overlap and must not be summed as unique Terms.\n')


# Refinement uses the already required release archive; no API matching experiment.


def whole_word(text, word):
    return bool(re.search(r'\b' + re.escape(word) + r'\b', text or '', re.IGNORECASE))


def release_table(archive, member):
    with zipfile.ZipFile(archive) as bundle:
        with bundle.open(member) as binary:
            yield from csv.DictReader(io.TextIOWrapper(binary, encoding='utf-8-sig', newline=''))


def refine_inventory(output, manifest, inventory, hits, baseline):
    """Remove unsupported Description pathways, then union three explicit additions.

    The sequence makes marginal counts additive. Independent support counts and
    full ID sets also expose overlaps and records restored after filtering.
    """
    stage = manifest['refinement'] = dict(status='running', started_utc=now())
    source = manifest['part_traversal']['release_source']
    archive = Path(source['archive_path'])
    if file_digest(archive) != source['sha256']:
        raise ValueError('Release archive SHA-256 changed before refinement')
    stage['release_source'] = source
    queries = {q['id']: q for q in manifest['planned_queries']}
    terms_before = {code for scope, code in inventory if scope == 'loincs'}
    old_ids = {code for scope, code in baseline['inventory'] if scope == 'loincs'} if baseline else terms_before
    rejected, retained_description = [], set()
    rejected_pairs = set()
    for (scope, code), entry in list(inventory.items()):
        if scope != 'loincs':
            continue
        entry['retrieval_query_ids'] = list(entry['query_ids'])
        accepted = []
        for query_id in entry['query_ids']:
            query = queries.get(query_id, {})
            expression = query.get('query', '')
            if re.match(r'^Description:', expression, re.IGNORECASE):
                word = expression.split(':', 1)[1].strip().strip('"')
                # Custom complex expressions need an explicit literal filter term.
                word = query.get('description_word', word)
                if not re.fullmatch(r'[A-Za-z]+', word):
                    raise ValueError('Description query requires one literal description_word: ' + query_id)
                passed = whole_word(entry['record'].get('DefinitionDescription'), word)
                if not passed:
                    rejected.append(dict(identifier=code, query_id=query_id, word=word,
                        reason='No case-insensitive whole-word match in DefinitionDescription'))
                    rejected_pairs.add((query_id, code))
                    continue
                retained_description.add(code)
            accepted.append(query_id)
        entry['query_ids'] = accepted
        entry['discovery_paths'] = [p for p in entry.get('discovery_paths', [])
            if p['route'] != 'direct_query' or (p['query_id'], code) not in rejected_pairs]
        # Part paths are independent evidence, even if the original API record
        # was first fetched via a Description query.
        if not accepted and not entry['discovery_paths']:
            del inventory[(scope, code)]
    for hit in hits:
        hit['accepted_pathway'] = (hit['query_id'], hit['identifier']) not in rejected_pairs
    filtered_ids = {code for scope, code in inventory if scope == 'loincs'}
    removed = terms_before - filtered_ids
    stage['description_filter'] = dict(rejected_pathways=len(rejected),
        eliminated_ids=sorted(removed), retained_with_valid_description=len(retained_description),
        rejected_but_retained_via_other_path=len({r['identifier'] for r in rejected} & filtered_ids))
    write_csv(output/'description_filter_audit.csv', rejected, ['identifier','query_id','word','reason'])

    # Derive Property codes from the official Property Part labels, using words
    # (so "concentration" cannot be mistaken for "ratio"). Then match codes exactly.
    properties = [r for r in release_table(archive, 'AccessoryFiles/PartFile/Part.csv')
        if r['PartTypeName'].upper() == 'PROPERTY'
        and any(whole_word(r['PartDisplayName'], word) for word in ('ratio','fraction'))]
    property_values = {r['PartName'] for r in properties}
    save_json(output/'property_search_values.json', properties)
    local_queries = []
    for field, column in [('Component','COMPONENT'), ('Method','METHOD_TYP'), ('Description','DefinitionDescription')]:
        for word in ADDED_VOCABULARY:
            local_queries.append(dict(id='release_' + field.lower() + '_' + word,
                scope='loincs', query=column + ' whole-word ' + word,
                purpose='Case-insensitive whole-word added vocabulary search of the matching official release.',
                mechanism='release_table', change='inferred_inference', column=column, word=word))
    for value in sorted(property_values):
        local_queries.append(dict(id='property_' + value.replace('.', '_'), scope='loincs',
            query='PROPERTY == ' + value, purpose='Exact structured Property search: ' + value,
            mechanism='release_table', change='property', property_value=value))
    local_queries.append(dict(id='formula_populated', scope='loincs', query='strip(FORMULA) != empty',
        purpose='Exhaustive populated FORMULA search across all statuses in the release.',
        mechanism='release_table', change='formula'))
    matches = {q['id']: set() for q in local_queries}
    buckets = {k:set() for k in ('inferred_inference','property','formula')}
    property_queries = {q['property_value']:q for q in local_queries if 'property_value' in q}
    vocab_queries = [q for q in local_queries if 'word' in q]
    formula_query = local_queries[-1]
    release_count = 0
    release_ids = set()
    for number, record in enumerate(release_table(archive, 'LoincTable/Loinc.csv'), 1):
        release_count += 1
        code = record['LOINC_NUM']
        if code in release_ids:
            raise ValueError('Duplicate LOINC identifier in release table')
        release_ids.add(code)
        found = [q for q in vocab_queries if whole_word(record.get(q['column']), q['word'])]
        if record['PROPERTY'] in property_queries:
            found.append(property_queries[record['PROPERTY']])
        if (record.get('FORMULA') or '').strip():
            found.append(formula_query)
        if not found:
            continue
        entry = inventory.setdefault(('loincs',code), dict(scope='loincs', identifier=code,
            query_ids=[], record=record, discovery_paths=[], record_source='release_table'))
        for query in found:
            qid = query['id']
            matches[qid].add(code)
            buckets[query['change']].add(code)
            if qid not in entry['query_ids']:
                entry['query_ids'].append(qid)
            entry.setdefault('discovery_paths', []).append(dict(route='release_table', query_id=qid,
                source_member='LoincTable/Loinc.csv', source_record_number=number))
            hits.append(dict(query_id=qid, scope='loincs', identifier=code, offset='', accepted_pathway=True))
    if not terms_before.issubset(release_ids):
        raise ValueError('Baseline/API Terms are missing from the matching release table')
    stage['release_records_scanned'] = release_count
    stage['property_values'] = sorted(property_values)
    stage['local_queries'] = local_queries
    stage['local_query_counts'] = {key:len(value) for key,value in matches.items()}
    manifest['planned_queries'].extend(local_queries)
    for q in local_queries:
        manifest['queries'].append(dict(q, status='complete', started_utc=stage['started_utc'], ended_utc=now(),
            pages=0, retrieved_rows=len(matches[q['id']]), unique_records=len(matches[q['id']]),
            reported_total=len(matches[q['id']]), release=source['version'], errors=[], warnings=[]))
    running = set(filtered_ids)
    steps = [dict(change='description_whole_word_filter', supported_records=len(retained_description),
        eliminated=len(removed), added=0, restored_from_baseline=0, new_vs_baseline=0, resulting_candidates=len(running))]
    details = [dict(identifier=c, change='description_whole_word_filter', action='eliminated') for c in sorted(removed)]
    for change, supported in buckets.items():
        additions = supported-running
        steps.append(dict(change=change, supported_records=len(supported), eliminated=0,
            added=len(additions), restored_from_baseline=len(additions & old_ids),
            new_vs_baseline=len(additions-old_ids), resulting_candidates=len(running | supported)))
        details.extend(dict(identifier=c, change=change, action='restored' if c in old_ids else 'added') for c in sorted(additions))
        running |= supported
    stage['steps'] = steps
    stage['baseline_candidates'] = len(old_ids)
    stage['final_candidates'] = len(running)
    stage['final_eliminated_vs_baseline'] = len(old_ids-running)
    stage['final_added_vs_baseline'] = len(running-old_ids)
    stage['net_reduction'] = len(old_ids)-len(running)
    stage['status'] = 'complete'
    stage['ended_utc'] = now()
    write_csv(output/'refinement_change_counts.csv', steps, list(steps[0]))
    write_csv(output/'refinement_record_changes.csv', details, ['identifier','change','action'])
    save_json(output/'refinement_comparison.json', stage)
    # Reuse baseline content for restored records; keep exact release evidence
    # separately. This avoids false record_changed labels from API/CSV schemas.
    if baseline:
        for identity, entry in inventory.items():
            if identity in baseline['inventory'] and entry.get('record_source') == 'release_table':
                entry['record'] = baseline['inventory'][identity]['record']
                entry['record_source'] = 'baseline_api_with_release_discovery'
                entry['retrieval_query_ids'] = list(baseline['inventory'][identity]['query_ids'])
    formula_rows = [dict(loinc=c, name=inventory[('loincs',c)]['record'].get('LONG_COMMON_NAME',''),
        formula=inventory[('loincs',c)]['record'].get('FORMULA','')) for c in sorted(buckets['formula'])]
    safe_review_csv(output/'formula_inventory.csv',formula_rows,['loinc','name','formula'])
    return stage


def export_refinement(output, manifest):
    stage = manifest.get('refinement', {})
    with (output/'methods_report.md').open('a', encoding='utf-8') as report:
        report.write('\n## Specificity refinement\n\n')
        report.write('Status: ' + stage.get('status','not_started') + '\n\n')
        report.write('Existing Method, Component and Part searches are retained. Description pathways require '
            'a case-insensitive whole-word match for that query word in the actual DefinitionDescription field. '
            'Other discovery pathways preserve a record independently. Raw API responses and query hits are retained; '
            'accepted_pathway indicates filtering. retrieval_query_ids preserves pre-filter query provenance.\n\n')
        report.write('The matching official release table supplies added inferred/inference searches in Component, Method and '
            'DefinitionDescription using case-insensitive whole words; exact PROPERTY-code searches whose official Property '
            'Part labels contain ratio or fraction as a whole word; and all non-whitespace FORMULA values. '
            'These are local structured searches, not new Search API requests or claims about API matching behavior. '
            'All statuses and laboratory records remain eligible. Source archive hashes, exact Property values, queries '
            'and source row numbers are retained. New release-only records have the release CSV schema, '
            'not API-only enrichments. Existing API records are preserved.\n\n')
        if manifest.get('execution_mode') == 'refine_previous_run':
            report.write('This run reuses the previous complete API run and its Part associations. '
                'API query timestamps and original raw files remain in the baseline folder; no new authenticated calls were made. '
                'The baseline manifest and inventories are hashed in this run.\n\n')
        report.write('Change counts are sequential: Description filtering, added vocabulary, Property, then FORMULA. '
            'Added counts include restorations of filtered baseline records. Independent support counts overlap and must not '
            'be summed. Final added/eliminated counts compare identifiers against the baseline.\n\n')
        report.write('| Change | Supported | Eliminated | Added at step | Restored | New vs baseline | Inventory |\n'
                     '|---|---:|---:|---:|---:|---:|---:|\n')
        for row in stage.get('steps',[]):
            report.write('| ' + ' | '.join(str(row[k]) for k in ('change','supported_records','eliminated','added',
                'restored_from_baseline','new_vs_baseline','resulting_candidates')) + ' |\n')
        report.write('\nFinal comparison: ' + json.dumps({k:stage.get(k) for k in ('baseline_candidates',
            'final_candidates','final_eliminated_vs_baseline','final_added_vs_baseline','net_reduction')}) + '\n')
    manifest['outputs'] += ['description_filter_audit.csv','property_search_values.json',
        'refinement_change_counts.csv','refinement_record_changes.csv','refinement_comparison.json','formula_inventory.csv']
    save_json(output/'run_manifest.json',manifest)


def refine_previous_run(args):
    """Reprocess saved API findings without credentials or additional API calls."""
    import copy
    args.baseline = args.refine_run
    args.no_baseline = False
    baseline = load_baseline(args)
    prior = baseline['manifest']
    if prior.get('refinement'):
        raise ValueError('Refine an original unfiltered version 2 run, not an already refined run.')
    if prior.get('part_traversal',{}).get('status') != 'complete':
        raise ValueError('Baseline must contain completed Part-to-Term expansion')
    run_id = 'C3_loinc_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output = args.output_dir.expanduser().resolve()/run_id
    output.mkdir(parents=True)
    manifest = copy.deepcopy(prior)
    manifest.update(run_id=run_id, started_utc=now(), started_local=datetime.now().astimezone().isoformat(),
        status='running', execution_mode='refine_previous_run', baseline=baseline['metadata'],
        utility_version=VERSION, build=BUILD, query_library_version=QUERY_LIBRARY_VERSION,
        script_sha256=file_digest(Path(__file__)), requests=[], warnings=[])
    manifest['reused_api_run'] = baseline['metadata']
    inventory = copy.deepcopy(baseline['inventory'])
    with (args.refine_run/'query_hits.csv').open(newline='',encoding='utf-8') as f:
        hits = list(csv.DictReader(f))
    source = manifest['part_traversal']['release_source']
    metadata = source['metadata']
    if metadata['version'] not in baseline['metadata']['releases']:
        raise ValueError('Release archive version differs from baseline')
    if file_digest(Path(source['archive_path']), 'md5') != source['md5']:
        raise ValueError('Release archive checksum differs from baseline')
    save_json(output/'release_metadata.json',metadata)
    (output/'utility_source.py').write_bytes(Path(__file__).read_bytes())
    refine_inventory(output,manifest,inventory,hits,baseline)
    manifest['query_library_sha256'] = hashlib.sha256(json.dumps(manifest['planned_queries'],sort_keys=True).encode()).hexdigest()
    save_json(output/'queries.json',manifest['planned_queries'])
    finish(output,manifest,inventory,hits)
    analysis_exports(output,manifest,inventory,baseline)
    export_part_provenance(output,manifest,inventory,baseline)
    export_refinement(output,manifest)
    characterize_inventory(output,manifest,inventory)
    print('Refined results:',output)
    print(json.dumps(manifest['refinement']['steps'],indent=2))
    return 0 if manifest['status']=='complete' else 1


# Analytical evidence is independent of query provenance and never filters records.
CHARACTERIZATION_VERSION = '1.0.0'
EXPLICIT_METHOD_WORDS = ('calculated', 'calculation', 'computed', 'derived')
EVIDENCE_FIELDS = ('evidence_explicit_method', 'evidence_component_property_structure',
    'evidence_formula', 'evidence_component_terminology', 'evidence_mathematical_property',
    'evidence_description_terminology', 'evidence_part_association')
COMPONENT_GUIDE = 'https://loinc.org/kb/users-guide/major-parts-of-a-loinc-term/component'


def characterize_record(entry, property_values):
    record = entry['record']
    required = ('COMPONENT', 'PROPERTY', 'METHOD_TYP', 'FORMULA', 'DefinitionDescription')
    missing = [k for k in required if k not in record]
    if missing:
        raise ValueError('Missing source fields for ' + entry['identifier'] + ': ' + ', '.join(missing))
    component = record['COMPONENT'] or ''
    mathematical = record['PROPERTY'] in property_values
    core, caret, qualifiers = component.partition('^')
    count = component.count('/')
    result = dict(numerator_expression='', denominator_expression='',
        component_qualifiers=('^' + qualifiers) if caret else '',
        slash_left_candidate='', slash_right_candidate='', component_slash_count=count,
        structure_status='not_ratio_fraction_property', structure_review_required=False)
    if mathematical:
        if count == 0:
            result['structure_status'] = 'no_explicit_slash'
        elif count > 1:
            result.update(structure_status='multiple_slashes_review', structure_review_required=True)
        else:
            left, right = component.split('/')
            result.update(slash_left_candidate=left, slash_right_candidate=right)
            if '/' not in core:
                result.update(structure_status='qualifier_slash_review', structure_review_required=True)
            else:
                numerator, denominator = core.split('/')
                if numerator.strip() and denominator.strip():
                    result.update(structure_status='explicit_analyte_divisor',
                        numerator_expression=numerator.strip(), denominator_expression=denominator.strip())
                else:
                    result.update(structure_status='empty_expression_review', structure_review_required=True)
    method = record['METHOD_TYP'] or ''
    # Computed tomography is an imaging modality, not an explicit computation designation.
    method_for_match = re.sub(r'\bcomputed\s+tomography\b', '', method, flags=re.I)
    method_hits = [w for w in EXPLICIT_METHOD_WORDS if whole_word(method_for_match,w)]
    component_hits = [w for w in VOCABULARY if whole_word(component,w)]
    description_hits = [w for w in VOCABULARY if whole_word(record['DefinitionDescription'],w)]
    part_ids = sorted({p['part_number'] for p in entry.get('discovery_paths',[])
                       if p.get('route')=='part_link' and p.get('part_number')})
    result.update(method_populated=bool(method.strip()),
        formula_populated=bool((record['FORMULA'] or '').strip()),
        evidence_explicit_method=bool(method_hits),
        evidence_component_property_structure=result['structure_status']=='explicit_analyte_divisor',
        evidence_formula=bool((record['FORMULA'] or '').strip()),
        evidence_component_terminology=bool(component_hits), evidence_mathematical_property=mathematical,
        evidence_description_terminology=bool(description_hits), evidence_part_association=bool(part_ids),
        explicit_method_matches=method_hits, component_terminology_matches=component_hits,
        description_terminology_matches=description_hits, evidence_part_numbers=part_ids,
        ratio_fraction_without_confirmed_divisor=mathematical and result['structure_status']!='explicit_analyte_divisor')
    return result


def characterize_inventory(output, manifest, inventory):
    try:
        result = _characterize_inventory(output, manifest, inventory)
        screen_inventory(output, manifest, inventory)
        return result
    except BaseException as exc:
        manifest['status'] = 'incomplete'
        manifest['component_property_characterization'] = dict(status='incomplete', ended_utc=now(),
            error=type(exc).__name__ + ': ' + str(exc))
        save_json(output/'run_manifest.json',manifest)
        raise


def _characterize_inventory(output, manifest, inventory):
    from collections import Counter, defaultdict
    started = now()
    property_path = output/'property_search_values.json'
    properties = json.loads(property_path.read_text(encoding='utf-8'))
    values = {p['PartName'] for p in properties}
    before = {(scope,code):hashlib.sha256(json.dumps(e,sort_keys=True).encode()).hexdigest()
              for (scope,code),e in inventory.items()}
    rows, annotations = [], {}
    for (scope,code), entry in sorted(inventory.items()):
        if scope != 'loincs':
            continue
        annotation = characterize_record(entry,values)
        annotations[code] = annotation
        record = entry['record']
        rows.append(dict(loinc=code, component=record['COMPONENT'], property=record['PROPERTY'],
            method=record['METHOD_TYP'], formula=record['FORMULA'],
            definition_description=record['DefinitionDescription'], **annotation))
    for identity, entry in inventory.items():
        if before[identity] != hashlib.sha256(json.dumps(entry,sort_keys=True).encode()).hexdigest():
            raise AssertionError('Characterization changed source content or discovery provenance')
    fields = list(rows[0]) if rows else ['loinc']
    safe_review_csv(output/'component_property_records.csv',rows,fields)
    save_json(output/'component_property_records.json',rows)
    safe_review_csv(output/'ratio_fraction_unresolved.csv',
        [r for r in rows if r['ratio_fraction_without_confirmed_divisor']],fields)
    combinations = defaultdict(list)
    prop_groups = defaultdict(list)
    for row in rows:
        combinations[(row['component'],row['property'])].append(row['loinc'])
        prop_groups[row['property']].append(row)
    combo_rows = [dict(component=c,property=p,record_count=len(codes),loinc_numbers=codes)
                  for (c,p),codes in sorted(combinations.items())]
    safe_review_csv(output/'component_property_combinations.csv',combo_rows,
                    ['component','property','record_count','loinc_numbers'])
    def describe(group):
        return dict(records=len(group), distinct_component_property_combinations=len({(r['component'],r['property']) for r in group}),
            explicit_divisor=sum(r['evidence_component_property_structure'] for r in group),
            no_explicit_slash=sum(r['structure_status']=='no_explicit_slash' for r in group),
            slash_requires_review=sum(r['structure_review_required'] for r in group),
            method_populated=sum(r['method_populated'] for r in group),
            method_empty=sum(not r['method_populated'] for r in group),
            formula_populated=sum(r['formula_populated'] for r in group),
            formula_empty=sum(not r['formula_populated'] for r in group),
            explicit_with_method_and_formula_empty=sum(r['evidence_component_property_structure'] and
                not r['method_populated'] and not r['formula_populated'] for r in group),
            explicit_without_computational_method_or_formula=sum(r['evidence_component_property_structure'] and
                not r['evidence_explicit_method'] and not r['formula_populated'] for r in group))
    frequencies = [dict(property=p,ratio_fraction_property=p in values,**describe(group))
                   for p,group in sorted(prop_groups.items())]
    write_csv(output/'component_property_frequencies.csv',frequencies,list(frequencies[0]))
    strata = Counter((r['property'],r['structure_status'],r['method_populated'],r['formula_populated']) for r in rows)
    strat_rows = [dict(property=p,structure_status=s,method_populated=m,formula_populated=f,records=n)
                  for (p,s,m,f),n in sorted(strata.items())]
    write_csv(output/'component_property_strata.csv',strat_rows,list(strat_rows[0]))
    evidence_counts = {key:sum(r[key] for r in rows) for key in EVIDENCE_FIELDS}
    overlap = [dict(evidence_a=a,evidence_b=b,records=sum(r[a] and r[b] for r in rows))
               for i,a in enumerate(EVIDENCE_FIELDS) for b in EVIDENCE_FIELDS[i:]]
    write_csv(output/'computational_evidence_overlap.csv',overlap,['evidence_a','evidence_b','records'])
    patterns = Counter(tuple(r[key] for key in EVIDENCE_FIELDS) for r in rows)
    pattern_rows = [dict(zip(EVIDENCE_FIELDS,pattern),records=n) for pattern,n in sorted(patterns.items())]
    write_csv(output/'computational_evidence_patterns.csv',pattern_rows,[*EVIDENCE_FIELDS,'records'])
    selected = [r for r in rows if r['evidence_mathematical_property']]
    summary = dict(status='complete',characterization_version=CHARACTERIZATION_VERSION,
        started_utc=started,ended_utc=now(),all_candidates=describe(rows),ratio_fraction=describe(selected),
        evidence_counts=evidence_counts,source_content_and_provenance_unchanged=True,
        property_values_sha256=file_digest(property_path),property_values=sorted(values),
        explicit_method_words=list(EXPLICIT_METHOD_WORDS),suggestive_vocabulary=list(VOCABULARY),
        source_documentation=[COMPONENT_GUIDE],
        parser_rule='Exactly one slash in full Component, located in principal analyte before first caret, with nonempty sides. Qualifiers retained separately; other slash patterns require review.',
        combination_rule='Exact full original COMPONENT and PROPERTY strings; no normalization, record removal, or capability identity assertion.',
        part_evidence_rule='At least one existing part_link discovery path from selected computation-related Parts; not inferred from a direct query ID.',
        mathematical_property_rule='Existing ratio/fraction Property values only; not an exhaustive mathematical Property taxonomy.')
    save_json(output/'component_property_summary.json',summary)
    # Augment the inspection copy while keeping the source inventories untouched.
    review_path=output/'candidate_inventory.csv'
    with review_path.open(newline='',encoding='utf-8') as handle:
        reader=csv.DictReader(handle); review_fields=list(reader.fieldnames); review_rows=list(reader)
    analytical_fields=list(next(iter(annotations.values()))) if annotations else []
    for row in review_rows:
        row.update(annotations[row['loinc']])
    safe_review_csv(review_path,review_rows,review_fields+[k for k in analytical_fields if k not in review_fields])
    body=[]
    for row in review_rows:
        esc=lambda v:html.escape(str(v if v is not None else ''))
        detail=''.join('<p><b>'+esc(k)+':</b> '+esc(v)+'</p>' for k,v in row.items())
        active=', '.join(k.removeprefix('evidence_') for k in EVIDENCE_FIELDS if row[k])
        body.append('<tr><td>'+esc(row['loinc'])+'</td><td><details><summary>'+esc(row['name'])+'</summary>'+detail+
                    '</details></td><td>'+esc(row['structure_status'])+'</td><td>'+esc(active)+'</td></tr>')
    page='''<!doctype html><meta charset="utf-8"><title>C3Atlas candidate evidence</title>
<style>body{font:16px system-ui;margin:2rem}td,th{padding:.5rem;vertical-align:top;border-bottom:1px solid #ddd;text-align:left}table{width:100%;border-collapse:collapse}p{white-space:pre-wrap}summary{cursor:pointer}</style>
<h1>Candidate inventory with computational evidence</h1><p>Indicators describe record content, not proof of computational production or C3Atlas capability identity. Discovery provenance is displayed separately in the expanded fields.</p>
<input id="s" placeholder="Search fields, evidence, or structure status" size="60"><span id="n"></span>
<table><thead><tr><th>LOINC</th><th>Name and fields</th><th>Structure</th><th>Evidence indicators</th></tr></thead><tbody>'''+''.join(body)+'''</tbody></table>
<script>const rows=[...document.querySelectorAll('tbody tr')],s=document.getElementById('s');function filter(){let n=0;for(const r of rows){r.hidden=!r.textContent.toLowerCase().includes(s.value.toLowerCase());if(!r.hidden)n++}document.getElementById('n').textContent=n+' of '+rows.length} s.oninput=filter;filter();</script>'''
    (output/'candidate_inventory.html').write_text(page,encoding='utf-8')
    lines=['# Component–Property characterization','',
        'Utility '+VERSION+'; characterization rules '+CHARACTERIZATION_VERSION+'. Generated '+summary['ended_utc']+'.','',
        'LOINC release(s): '+', '.join(manifest.get('observed_releases',[]))+'. All '+str(len(rows))+' candidate records retained. No API discovery requests were made by this analytical step.','',
        '## Scope and interpretation','',
        'Evidence flags are nonexclusive descriptions of source content. They do not establish that a clinical result was produced computationally. Distinct Component–Property pairs are not counts of distinct C3Atlas capabilities. No expression is resolved to another LOINC code. No clinical reasoning or AI classification is applied.','',
        'The [LOINC Component/Divisor convention]('+COMPONENT_GUIDE+') places a slash between numerator and divisor in the principal analyte. This parser accepts a single slash before the first caret, with nonempty expressions. Caret-delimited challenge/adjustment text is preserved separately without assigning its scope. Slashes in qualifiers, multiple slashes, and missing expressions are retained as review exceptions; literal left/right candidates remain available.','',
        '## Summary','', '| Population | Records | Distinct Component–Property pairs | Explicit divisor | No slash | Slash needs review |','|---|---:|---:|---:|---:|---:|']
    for label,group in [('All candidates',summary['all_candidates']),('Ratio/fraction Properties',summary['ratio_fraction'])]:
        lines.append('| '+label+' | '+' | '.join(str(group[k]) for k in ('records','distinct_component_property_combinations','explicit_divisor','no_explicit_slash','slash_requires_review'))+' |')
    lines += ['',str(summary['ratio_fraction']['explicit_with_method_and_formula_empty'])+' explicit-divisor records have both METHOD_TYP and FORMULA empty. '+str(summary['ratio_fraction']['explicit_without_computational_method_or_formula'])+' have neither a matched explicit computational Method designation nor a populated FORMULA (their Methods may otherwise be populated).','',
        '## Property frequencies','',
        'All Property frequencies are exported in component_property_frequencies.csv; the ratio/fraction subset follows.','',
        '| Property | Records | Distinct pairs | Explicit divisor | No slash | Review |','|---|---:|---:|---:|---:|---:|']
    for row in sorted((r for r in frequencies if r['ratio_fraction_property']),key=lambda r:(-r['records'],r['property'])):
        lines.append('| '+row['property']+' | '+' | '.join(str(row[k]) for k in ('records','distinct_component_property_combinations','explicit_divisor','no_explicit_slash','slash_requires_review'))+' |')
    lines += ['', '## Method and Formula strata','',
        'Counts below cover ratio/fraction records. The CSV contains the complete Property × structure × Method presence × Formula presence stratification.','',
        '| Structure | Method populated | Formula populated | Records |','|---|---|---|---:|']
    totals=Counter((r['structure_status'],r['method_populated'],r['formula_populated']) for r in selected)
    for (status,method,formula),n in sorted(totals.items()): lines.append(f'| {status} | {method} | {formula} | {n} |')
    lines += ['', '## Nonexclusive computational evidence','',
        'Explicit Method uses whole-word calculated, calculation, computed, or derived (excluding the phrase computed tomography). Estimated/predicted/inferred and named algorithms are not automatically treated as explicit computation designations. These conservative lexical rules are not exhaustive. Component/Description indicators use the existing vocabulary, whole words and case-insensitive matching; Description means DefinitionDescription only. Mathematical Property means the existing ratio/fraction list. Part evidence requires an actual retained Part association. These indicators are computed from source fields and links, independently of the query that retrieved the record.','',
        '| Evidence | Records |','|---|---:|']
    lines += [f'| {key} | {value} |' for key,value in evidence_counts.items()]
    lines += ['', 'Pairwise overlaps (diagonal counts omitted below; exact multi-indicator patterns are exported separately):','',
        '| Evidence A | Evidence B | Both |','|---|---|---:|']
    lines += [f"| {r['evidence_a']} | {r['evidence_b']} | {r['records']} |" for r in overlap if r['evidence_a']!=r['evidence_b']]
    lines += ['', '## Examples and exceptions','',
        'Examples are deterministic illustrations, not a representative statistical sample. All records and unparsed exceptions remain inspectable.','']
    examples=[]
    for prop in ('NFr','MRto','MFr','SRto','SFr','VFr','Ratio'):
        match=next((r for r in selected if r['property']==prop and r['evidence_component_property_structure'] and not r['method_populated'] and not r['formula_populated']),None)
        if match: examples.append(('Explicit divisor; Method and Formula empty',match))
    for status in ('no_explicit_slash','qualifier_slash_review','multiple_slashes_review','empty_expression_review'):
        examples += [(status,r) for r in selected if r['structure_status']==status][:3]
    for label,r in examples:
        lines += ['- **'+r['loinc']+'** ('+r['property']+'): `'+r['component']+'` — '+label+'.'+
            (' Numerator: `'+r['numerator_expression']+'`; denominator: `'+r['denominator_expression']+'`.' if r['evidence_component_property_structure'] else '')]
    lines += ['', '## Reproducibility and outputs','',
        'Source fields and discovery paths are unchanged. Exact tuple grouping preserves each record and its original identifiers, qualifiers, System, timing, scale, Method, and other fields. The analytical outputs never merge records.','',
        'component_property_records.json/csv: analytical fields per identifier; candidate_inventory.csv/html: original review fields plus annotations; ratio_fraction_unresolved.csv: no confirmed divisor; component_property_combinations.csv: exact pair frequencies and all associated IDs; component_property_strata.csv: joint strata; computational_evidence_overlap.csv and computational_evidence_patterns.csv: nonexclusive evidence overlap. Original terms.json/parts.json remain unchanged.','',
        'Hashes, rule versions, literal vocabularies, Property values and source documentation are recorded in component_property_summary.json and the run manifest. An offline characterization records its source run and file hashes without relabeling previous API requests as new.']
    (output/'component_property_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    manifest['component_property_characterization']=summary
    generated=['component_property_records.csv','component_property_records.json','ratio_fraction_unresolved.csv',
        'component_property_combinations.csv','component_property_frequencies.csv','component_property_strata.csv',
        'computational_evidence_overlap.csv','computational_evidence_patterns.csv','component_property_summary.json','component_property_report.md']
    manifest['outputs']=list(dict.fromkeys(manifest.get('outputs',[])+generated))
    with (output/'methods_report.md').open('a',encoding='utf-8') as f:
        f.write('\n## Component–Property characterization\n\nGenerated '+summary['ended_utc']+'; rules '+CHARACTERIZATION_VERSION+
            '. See component_property_report.md for exact parsing, evidence definitions and limitations. Original records and discovery provenance are unchanged.\n\n'+json.dumps(summary,ensure_ascii=False)+'\n')
    save_json(output/'run_manifest.json',manifest)
    return summary


def characterize_previous_run(args):
    import shutil
    source=args.characterize_run.expanduser().resolve()
    original=json.loads((source/'run_manifest.json').read_text())
    if original.get('status')!='complete': raise ValueError('Characterization requires a complete source run')
    required=('terms.json','parts.json','candidate_inventory.csv','property_search_values.json','run_manifest.json')
    hashes={name:file_digest(source/name) for name in required}
    inventory={}
    for name in ('terms.json','parts.json'):
        for entry in json.loads((source/name).read_text()):
            identity=(entry['scope'],entry['identifier'])
            if identity in inventory: raise ValueError('Duplicate source identifier')
            inventory[identity]=entry
    run_id='C3_loinc_characterization_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output=args.output_dir.expanduser().resolve()/run_id
    output.mkdir(parents=True)
    for p in source.iterdir():
        if p.is_file(): shutil.copyfile(p,output/p.name)
    save_json(output/'source_run_manifest.json',original)
    manifest=dict(original)
    manifest.update(run_id=run_id,started_utc=now(),started_local=datetime.now().astimezone().isoformat(),
        execution_mode='characterize_previous_run',utility_version=VERSION,build=BUILD,
        script_sha256=file_digest(Path(__file__)),requests=[],
        characterization_source=dict(path=str(source),run_id=original['run_id'],hashes=hashes),status='running')
    # Prior query timestamps/comparisons remain historical; record this explicitly.
    manifest['reused_discovery_run_id']=original['run_id']
    (output/'utility_source.py').write_bytes(Path(__file__).read_bytes())
    (output/'methods_report.md').write_text('# Offline Component–Property characterization\n\nSource run: '+original['run_id']+
        '\n\nNo new discovery queries were executed. Original methods are preserved as source_methods_report.md. '
        'Original comparisons and refinements are inherited, not recomputed. Source inventories are copied unchanged.\n',encoding='utf-8')
    shutil.copyfile(source/'methods_report.md',output/'source_methods_report.md')
    try:
        summary=characterize_inventory(output,manifest,inventory)
        manifest['status']='complete'
        print('Characterization output:',output)
        print(json.dumps(summary['ratio_fraction'],indent=2))
    except BaseException:
        manifest['status']='incomplete'
        raise
    finally:
        manifest['ended_utc']=now()
        manifest['outputs']=list(dict.fromkeys(manifest.get('outputs',[])+['source_run_manifest.json','source_methods_report.md']))
        save_json(output/'run_manifest.json',manifest)
    return 0


SCREENING_VERSION = '1.0.0'
SCREEN_RULES = {
 'exclude_device_model': ('excluded', 'Vendor/manufacturer/device model identifier phrase; Nom scale; ID/Prid/ACnt/Find Property; no other suggestive Component words besides model.'),
 'exclude_biological_derived': ('excluded', 'Named cell/tissue-derived neurotoxin, chemokine, neurotrophic factor or growth factor; laboratory CLASSTYPE 1; concentration/threshold Property; no other suggestive Component words besides derived.'),
 'aside_panel_collection': ('set_aside', 'Populated PanelType, panel/collection/profile/battery in Component with Set/Cmplx/PANEL context, or Set scale with Cmplx Property.'),
 'aside_survey_question': ('set_aside', 'CLASSTYPE 4 and SURVEY/PHENX context; question wording or question text with Find and Ord/Nom; excludes Score Property and score/index/total Component wording.'),
 'aside_document': ('set_aside', 'Doc scale with Find/Imp Property, or DOC class plus Nar scale and note/report/document wording.'),
 'aside_computational_input': ('set_aside', 'Explicit caret qualifier for/used for calculation, or Component computational input wording; excludes Score Property and score/index wording.'),
 'aside_computational_metadata': ('set_aside', 'Nom/Nar/Ord method/algorithm/model identity or parameter wording; ADMIN formula names; conversion-method metadata; constrained to clinical CLASSTYPE 2 and metadata-compatible Properties.'),
 'aside_experimental_condition': ('set_aside', 'COAG/CHAL context and caret qualifier specifying numerical mixing ratio or ratio/fraction with mixing/reagent/plasma wording.'),
 'aside_description_only': ('set_aside', 'Suggestive DefinitionDescription evidence without any other existing computational evidence indicator or inferred-result protection.')}


def screen_record(entry, evidence):
    r=entry['record']; c=r.get('COMPONENT') or ''; cl=r.get('CLASS') or ''
    ct=str(r.get('CLASSTYPE') or ''); scale=r.get('SCALE_TYP') or ''; prop=r.get('PROPERTY') or ''
    required=('CLASS','CLASSTYPE','SCALE_TYP','COMPONENT','PROPERTY','METHOD_TYP','FORMULA','DefinitionDescription')
    missing=[k for k in required if k not in r]
    if missing: raise ValueError('Missing screening fields for '+entry['identifier']+': '+', '.join(missing))
    has=lambda pattern: bool(re.search(pattern,c,re.I))
    inferred=whole_word(c,'inferred')
    protections=[key for key in ('evidence_explicit_method','evidence_formula','evidence_component_property_structure') if evidence[key]]
    if inferred: protections.append('explicit_inferred_component')
    matches=[]
    terms=set(evidence['component_terminology_matches'])
    if (has(r'\b(?:vendor(?: device)?|manufacturer|device|instrument)\b.*\bmodel\s+(?:number|name|code|identifier)\b')
        and scale=='Nom' and prop in ('ID','Prid','ACnt','Find') and not (terms-{'model'})):
        matches.append('exclude_device_model')
    if (has(r'\b(?:brain|platelet|eosinophil|macrophage|neutrophil|tissue|fibroblast|stromal)[ -]derived\s+(?:neurotoxin|chemokine|neurotrophic factor|growth factor)\b')
        and ct=='1' and prop in ('MCnc','SCnc','ACnc','PrThr') and not (terms-{'derived'})):
        matches.append('exclude_biological_derived')
    if ((r.get('PanelType') or '').strip() or (scale=='Set' and prop=='Cmplx') or
        (has(r'\b(?:panel|collection|profile|battery)\b') and (scale=='Set' or prop=='Cmplx' or cl.startswith('PANEL.')))):
        matches.append('aside_panel_collection')
    result_word=has(r'\b(?:score|index|total)\b') or prop=='Score'
    if (ct=='4' and (cl.startswith('SURVEY') or 'PHENX' in cl) and not result_word and
        (has(r'^(?:how|what|when|where|which|who|why|have|has|had|do|does|did|is|are|was|were|can|could|would|during|in the past)\b')
         or (bool(r.get('SURVEY_QUEST_TEXT')) and prop=='Find' and scale in ('Ord','Nom')))):
        matches.append('aside_survey_question')
    if (scale=='Doc' and prop in ('Find','Imp')) or (cl.startswith('DOC') and scale=='Nar' and has(r'\b(?:note|report|document)\b')):
        matches.append('aside_document')
    if not result_word and (has(r'\^.*\b(?:for|used for)\b.*\b(?:calculation|calculating|computation)\b') or has(r'\b(?:computational input|input to calculation)\b')):
        matches.append('aside_computational_input')
    if ct=='2' and scale in ('Nom','Nar','Ord') and prop in ('Find','ID','Prid','ACnt','Type','Arb') and (
        has(r'\b(?:algorithm|calculator|computational model|calculation method)\s+(?:name|identifier|version|source|parameters)\b')
        or (cl=='ADMIN' and has(r'\bformula$')) or has(r'\bconversion method$')
        or (prop=='Type' and has(r'\balgorithm$'))):
        matches.append('aside_computational_metadata')
    qualifier=c.partition('^')[2]
    if (cl in ('COAG','CHAL') and re.search(r'\b(?:mix|mixing|mixture|addition|plasma|reagent)\b',qualifier,re.I)
        and re.search(r'\b(?:ratio|fraction)\b|\d+\s*:\s*\d+',qualifier,re.I)):
        matches.append('aside_experimental_condition')
    if evidence['evidence_description_terminology'] and not inferred and not any(evidence[k] for k in EVIDENCE_FIELDS if k!='evidence_description_terminology'):
        matches.append('aside_description_only')
    exclusions=[k for k in matches if SCREEN_RULES[k][0]=='excluded']
    asides=[k for k in matches if SCREEN_RULES[k][0]=='set_aside']
    disposition='retained' if protections else 'excluded' if exclusions else 'set_aside' if asides else 'retained'
    responsible=protections if protections else exclusions if exclusions else asides if asides else ['no_screening_rule_matched']
    return dict(disposition=disposition, protection_rules=protections, matched_rules=matches,
        disposition_rules=responsible, overridden_rules=matches if protections else [],
        explicit_inferred_component=inferred,
        rule_context={k:r.get(k) for k in ('COMPONENT','PROPERTY','METHOD_TYP','FORMULA','CLASS','CLASSTYPE','SCALE_TYP','PanelType','SURVEY_QUEST_TEXT')})


def screen_inventory(output,manifest,inventory):
    from collections import Counter
    started=now()
    evidence_path=output/'component_property_records.json'
    evidence_rows=json.loads(evidence_path.read_text(encoding='utf-8'))
    evidence={r['loinc']:r for r in evidence_rows}
    ids={code for scope,code in inventory if scope=='loincs'}
    if len(evidence)!=len(evidence_rows) or set(evidence)!=ids: raise ValueError('Evidence and candidate identifiers do not match')
    with (output/'candidate_inventory.csv').open(newline='',encoding='utf-8') as f:
        reader=csv.DictReader(f); columns=list(reader.fieldnames); review={r['loinc']:r for r in reader}
    if set(review)!=ids: raise ValueError('Inspection and candidate identifiers do not match')
    partitions={key:[] for key in ('retained','set_aside','excluded')}; screens={}
    for code in sorted(ids):
        entry=inventory[('loincs',code)]; s=screen_record(entry,evidence[code]); screens[code]=s
        partitions[s['disposition']].append(dict(source_entry=entry,computational_evidence=evidence[code],screening=s))
    extra=['screening_disposition','screening_disposition_rules','screening_matched_rules','screening_protection_rules','screening_overridden_rules']
    csv_rows=[]
    for code,s in screens.items():
        csv_rows.append(dict(review[code],screening_disposition=s['disposition'],screening_disposition_rules=s['disposition_rules'],
            screening_matched_rules=s['matched_rules'],screening_protection_rules=s['protection_rules'],screening_overridden_rules=s['overridden_rules']))
    for disposition,entries in partitions.items():
        save_json(output/('screening_'+disposition+'.json'),entries)
        safe_review_csv(output/('screening_'+disposition+'.csv'),[r for r in csv_rows if r['screening_disposition']==disposition],columns+[k for k in extra if k not in columns])
    save_json(output/'screening_decisions.json',screens)
    safe_review_csv(output/'screening_all.csv',csv_rows,columns+[k for k in extra if k not in columns])
    rule_rows=[]
    for key,(target,definition) in SCREEN_RULES.items():
        matching=[s for s in screens.values() if key in s['matched_rules']]
        rule_rows.append(dict(rule=key,target=target,definition=definition,matched=len(matching),
            protected=sum(bool(s['protection_rules']) for s in matching),
            responsible_for_disposition=sum(key in s['disposition_rules'] for s in matching),
            retained=sum(s['disposition']=='retained' for s in matching),
            set_aside=sum(s['disposition']=='set_aside' for s in matching),
            excluded=sum(s['disposition']=='excluded' for s in matching)))
    write_csv(output/'screening_rule_counts.csv',rule_rows,list(rule_rows[0]))
    overlaps=[dict(rule_a=a,rule_b=b,matched_both=sum(a in s['matched_rules'] and b in s['matched_rules'] for s in screens.values()),
        unprotected_both=sum(a in s['matched_rules'] and b in s['matched_rules'] and not s['protection_rules'] for s in screens.values()))
        for i,a in enumerate(SCREEN_RULES) for b in list(SCREEN_RULES)[i+1:]]
    write_csv(output/'screening_rule_overlaps.csv',overlaps,['rule_a','rule_b','matched_both','unprotected_both'])
    context=Counter((s['disposition'],str(s['rule_context']['CLASS']),str(s['rule_context']['CLASSTYPE']),str(s['rule_context']['SCALE_TYP']),str(s['rule_context']['PROPERTY'])) for s in screens.values())
    contexts=[dict(disposition=d,loinc_class=c,class_type=t,scale=sc,property=p,records=n) for (d,c,t,sc,p),n in sorted(context.items())]
    write_csv(output/'screening_field_strata.csv',contexts,list(contexts[0]))
    protected=sum(bool(s['protection_rules']) for s in screens.values())
    summary=dict(status='complete',screening_version=SCREENING_VERSION,started_utc=started,ended_utc=now(),
        inventory_counts={key:len(value) for key,value in partitions.items()},input_candidates=len(ids),
        protected_records=protected,protected_with_screening_matches=sum(bool(s['protection_rules']) and bool(s['matched_rules']) for s in screens.values()),
        inferred_protected=sum(s['explicit_inferred_component'] for s in screens.values()),
        evidence_sha256=file_digest(evidence_path),script_sha256=file_digest(Path(__file__)),
        rule_definitions=SCREEN_RULES,precedence='strong protection > exclusion > set-aside > default retained',
        preservation='Source entry, evidence indicators and discovery provenance retained in each partition JSON; original inventory files unchanged.')
    assert sum(summary['inventory_counts'].values())==len(ids)
    save_json(output/'screening_summary.json',summary)
    lines=['# Automated candidate screening','', 'Version '+VERSION+'; screening rules '+SCREENING_VERSION+'; '+summary['ended_utc']+'.','',
        'Deterministic screening of the existing candidate inventory; no new API searches, AI classification or manual record adjudication. Excluded means removed from the working computational-result inventory, not deleted from the source or proven clinically irrelevant. Set-aside records may still identify inputs, instruments, metadata or collections relevant to C3Atlas.','',
        '## Dispositions','', '| Disposition | Records |','|---|---:|']
    lines += [f'| {k} | {len(v)} |' for k,v in partitions.items()]
    lines += ['',f'{protected} records have strong protection; {summary["protected_with_screening_matches"]} also match a screening rule and remain retained. {summary["inferred_protected"]} records are protected by the whole word inferred in Component.','',
        'Protection uses existing explicit computational Method, populated Formula, and clear structural Component–Property indicators, plus explicit inferred Component wording. All matching rules are reported even when protection overrides them. Otherwise exclusion takes precedence over set-aside. Records matching no rule remain retained; retention is not a clinical validation.','',
        '## Rules and counts','', '| Rule | Matched | Protected | Responsible for disposition | Retained | Set aside | Excluded |','|---|---:|---:|---:|---:|---:|---:|']
    for row in rule_rows: lines.append('| '+row['rule']+' | '+' | '.join(str(row[k]) for k in ('matched','protected','responsible_for_disposition','retained','set_aside','excluded'))+' |')
    lines += ['', 'Counts overlap; do not sum them to obtain unique records. Responsible counts can also overlap within a disposition.','']
    lines += ['- **'+key+'**: '+definition for key,(_,definition) in SCREEN_RULES.items()]
    lines += ['', '## Class, Class Type and Scale','',
        'CLASS and CLASSTYPE act as contextual gates, never stand-alone exclusions. Laboratory type 1 supports only the narrow named biological-substance rule. Survey type 4 is combined with survey/PHENX class, question wording and score safeguards. Clinical type 2 constrains metadata. Nom is combined with device identity wording and identity-compatible Property; Doc with Find/Imp supports document set-asides; Set with Cmplx supports collections. Qn, Ord and Nom are never independently exclusion criteria. Full joint disposition × CLASS × CLASSTYPE × SCALE_TYP × PROPERTY counts are in screening_field_strata.csv.','',
        'Empty Method/Formula, laboratory membership, mathematical Property and ordinal/nominal scale never by themselves trigger exclusion or set-aside. Explicit result scores are guarded from the question/input rules. Ratio/fraction records without a confirmed divisor are not automatically set aside.','',
        '## Rule overlaps','', '| Rule A | Rule B | Both | Both without protection |','|---|---|---:|---:|']
    lines += [f"| {r['rule_a']} | {r['rule_b']} | {r['matched_both']} | {r['unprotected_both']} |" for r in overlaps if r['matched_both']]
    lines += ['', 'The overlap CSV also includes zero-count pairs.','', '## Representative examples','',
        'Examples are deterministic first matching identifiers, not a statistical sample or manual validation. The complete decisions contain every rule and source context.','']
    for key in SCREEN_RULES:
        examples=[(code,s) for code,s in screens.items() if key in s['matched_rules']][:3]
        lines.append('### '+key)
        lines.append('')
        if not examples:lines.append('No matching records under this conservative rule.')
        for code,s in examples:
            r=s['rule_context'];lines.append(f"- {code}: `{r['COMPONENT']}` — {s['disposition']}; CLASS={r['CLASS']}, CLASSTYPE={r['CLASSTYPE']}, scale={r['SCALE_TYP']}, Property={r['PROPERTY']}; protections: {', '.join(s['protection_rules']) or 'none'}.")
        lines.append('')
    lines += ['## Files and limitations','',
        'screening_retained, screening_set_aside and screening_excluded are supplied as CSV and JSON. Each JSON entry carries the exact original source_entry, computational_evidence and a separate screening object. Original terms, Parts, candidate evidence and query provenance are unchanged. screening_all.csv is the combined review view. screening_decisions.json records matched, responsible and overridden rules with source-field context. The summary records rules, hashes and timestamps.','',
        'Conservative lexical rules intentionally miss some cases. Classifications concern the working inventory, not clinical truth. A named substance could still be computationally measured; independent strong evidence always prevents its exclusion. Inferred Component wording is protected conservatively without semantic interpretation. Survey scores, named algorithms, ratio/fraction relationships and qualifiers can require later investigation. No broader inference is made from a zero rule count.']
    (output/'screening_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    manifest['screening']=summary
    generated=['screening_'+d+'.'+ext for d in partitions for ext in ('json','csv')]+['screening_all.csv','screening_summary.json','screening_report.md','screening_rule_counts.csv','screening_rule_overlaps.csv','screening_decisions.json','screening_field_strata.csv']
    manifest['outputs']=list(dict.fromkeys(manifest.get('outputs',[])+generated))
    with (output/'methods_report.md').open('a',encoding='utf-8') as f:f.write('\n## Automated screening\n\nRules '+SCREENING_VERSION+'; see screening_report.md. '+json.dumps(summary,ensure_ascii=False)+'\n')
    save_json(output/'run_manifest.json',manifest)
    return summary


def screen_previous_run(args):
    import shutil
    source=args.screen_run.expanduser().resolve()
    original=json.loads((source/'run_manifest.json').read_text())
    if original.get('status')!='complete':raise ValueError('Screening requires a complete source run')
    required=('terms.json','parts.json','candidate_inventory.csv','component_property_records.json','run_manifest.json')
    hashes={name:file_digest(source/name) for name in required}
    inventory={}
    for name in ('terms.json','parts.json'):
        for entry in json.loads((source/name).read_text()):
            identity=(entry['scope'],entry['identifier'])
            if identity in inventory:raise ValueError('Duplicate source identifier')
            inventory[identity]=entry
    run_id='C3_loinc_screening_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output=args.output_dir.expanduser().resolve()/run_id;output.mkdir(parents=True)
    for p in source.iterdir():
        if p.is_file():shutil.copyfile(p,output/p.name)
    save_json(output/'screening_source_manifest.json',original)
    shutil.copyfile(source/'methods_report.md',output/'screening_source_methods.md')
    manifest=dict(original)
    manifest.update(run_id=run_id,started_utc=now(),started_local=datetime.now().astimezone().isoformat(),
        execution_mode='screen_previous_run',utility_version=VERSION,build=BUILD,script_sha256=file_digest(Path(__file__)),requests=[],
        screening_source=dict(path=str(source),run_id=original['run_id'],hashes=hashes),status='running')
    (output/'utility_source.py').write_bytes(Path(__file__).read_bytes())
    (output/'methods_report.md').write_text('# Offline automated screening\n\nNo new discovery requests. Source methods and manifest are retained in screening_source_methods.md and screening_source_manifest.json. Existing query timestamps, comparisons, and characterizations are inherited, not newly executed.\n',encoding='utf-8')
    try:
        summary=screen_inventory(output,manifest,inventory);manifest['status']='complete'
        print('Screening output:',output);print(json.dumps(summary['inventory_counts'],indent=2))
    except BaseException:
        manifest['status']='incomplete';raise
    finally:
        manifest['ended_utc']=now()
        manifest['outputs']=list(dict.fromkeys(manifest.get('outputs',[])+['screening_source_manifest.json','screening_source_methods.md']))
        save_json(output/'run_manifest.json',manifest)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--screen-run', type=Path, help='Screen an existing characterized inventory offline; no discovery calls.')
    parser.add_argument('--characterize-run', type=Path, help='Annotate an existing complete candidate inventory; no discovery/API calls.')
    parser.add_argument('--refine-run', type=Path, help='Refine an original complete version 2 run locally using its cached release; no API calls.')
    parser.add_argument('--queries', type=Path)
    parser.add_argument('--baseline', type=Path, help='Previous complete run folder; otherwise newest complete sibling run is used.')
    parser.add_argument('--no-baseline', action='store_true', help='Disable automatic baseline selection.')
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--page-size', type=int, default=50)
    parser.add_argument('--timeout', type=float, default=30)
    parser.add_argument('--delay', type=float, default=0.5)
    args = parser.parse_args()
    if args.page_size < 1 or args.timeout <= 0 or args.delay < 0:
        parser.error('Page size and timeout must be positive; delay must be nonnegative.')
    if args.screen_run:
        if args.characterize_run or args.refine_run or args.queries or args.baseline or args.no_baseline:
            parser.error('--screen-run cannot be combined with other run modes')
        return screen_previous_run(args)
    if args.characterize_run:
        if args.refine_run or args.queries or args.baseline or args.no_baseline:
            parser.error('--characterize-run cannot be combined with discovery/refinement options')
        return characterize_previous_run(args)
    if args.refine_run:
        if args.queries or args.baseline or args.no_baseline:
            parser.error('--refine-run cannot be combined with --queries, --baseline, or --no-baseline')
        args.refine_run = args.refine_run.expanduser().resolve()
        return refine_previous_run(args)
    queries = json.loads(args.queries.read_text()) if args.queries else QUERIES
    if not isinstance(queries, list) or not queries:
        parser.error('Query library must be a nonempty array.')
    ids = set()
    for q in queries:
        if not isinstance(q, dict) or not all(isinstance(q.get(k), str) and q[k] for k in ('id', 'scope', 'query', 'purpose')):
            parser.error('Each query needs id, scope, query, purpose strings.')
        if not re.fullmatch(r'[A-Za-z0-9_-]+', q['id']) or q['id'].startswith('part_link_fetch_') or q['id'] in ids or q['scope'] not in ('loincs', 'parts'):
            parser.error('Query IDs must be unique safe filenames (part_link_fetch_ is reserved); scope must be loincs or parts.')
        ids.add(q['id'])
    if args.baseline and args.no_baseline:
        parser.error('--baseline and --no-baseline are mutually exclusive.')
    baseline = load_baseline(args)
    if not sys.stdin.isatty():
        parser.error('Run in Terminal for private credential entry.')
    username = input('LOINC username: ').strip()
    password = getpass.getpass('LOINC password (hidden): ')
    if not username or not password:
        parser.error('Credentials required.')
    authorization = 'Basic ' + base64.b64encode((username + ':' + password).encode()).decode()
    del username, password
    try:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
        tls_source = 'certifi ' + getattr(certifi, '__version__', 'unknown')
    except ImportError:
        context = ssl.create_default_context()
        tls_source = 'Python default certificate trust'
    opener = urllib.request.build_opener(NoRedirect(), urllib.request.HTTPSHandler(context=context))
    run_id = 'C3_loinc_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output = args.output_dir.expanduser().resolve() / run_id
    output.mkdir(parents=True)
    manifest = dict(run_id=run_id, started_utc=now(), started_local=datetime.now().astimezone().isoformat(),
                    query_library_version=QUERY_LIBRARY_VERSION,
                    query_library_sha256=hashlib.sha256(json.dumps(queries, sort_keys=True).encode()).hexdigest(),
                    baseline=baseline['metadata'] if baseline else None, verification_tests=[],
                    build=BUILD, part_traversal={'status':'not_started'},
                    utility_version=VERSION, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    python_version=platform.python_version(), platform=platform.system(), tls_trust=tls_source,
                    settings=dict(page_size=args.page_size, timeout=args.timeout, delay=args.delay,
                                  language='server default', term_sort='loinc_num', part_sort='server default'),
                    planned_queries=queries, queries=[], requests=[], warnings=[], status='running')
    (output / 'utility_source.py').write_bytes(Path(__file__).read_bytes())
    save_json(output / 'queries.json', queries)
    save_json(output / 'run_manifest.json', manifest)
    inventory, hits = {}, []
    print('Saving results to:', output, flush=True)
    try:
        verify_fields(opener, authorization, output, manifest, args)
        for query in list(queries):
            collect(query, opener, authorization, output, manifest, args, inventory, hits)
            manifest['queries'][-1]['verification'] = 'executed_with_field_controls_passed; relevance_not_adjudicated'
            time.sleep(args.delay)
        expand_parts(opener, authorization, output, manifest, args, inventory, hits)
        refine_inventory(output, manifest, inventory, hits, baseline)
        manifest['query_library_sha256'] = hashlib.sha256(json.dumps(manifest['planned_queries'],sort_keys=True).encode()).hexdigest()
        save_json(output/'queries.json',manifest['planned_queries'])
    except (Exception, KeyboardInterrupt) as exc:
        print('Stopped:', type(exc).__name__, str(exc))
        manifest['warnings'].append('Run stopped early: ' + type(exc).__name__ + ': ' + str(exc))
    finally:
        if 'refinement' not in manifest:
            attach_paths(inventory,manifest)
        finish(output, manifest, inventory, hits)
        analysis_exports(output, manifest, inventory, baseline)
        export_part_provenance(output, manifest, inventory, baseline)
        export_refinement(output, manifest)
        if manifest['status'] == 'complete':
            characterize_inventory(output,manifest,inventory)
    print('Run status:', manifest['status'])
    print('Methods report:', output / 'methods_report.md')
    print('Share methods_report.md and run_manifest.json first.')
    return 0 if manifest['status'] == 'complete' else 1


if __name__ == '__main__':
    sys.exit(main())
