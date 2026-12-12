# C3Atlas Research Objects

This collection preserves studies and supporting research outputs in a continuing C3Atlas Research Object series. Its first member studies computation-related content in LOINC; future members may address other topics.

## Collection index

| Series identifier | Title | Topic | LOINC version | Release status |
| --- | --- | --- | --- | --- |
| C3Atlas-RO-0001 | [An Initial Analysis of Computation-related Records in LOINC](RO-0001-LOINC-Computational-Content/README.md) | Initial discovery, refinement, characterization, and screening of computation-related LOINC content | 2.83 | Working review copy assembled December 12, 2026; not a public release. Publication review remains pending. |

`C3Atlas-RO-0001` is the collection's stable local series identifier. It is separate from the descriptive directory name and any future crate version. It is not a DOI or an identifier issued by a public release service. The crate does not declare a crate version; the included software's version is independent.

The expanded directory is the canonical repository copy; no duplicate ZIP is included. The crate's own README supplies the study-level account and limitations. This is an initial analysis, not a complete inventory of computational content in LOINC.

## Preservation and rights review

The supplied crate is preserved without changes, including its scientific account, figures, metadata, checksums, and complete `LOINC-API-Search-1` Knowledge Object. Its nine membership files contain only a single `LOINC_NUM` column. Full LOINC records, Part records, and API response bodies have not been added.

The [LOINC license supplied with release 2.83](RO-0001-LOINC-Computational-Content/LICENSES/LoincLicense_5.8.txt) and [release attribution](RO-0001-LOINC-Computational-Content/provenance/loinc_2.83_release_metadata.json) remain with the crate. The software package's [MIT license](RO-0001-LOINC-Computational-Content/software/LOINC-API-Search-1/LICENSE) applies to that package, not automatically to LOINC material, the reports, figures, or the entire crate. No blanket crate or repository license is introduced.

**Unresolved license interpretation — reviewed December 12, 2026.** The [current official LOINC license](https://loinc.org/kb/license), last updated August 6, 2026, includes LOINC codes among its licensed artifacts. Section 9 addresses distribution and accompanying license/version information. Section 10.3 requires corresponding display names for extracted information incorporated into products, services, or documents. Section 8's exception concerns clinical messages and records; these research membership lists are not clearly within that exception. The published text does not expressly exempt identifier-only research membership lists. It is therefore unresolved whether these lists may be distributed in their approved form under Section 9 alone or are also subject to Section 10.3. Identifier-only content should not be treated as automatically exempt. Obtain clarification from the rights holder or an appropriate licensing review before public distribution; do not silently add display names or full records to the frozen crate. Section 11 provides a route for questions about uses not specifically addressed.

This note records an unresolved interpretation, not a determination of permission. It does not change the approved scientific content or its licensing.

## Repository-location validation

Validated on December 12, 2026 with `roc-validator` 0.14.0 against RO-Crate 1.3, using the expanded directory in this repository.

- Required-level validation: **passed, zero issues**. Three checks skipped: `ro-crate-1.3_9.1` (cite-as downloadability), `ro-crate-1.3_22.1` (web-resource availability), and `ro-crate-1.3_21.1` (detached-crate requirement, inapplicable to this attached crate). External-resource availability was not verified.
- Additional run including recommended and optional requirements: 55 recommended and 164 optional findings, with no required findings; 11 checks skipped. These include metadata enrichment recommendations and do not justify changing the frozen review copy without approval. The zero-issue result above applies only to required-level validation.
- All 42 extracted files match the supplied ZIP byte-for-byte. All entries in the supplied checksum manifest verify, local file references resolve, and all nine membership lists have exactly one `LOINC_NUM` column with unique values.

Reproduce required-level validation from the repository root after installing `roc-validator==0.14.0` in a separate environment:

```sh
rocrate-validator validate \
  --profile-identifier ro-crate-1.3 \
  --requirement-severity required \
  --skip-availability-check \
  --show-skipped-checks --no-paging \
  Research/RO-0001-LOINC-Computational-Content
```

No crate-relative paths or metadata needed modification for relocation. The series identifier is recorded in this collection index, leaving the supplied crate unchanged.
