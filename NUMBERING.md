# C3Atlas Computational Capability Numbering Scheme

**Version 1.1 · December 16, 2026**

**Identifier:** https://c3atlas.org/position/numbering

## Purpose and scope

This specification defines the C3-prefixed numbering scheme for identifying clinical computational capabilities in C3Atlas.

The keywords MUST, MUST NOT, and SHOULD express requirements within C3Atlas, not an external standard.

**C3Atlas numbers identify clinical computational capabilities, not the Capability Records that describe them.**

Computational capability identity is established in accordance with [Computational Capability Identity](Positions/IDENTITY.md). Eligibility for identifier assignment is governed by the [Inclusion Policy](Positions/INCLUSION.md).

Capability Record identifiers are systematically derived from their associated computational capability identifiers in accordance with [Namespace and URI Organization](Positions/NAMESPACE.md). Separate numbering systems for computational capabilities and Capability Records are not required.

## Canonical format

A code has the form **`C3-<number>-<check digit>`**, for example **`C3-10001-6`**.

- `C3-` is a literal, uppercase prefix and MUST be retained in display, storage, and exchange.
- The number is a decimal integer starting at **10001**, without leading zeros, signs, or grouping separators. Its length may grow; five digits is not a fixed-width limit.
- The final character is a single decimal Luhn Mod 10 check digit calculated from the number alone.
- Both separators are ASCII hyphens (`-`). Whitespace and alternative dash characters are not canonical.
- Codes MUST be stored as strings.

The numeric body conveys no information about clinical domain, computational inputs, computational results, computational method, implementation, source, typological classification, curatorial level, Record Status, quality, or version.

Starting at 10001 is a presentation convention; it does not imply 10,000 preceding computational capabilities.

## Allocation and persistence

1. Assign permanent C3Atlas codes under C3Atlas authority only upon satisfaction of all inclusion criteria. Suggested computational capabilities MUST NOT receive permanent C3Atlas codes.
2. Allocate the next unused integer through one coordinated repository change. Do not allocate independently in concurrent branches without reconciling assignments before merge.
3. Preserve the complete assigned code in its associated Capability Record, in accordance with the applicable Capability Record template. Never calculate identity from array position, sorting, filtering, or the current record count.
4. Never reuse an assigned code. Archiving a Capability Record, correcting an erroneous identification, or resolving duplicate identifications does not release an assigned code for reuse. Retain the allocation history.
5. Preserve the code through editorial corrections, naming changes, classification changes, record refinement, Record Status changes, and other changes that do not alter established computational capability identity.
6. Meaningful semantic differences in computational inputs, computational results, or both may warrant distinct codes. Substantive corrections to established capability identities require explicit editorial determination.
7. Identify computational capabilities independently of their implementations. Knowledge Object identifiers, implementation identifiers, and implementation versions remain source references, not C3Atlas codes.

The initial prototype allocation was **10001–10022**. Following that allocation, the next available numeric body was **10023**, yielding **`C3-10023-0`**.

Until a separate allocation registry is introduced, the dataset and the historical migration table below document the initial assignments.

Future allocations MUST preserve allocation history, including codes associated with Archived Capability Records, and maintain the next-available numeric body.

Capability Record creation and modification timestamps are maintained independently of code assignment. C3Atlas release-level versioning does not alter assigned codes.

## Check-digit algorithm

Only the numeric body participates. The `C3-` prefix and hyphens are excluded.

1. Traverse the body from right to left.
2. Double the rightmost digit, then every second digit to its left.
3. For a doubled value greater than 9, subtract 9 (equivalent to summing its digits).
4. Add the resulting values, including the undoubled digits.
5. Compute `check = (10 - (sum % 10)) % 10`.

For body `10001`, the transformed digits sum to `2 + 0 + 0 + 0 + 2 = 4`. The check digit is `6`, giving **`C3-10001-6`**.

If the sum is already a multiple of 10, the check digit is `0`.

Validation MUST check canonical syntax, a numeric body of at least 10001, and the calculated check digit.

Allocation registry and Capability Record dataset validation MUST additionally reject duplicate assignments and duplicate authoritative Capability Records.

A valid checksum does not establish that a code has been assigned, that its associated Capability Record satisfies inclusion criteria, or that a computational capability is scientifically valid, clinically useful, currently available, or operationally implemented.

The checksum is not a cryptographic integrity mechanism.

| Valid code | Numeric body | Check digit |
|---|---|---|
| `C3-10001-6` | `10001` | `6` |
| `C3-10002-4` | `10002` | `4` |
| `C3-10003-2` | `10003` | `2` |
| `C3-10004-0` | `10004` | `0` |
| `C3-10005-7` | `10005` | `7` |
| `C3-10022-2` | `10022` | `2` |
| `C3-10023-0` | `10023` | `0` |

Reject, for example, `C3-10001-7` (wrong check digit), `10001-6` (missing prefix), `c3-10001-6` (wrong case), and `C3-010001-6` (leading zero).

Search may be case-insensitive and accept partial strings; that does not relax canonical identifier validation.

## Relationship to the C3Atlas namespace

C3Atlas codes provide the basis for constructing persistent URIs under the foundational C3Atlas namespace, `https://c3atlas.org/`.

For example:

