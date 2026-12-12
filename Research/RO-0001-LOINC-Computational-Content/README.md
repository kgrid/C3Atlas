# An Initial Analysis of Computation-related Records in LOINC

This working review copy was assembled and delivered on December 12, 2026; it is not a public release. This Research Object preserves an initial study of computation-related content in LOINC release 2.83. It is intended as the first in a series of C3Atlas Research Objects; the series is not limited to LOINC studies. This crate records the methods, findings, selected aggregate outputs, a complete Knowledge Object for the search and analysis utility, and identifier-only LOINC membership lists.

## Scientific scope

The study began with a broad API candidate inventory, refined it using the LOINC 2.83 release, characterized Component–Property patterns, and applied deterministic screening rules. The final screening dispositions were 9,288 retained, 1,168 set aside, and 60 excluded from 10,516 refined candidates. These are study-rule dispositions, not clinical adjudications. The frozen graphics are included unchanged.

The study also reports a simple estimated overlap range based on approximately 1× to 3× the current findings. It is an estimate for this initial analysis, not a claim about all clinical computation. The phenotype-related search is reported separately with its lexical limitations.

## Contents

- `software/LOINC-API-Search-1/` — complete KO, identifier `LOINC-API-Search-1`, version 1.0; the KO’s MIT license applies to its software package, not to LOINC material or the entire Research Object.
- `ids/` — membership lists with exactly one `LOINC_NUM` column and one unique identifier per row.
- `reports/` — refinement, characterization, screening, API-methods, and aggregate phenotype-search reports. Record-level examples have been removed from the crate copies.
- `data/` — aggregate tables and summaries only.
- `figures/` — the two frozen study graphics, unchanged.
- `provenance/` — sanitized run summaries, release metadata, and file checksums.
- `LICENSES/LoincLicense_5.8.txt` — the license text from the LOINC 2.83 release.

## LOINC data and reproducibility

No full LOINC term records, Part records, or API response bodies are included. Any crate file listing LOINC term membership contains only `LOINC_NUM`. Aggregate tables contain counts or strata, not individual record rows. The official LOINC 2.83 release is identified in `provenance/loinc_2.83_release_metadata.json` and is not duplicated here. Re-running data-dependent processing requires access to that release; repeating API retrieval additionally requires LOINC Search API access and credentials. The crate preserves enough provenance to distinguish original API discovery from later offline refinement, characterization, screening, and identifier-only curation.

The LOINC license applies to LOINC-derived material according to its terms. The MIT license in the KO does not relicense LOINC data. The crate metadata links to a rights-status statement: no blanket license is asserted for the entire Research Object.

## Limitations

The candidate sets and screening results reflect the described search strategy, version, and deterministic rules. Retention does not establish a computational capability; set-aside or exclusion does not establish that a record could never be useful in computation. Explicit EHR terms were not found in the specified phenotype-related search fields, but that does not establish the absence of EHR-based computable phenotypes. The source workbook files were not treated as evidence of manual adjudication.
