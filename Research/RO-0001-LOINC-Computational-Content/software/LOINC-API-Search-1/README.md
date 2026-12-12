# C3Atlas LOINC API Search and Analysis Utility (Knowledge Object)

**Knowledge Object version:** 1.0  
**Bundled utility version:** 2.3.0  
**Rights holder:** Knowledge Systems Lab, University of Michigan  
**License:** MIT (for the software and query configuration in this package)

This is a standalone Knowledge Object for the Python utility used in the
initial C3Atlas study of computation-related LOINC content. It bundles the
current unified implementation and its 66-query configuration. Earlier
versions and the separate probe are not part of this application package.

## Identifier

The current project identifier is `LOINC-API-Search-1`. It is a
project-local identifier, not yet a globally resolvable URI. The `@id` in
`metadata.json` is package-relative so the KO can be embedded in an RO-Crate.
For long-term reuse across Research Objects, the preferred next step is to
register a persistent project namespace and use a URI such as
`https://w3id.org/c3atlas/ko/loinc-api-search-1`, after that exact namespace and
path have been approved and registered. Do not treat that example URI as
assigned yet. A DOI can later identify a citable, versioned KO or RO release;
it should supplement the stable project identifier rather than replace the
crate-relative `@id`.

## What it provides

One CLI service has four operating modes: authenticated LOINC Search API
discovery; offline refinement of a complete earlier run; offline
characterization; and offline screening. The command interface and input
requirements are in `service/help.txt`. The script's 66 built-in queries match
`implementation/queries.json`, which was used in the completed expanded API
run.

The application identifies candidate LOINC content and processes candidate
inventories using explicit rules. Search results and retention decisions
are not themselves proof that a term represents a computational capability.

## Included files

- `metadata.json` — KOIO 2.1 linked metadata describing the Knowledge Object,
  its service and knowledge parts, implementation, and documentation.
- `implementation/V2.3_C3_loinc_api_query.py` — v2.3.0 source with the MIT
  copyright and SPDX notice added; computational code otherwise unchanged.
- `implementation/queries.json` — 66-query JSON configuration, matching the
  script's embedded defaults and the completed expanded API run.
- `service/help.txt` — CLI service specification and invocation guide.
- `LICENSE` — MIT License for the software and query configuration.

No run output, API response, LOINC release table, or full LOINC record is
included. When executed, the software writes full response and record data to
a run folder. Keep run folders outside the RO-Crate; if LOINC membership lists
are included in the crate, use only one-column `LOINC_NUM` identifier files.
LOINC-derived content remains subject to the applicable LOINC terms; the MIT
license in this KO does not relicense LOINC material.

## Provenance

Original source file: `V2.3_C3_loinc_api_query.py`
Original source SHA-256 (before adding license notice):
`3a566580293b3e853834a0fcaf0f1e3eb74bcde01e29a50370a5f44bea3037aa`
Packaged source SHA-256:
`4689721508b5dc2fd95fe5148f203d2bdc5fff24c2019e10f1f8f732a0a84b39`
Query configuration: 66 entries, identical to the source script defaults and
the `queries.json` saved in the completed expanded API run.

The package uses the official KOIO 2.1 context. Its `@id` is intentionally
local to this package pending approval of a persistent C3Atlas identifier.
