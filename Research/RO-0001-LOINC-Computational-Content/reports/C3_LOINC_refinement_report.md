# C3Atlas LOINC discovery refinement — version 2.1

Completed December 10, 2026. LOINC release: **2.83**.

The refined inventory contains **10,516 candidate LOINC records**, compared with **75,136** previously. The final comparison eliminates **64,710** previous records and adds **90** records absent from the previous inventory: a net reduction of **64,620 (86.0%)**. These remain discovery candidates, not established computational capabilities.

## Changes and measured contributions

The following counts apply changes in the stated order. Additions at a step include records restored after Description filtering. This ordering makes the totals reconcile without double-counting overlapping searches.

| Change | Eliminated at step | Added at step | Of additions: restored previous records | Of additions: new to previous inventory | Inventory after step |
|---|---:|---:|---:|---:|---:|
| Previous inventory | — | — | — | — | 75,136 |
| Whole-word DefinitionDescription filter | 70,956 | 0 | 0 | 0 | 4,180 |
| Add inferred and inference | 0 | 73 | 15 | 58 | 4,253 |
| Exact ratio/fraction Property searches | 0 | 5,995 | 5,986 | 9 | 10,248 |
| All populated FORMULA values | 0 | 268 | 245 | 23 | **10,516** |

Independent support counts overlap: the added vocabulary supports **77** records, Property searches **6,507**, and populated FORMULA **897**. The audit files preserve record identifiers for the sequential changes, query-specific counts, and final baseline comparison.

## Search behavior

- Retain all 66 original API queries, including existing Method and Component searches and existing Part searches.
- A Description query contributes a record only when its own keyword matches the actual `DefinitionDescription` field as a case-insensitive whole word. For example, `ratio` does not match `concentration` or `ratios`. Other description/reference fields cannot satisfy this filter. A record remains eligible through any independent accepted query or Part association.
- Add `inferred` and `inference` as separate case-insensitive whole-word searches of Component, Method, and DefinitionDescription in the matching official release table.
- Select Property codes from official Property Parts whose display labels contain the whole word `ratio` or `fraction`. Search the actual PROPERTY column by exact code equality. This release supplies **41 values**, recorded with their labels and Part identifiers in `property_search_values.json`.
- Scan every record in the main release table for nonempty, non-whitespace `FORMULA`. All **897** such records are included, with a separate `formula_inventory.csv`.
- Keep all statuses and laboratory records eligible. No new clinical classification or inference of computational dependencies is introduced.

The original API results remain the primary discovery source. The additional vocabulary and structured searches use the release archive already required for Part-to-Term expansion. They are explicitly labeled local release searches in provenance and methods; they are not represented as newly executed API queries. No investigation of Search API matching behavior was undertaken.

## Execution and verification

This comparison reprocessed the saved complete API run `C3_loinc_20261209T231214439284Z`, using its cached, checksum-verified LOINC 2.83 release archive. No new authenticated API calls were needed. The full release scan covered **112,405** records.

All **374** discovered Parts and their links to **880** distinct Terms were retained. All 880 associated Terms remain in the candidate inventory. All **503** records with Method mentioning Calculated remain. The final Method groups are:

| Method group | Records |
|---|---:|
| Mentions Calculated | 503 |
| Other populated Method | 4,519 |
| Empty Method | 5,494 |
| Total | **10,516** |

Regression checks passed for word boundaries and case, preservation through independent Method and Part paths, whitespace-only formulas, exact Property matching, overlapping additions, pagination, deduplication, Part traversal, baseline comparisons, and export escaping. Full-data checks independently reconciled final additions/removals, retention of existing Method/Component matches, Part-associated Terms, and exhaustive FORMULA coverage.

Filtering restricts candidate inclusion; it does not establish clinical specificity through manual adjudication. Property matches can include directly observed or measured quantities. Whole-word matching intentionally does not expand word stems or plurals. Local release records do not include API-only enrichments; existing API record content is preserved wherever available.

## Inspecting and reproducing

Open `candidate_inventory.csv` for spreadsheet review, or `candidate_inventory.html` for a searchable view. Its description column now shows only DefinitionDescription; original API enrichments remain available in JSON. `description_filter_audit.csv` identifies rejected Description pathways, while raw API responses remain in the original run folder. `retrieval_query_ids` preserves pre-filter provenance; `query_ids` and discovery paths identify accepted support. Query-hit rows include `accepted_pathway`.

`refinement_change_counts.csv` summarizes contributions; `refinement_record_changes.csv` identifies eliminations and sequential additions/restorations; `run_comparison.csv` compares every identifier with the previous inventory. `methods_report.md` and `run_manifest.json` retain timestamps, source hashes, exact search predicates, and execution evidence. Original API timestamps are retained and labeled reused, not newly executed.

To repeat this refinement without credentials (adjust the script path if necessary):

```bash
python3 C3_loinc_api_query.py --refine-run the source folder/C3_loinc_20261209T231214439284Z
```

To perform a fresh authenticated search, run the script normally. It retains the existing API queries and Part expansion, then applies the same refinement and release-table searches. `--baseline PREVIOUS_RUN_FOLDER` selects an explicit comparison run. The original inventories are never overwritten.