| Identification element | Identifier |
|---|---|
| C3Atlas code | `C3-10001-6` |
| Computational capability URI | `https://c3atlas.org/capability/C3-10001-6` |
| Capability Record URI | `https://c3atlas.org/record/C3-10001-6` |

The computational capability URI and Capability Record URI identify distinct entities while sharing the same underlying C3Atlas code.

In JSON-LD representations, the identity of the computational capability MUST remain distinguishable from the identity of its Capability Record.

The representation of identifiers in Capability Records is governed by the applicable Capability Record template.

URI construction, persistence, dereferenceability, and namespace stewardship are governed by [Namespace and URI Organization](Positions/NAMESPACE.md).

## Relationship to LOINC

The numeric body, hyphen, and Mod 10 check digit are inspired by [LOINC's numeric identifiers](https://loinc.org/kb/users-guide/calculating-mod-10-check-digits).

The fixed `C3-` prefix distinguishes the full code from LOINC codes even when the numeric portions coincide.

This is a C3Atlas convention, **not LOINC terminology or an implementation of LOINC's alphabetic-prefix checksum rules**. The prefix is validated as syntax, not included in the checksum.

Where C3Atlas codes are displayed in tabular representations, the column SHOULD be labeled **C3Atlas code**.

Terminology exchange requiring a separate coding-system identifier SHOULD use an explicitly governed C3Atlas coding-system identifier. The establishment of such an identifier is distinct from the construction of individual computational capability URIs.

## Historical prototype migration

The following table documents the initial allocation of C3Atlas codes to the 22 prototype capabilities.

Previous `C3-DEMO-*` identifiers are historical aliases. They are not canonical C3Atlas codes and MUST NOT be reassigned.

These aliases should be preserved in the allocation history and may support historical lookup and search.

At the time of the initial migration, all 22 prototype records retained their **Source-derived draft** review designation. This is historical information about the prototype and does not constitute a current C3Atlas curatorial level or Record Status.

Migration into the numbering scheme did not, by itself, establish satisfaction of subsequently adopted inclusion criteria or Capability Record template requirements.

| Previous alias | C3Atlas code | Capability |
|---|---|---|
| `C3-DEMO-001` | `C3-10001-6` | Three-year liver cancer risk prediction |
| `C3-DEMO-002` | `C3-10002-4` | Three-year liver cancer risk interpretation |
| `C3-DEMO-003` | `C3-10003-2` | Prostate cancer risk calculation |
| `C3-DEMO-004` | `C3-10004-0` | Six-year lung cancer risk interpretation |
| `C3-DEMO-005` | `C3-10005-7` | Six-year lung cancer risk prediction |
| `C3-DEMO-006` | `C3-10006-5` | Prostate cancer risk interpretation |
| `C3-DEMO-007` | `C3-10007-3` | PHQ-9 total score interpretation |
| `C3-DEMO-008` | `C3-10008-1` | HLA-B–based abacavir recommendations |
| `C3-DEMO-009` | `C3-10009-9` | CYP2C19-based clopidogrel recommendations |
| `C3-DEMO-010` | `C3-10010-7` | CYP2C19 genotype-to-phenotype translation |
| `C3-DEMO-011` | `C3-10011-5` | Opioid presence detection |
| `C3-DEMO-012` | `C3-10012-3` | Opioid–benzodiazepine co-prescribing detection |
| `C3-DEMO-013` | `C3-10013-1` | Medication Regimen Complexity Index calculation |
| `C3-DEMO-014` | `C3-10014-9` | Post-PCI bleeding risk estimation |
| `C3-DEMO-015` | `C3-10015-6` | Post-PCI myocardial infarction / stent-thrombosis risk estimation |
| `C3-DEMO-016` | `C3-10016-4` | Abdominal aortic aneurysm screening recommendation |
| `C3-DEMO-017` | `C3-10017-2` | Prediabetes and type 2 diabetes screening recommendation |
| `C3-DEMO-018` | `C3-10018-0` | Statin primary-prevention recommendation |
| `C3-DEMO-019` | `C3-10019-8` | Meggitt–Wagner diabetic-foot lesion classification |
| `C3-DEMO-020` | `C3-10020-6` | Diabetic-foot ulcer healing prognosis at 16 weeks |
| `C3-DEMO-021` | `C3-10021-4` | Diabetic-foot ulcer HBOT guideline-branch determination |
| `C3-DEMO-022` | `C3-10022-2` | Outpatient HBOT regimen execution-burden estimation |

## Specification maintenance

C3Atlas is responsible for maintaining the integrity of its numbering scheme, allocation history, and validation procedures.

Numbering administration SHOULD be automated wherever practicable.

This specification is versioned independently of Capability Records, Capability Record templates, and C3Atlas releases.

Changes to this specification MUST preserve previously assigned canonical codes.

## Revision history

| Version | Date | Changes |
|---|---|---|
| 1.0 | December 5, 2026 | Established the canonical numbering format, allocation procedures, check-digit algorithm, and initial prototype migration. |
| 1.1 | December 16, 2026 | Clarified that codes identify computational capabilities rather than Capability Records. Reconciled the specification with the C3Atlas namespace, JSON-LD representation, inclusion policy, record administration, and template architecture. Preserved the numbering format, check-digit algorithm, and historical allocations. |
