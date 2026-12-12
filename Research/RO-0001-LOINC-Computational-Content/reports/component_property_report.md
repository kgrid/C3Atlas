# Component–Property characterization

Utility 2.2.0; characterization rules 1.0.0. Generated 2026-12-10T11:52:59.970468+00:00.

LOINC release(s): 2.83. All 10516 candidate records retained. No API discovery requests were made by this analytical step.

## Scope and interpretation

Evidence flags are nonexclusive descriptions of source content. They do not establish that a clinical result was produced computationally. Distinct Component–Property pairs are not counts of distinct C3Atlas capabilities. No expression is resolved to another LOINC code. No clinical reasoning or AI classification is applied.

The [LOINC Component/Divisor convention](https://loinc.org/kb/users-guide/major-parts-of-a-loinc-term/component) places a slash between numerator and divisor in the principal analyte. This parser accepts a single slash before the first caret, with nonempty expressions. Caret-delimited challenge/adjustment text is preserved separately without assigning its scope. Slashes in qualifiers, multiple slashes, and missing expressions are retained as review exceptions; literal left/right candidates remain available.

## Summary

| Population | Records | Distinct Component–Property pairs | Explicit divisor | No slash | Slash needs review |
|---|---:|---:|---:|---:|---:|
| All candidates | 10516 | 6978 | 5720 | 707 | 80 |
| Ratio/fraction Properties | 6507 | 4068 | 5720 | 707 | 80 |

4237 explicit-divisor records have both METHOD_TYP and FORMULA empty. 5576 have neither a matched explicit computational Method designation nor a populated FORMULA (their Methods may otherwise be populated).

## Property frequencies

All Property frequencies are exported in component_property_frequencies.csv; the ratio/fraction subset follows.

| Property | Records | Distinct pairs | Explicit divisor | No slash | Review |
|---|---:|---:|---:|---:|---:|
| NFr | 2273 | 1168 | 2114 | 159 | 0 |
| SRto | 960 | 747 | 947 | 12 | 1 |
| MRto | 877 | 615 | 869 | 6 | 2 |
| Ratio | 434 | 316 | 269 | 92 | 73 |
| MFr | 421 | 218 | 346 | 75 | 0 |
| AFr | 265 | 264 | 255 | 10 | 0 |
| VFr | 252 | 156 | 154 | 97 | 1 |
| SFr | 150 | 61 | 143 | 7 | 0 |
| RelRto | 148 | 143 | 136 | 12 | 0 |
| LenRto | 108 | 57 | 33 | 75 | 0 |
| CFr | 90 | 57 | 88 | 1 | 1 |
| NFr.DF | 89 | 23 | 89 | 0 | 0 |
| MFr.DF | 81 | 27 | 68 | 13 | 0 |
| VelRto | 77 | 25 | 49 | 28 | 0 |
| LenFr | 70 | 26 | 4 | 66 | 0 |
| NRto | 58 | 40 | 57 | 1 | 0 |
| TRto | 31 | 26 | 11 | 19 | 1 |
| CRto | 21 | 16 | 21 | 0 | 0 |
| VRto | 17 | 14 | 12 | 5 | 0 |
| CFr.DF | 12 | 11 | 11 | 0 | 1 |
| PresRto | 10 | 10 | 9 | 1 | 0 |
| VFr.DF | 10 | 4 | 10 | 0 | 0 |
| SatFr | 7 | 7 | 0 | 7 | 0 |
| TimeFr | 6 | 6 | 1 | 5 | 0 |
| AreaFr | 5 | 5 | 3 | 2 | 0 |
| EngRatFr | 5 | 5 | 4 | 1 | 0 |
| VRatRto | 5 | 1 | 5 | 0 | 0 |
| AreaRto | 4 | 4 | 2 | 2 | 0 |
| LnRto | 4 | 2 | 4 | 0 | 0 |
| LogLenRto | 4 | 2 | 0 | 4 | 0 |
| ElpotRto | 2 | 1 | 0 | 2 | 0 |
| SFr.DF | 2 | 2 | 2 | 0 | 0 |
| CircFr | 1 | 1 | 1 | 0 | 0 |
| ColorRto | 1 | 1 | 0 | 1 | 0 |
| CompliRto | 1 | 1 | 1 | 0 | 0 |
| EngFr | 1 | 1 | 0 | 1 | 0 |
| EntSRto | 1 | 1 | 1 | 0 | 0 |
| MFrDiff | 1 | 1 | 0 | 1 | 0 |
| PPresRto | 1 | 1 | 1 | 0 | 0 |
| VFrDiff | 1 | 1 | 0 | 1 | 0 |
| VRtoPctDiff | 1 | 1 | 0 | 1 | 0 |

## Method and Formula strata

Counts below cover ratio/fraction records. The CSV contains the complete Property × structure × Method presence × Formula presence stratification.

| Structure | Method populated | Formula populated | Records |
|---|---|---|---:|
| explicit_analyte_divisor | False | False | 4237 |
| explicit_analyte_divisor | False | True | 25 |
| explicit_analyte_divisor | True | False | 1394 |
| explicit_analyte_divisor | True | True | 64 |
| no_explicit_slash | False | False | 273 |
| no_explicit_slash | False | True | 33 |
| no_explicit_slash | True | False | 285 |
| no_explicit_slash | True | True | 116 |
| qualifier_slash_review | False | False | 64 |
| qualifier_slash_review | False | True | 1 |
| qualifier_slash_review | True | False | 15 |

## Nonexclusive computational evidence

Explicit Method uses whole-word calculated, calculation, computed, or derived (excluding the phrase computed tomography). Estimated/predicted/inferred and named algorithms are not automatically treated as explicit computation designations. These conservative lexical rules are not exhaustive. Component/Description indicators use the existing vocabulary, whole words and case-insensitive matching; Description means DefinitionDescription only. Mathematical Property means the existing ratio/fraction list. Part evidence requires an actual retained Part association. These indicators are computed from source fields and links, independently of the query that retrieved the record.

| Evidence | Records |
|---|---:|
| evidence_explicit_method | 572 |
| evidence_component_property_structure | 5720 |
| evidence_formula | 897 |
| evidence_component_terminology | 2121 |
| evidence_mathematical_property | 6507 |
| evidence_description_terminology | 1914 |
| evidence_part_association | 880 |

Pairwise overlaps (diagonal counts omitted below; exact multi-indicator patterns are exported separately):

| Evidence A | Evidence B | Both |
|---|---|---:|
| evidence_explicit_method | evidence_component_property_structure | 65 |
| evidence_explicit_method | evidence_formula | 202 |
| evidence_explicit_method | evidence_component_terminology | 74 |
| evidence_explicit_method | evidence_mathematical_property | 131 |
| evidence_explicit_method | evidence_description_terminology | 108 |
| evidence_explicit_method | evidence_part_association | 504 |
| evidence_component_property_structure | evidence_formula | 89 |
| evidence_component_property_structure | evidence_component_terminology | 23 |
| evidence_component_property_structure | evidence_mathematical_property | 5720 |
| evidence_component_property_structure | evidence_description_terminology | 177 |
| evidence_component_property_structure | evidence_part_association | 49 |
| evidence_formula | evidence_component_terminology | 154 |
| evidence_formula | evidence_mathematical_property | 239 |
| evidence_formula | evidence_description_terminology | 202 |
| evidence_formula | evidence_part_association | 183 |
| evidence_component_terminology | evidence_mathematical_property | 157 |
| evidence_component_terminology | evidence_description_terminology | 637 |
| evidence_component_terminology | evidence_part_association | 424 |
| evidence_mathematical_property | evidence_description_terminology | 245 |
| evidence_mathematical_property | evidence_part_association | 125 |
| evidence_description_terminology | evidence_part_association | 222 |

## Examples and exceptions

Record-level examples are omitted from this crate copy. Aggregate findings and methods are retained.

## Reproducibility and outputs

The source analysis used row-level tables that are not included. This crate preserves aggregate outputs and identifier-only membership lists.

Full-record source and intermediate files are excluded. The crate contains only the aggregate tables and one-column identifier lists named in its README.

Hashes, rule versions, literal vocabularies, Property values and source documentation are recorded in component_property_summary.json and the run manifest. An offline characterization records its source run and file hashes without relabeling previous API requests as new.
