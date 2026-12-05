# C3Atlas record numbering scheme

**Version 1.0 · December 5, 2026**

This specification defines the C3-prefixed scheme for the C3Atlas (AtlasC3) prototype. The keywords MUST, MUST NOT, and SHOULD express requirements within this project, not an external standard.

## Canonical format

A code has the form **`C3-<number>-<check digit>`**, for example **`C3-10001-6`**.

- `C3-` is a literal, uppercase prefix and MUST be retained in display, storage, and exchange.
- The number is a decimal integer starting at **10001**, without leading zeros, signs, or grouping separators. Its length may grow; five digits is not a fixed-width limit.
- The final character is a single decimal Luhn Mod 10 check digit calculated from the number alone.
- Both separators are ASCII hyphens (`-`). Whitespace and alternative dash characters are not canonical.
- Codes MUST be stored as strings.

The numeric body conveys no clinical category, method, source, review status, or version. Starting at 10001 is a presentation convention; it does not imply 10,000 preceding records.

## Allocation and persistence

1. Allocate the next unused integer through one coordinated repository change. Do not allocate independently in concurrent branches without reconciling assignments before merge.
2. Store the complete assigned code in the record's `id` field. Never calculate identity from array position, sorting, filtering, or the current record count.
3. Never reuse a released code, including after retirement, merger, or deletion from the active display. Retain an allocation history for retired assignments.
4. Preserve the code through editorial corrections, classification changes, and review-status changes. A materially different computation requires identity review and may require a new code; record versions remain separate.
5. Identify the capability independently of its implementations. Existing KO identifiers and versions remain source references, not Atlas codes.

The initial allocation is **10001–10022**. The next available body is **10023**, yielding **`C3-10023-0`**. Until a separate registry is introduced, the embedded dataset and the migration table below record the initial assignments. Future releases MUST preserve allocation history, including retired codes, and update the next-available value.

## Check-digit algorithm

Only the numeric body participates. The `C3-` prefix and hyphens are excluded.

1. Traverse the body from right to left.
2. Double the rightmost digit, then every second digit to its left.
3. For a doubled value greater than 9, subtract 9 (equivalent to summing its digits).
4. Add the resulting values, including the undoubled digits.
5. Compute `check = (10 - (sum % 10)) % 10`.

For body `10001`, the transformed digits sum to `2 + 0 + 0 + 0 + 2 = 4`. The check digit is `6`, giving **`C3-10001-6`**. If the sum is already a multiple of 10, the check digit is `0`.

Validation MUST check canonical syntax, a body of at least 10001, and the calculated check digit. Dataset validation MUST additionally reject duplicate codes. A valid checksum does not prove that a code has been assigned or that its record is clinically valid, curated, or operationally implemented. It is not a cryptographic integrity mechanism.

| Valid code | Numeric body | Check digit |
|---|---|---|
| `C3-10001-6` | `10001` | `6` |
| `C3-10002-4` | `10002` | `4` |
| `C3-10003-2` | `10003` | `2` |
| `C3-10004-0` | `10004` | `0` |
| `C3-10005-7` | `10005` | `7` |
| `C3-10022-2` | `10022` | `2` |
| `C3-10023-0` | `10023` | `0` |

Reject, for example, `C3-10001-7` (wrong check digit), `10001-6` (missing prefix), `c3-10001-6` (wrong case), and `C3-010001-6` (leading zero). Search may be case-insensitive and accept partial strings; that does not relax canonical identifier validation.

## Relationship to LOINC

The numeric body, hyphen, and Mod 10 check digit are inspired by [LOINC's numeric identifiers](https://loinc.org/kb/users-guide/calculating-mod-10-check-digits). The fixed `C3-` prefix distinguishes the full code from LOINC codes even when the numeric portions coincide.

This is a C3Atlas convention, **not LOINC terminology or an implementation of LOINC's alphabetic-prefix checksum rules**. The prefix is validated as syntax, not included in the checksum. Display the column as **C3Atlas code**. Future terminology exchange SHOULD also carry an explicitly governed C3Atlas coding-system identifier; this specification does not register or invent such a URI.

## Prototype migration

The 22 existing records retain their contents and receive the assignments below. Previous `C3-DEMO-*` identifiers are preserved in each record's `aliases` array for search. They are not canonical codes and MUST NOT be reassigned. All records retain their **Source-derived draft** review status.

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
