# Proposed C3Atlas FHIR examples

The prototype demonstrates a path toward an **Inference profile of Observation**: a clinical conclusion associated with its inputs, a defined computational capability, and a versioned knowledge artifact. It does not yet define or claim conformance to that profile.

## Scope

- FHIR **R4 4.0.1**; CPG Case Feature Type extension from **HL7 Clinical Practice Guidelines 2.0.0**.
- Every record exports a one-concept draft `CodeSystem` fragment.
- Two worked examples add a `Library` and a synthetic `Observation`: **C3-10013-1**, Medication Regimen Complexity Index calculation; **C3-10019-8**, Meggitt–Wagner diabetic-foot lesion classification.
- JSON is generated locally, with copy and download controls. No FHIR server or clinical computation runs.

## Identity and conventions

Proposed terminology canonical URI:

`https://kgrid.github.io/C3Atlas/fhir/CodeSystem/capabilities`

The prototype reserves this URI in its example conventions; it is not a live terminology endpoint. The draft terminology version is `0.1.0`. Capability identity is the terminology URI plus the C3Atlas code; `Coding.version` identifies the terminology edition. Single-record exports use `content: fragment`; example packages include all 22 seed concepts with `content: complete` for this bounded prototype edition, not for the universe of clinical capabilities.

Two draft extension definitions are embedded and included in packages:

| Extension under `https://kgrid.github.io/C3Atlas/fhir/StructureDefinition/` | Context | Meaning |
| --- | --- | --- |
| `computational-capability` (`valueCoding`) | Library | Asserts that the described artifact implements the capability. |
| `computational-capability` (`valueCoding`) | Observation | Asserts that the result was produced using the capability. |
| `knowledge-artifact` (`valueCanonical`) | Observation | Identifies the Library describing the artifact, including its business version using `url\|version`. |

These assertions are proposed conventions, not verification of clinical correctness or execution. Library canonical URLs use `https://example.org/c3atlas/Library/…` and identify illustrative FHIR descriptions, not authoritative publications of the KOs. `Library.version` is the example representation version; native source identifiers, versions, metadata, and pinned repository revisions are preserved separately. No existing governed Library canonical identity is reassigned.

`Observation.code` describes the clinical result using text; no unverified LOINC mapping is asserted. The capability coding is in its own extension, not a second coding for the clinical finding. The published CPG `cpg-caseFeatureType` extension supplies `inferred`. `derivedFrom` references a contained illustrative input document; the synthetic patient is also contained.

## Downloads

**Download JSON** exports the selected CodeSystem fragment, Library, or Observation. An individual Observation retains a canonical link to the separately described Library; use the package for the linked example.

**Download example package** exports a collection Bundle containing the complete draft CodeSystem, both proposed extension definitions, the CPG extension and its supporting ValueSet and CodeSystem, and (for the two worked records) the Library and Observation. The included CPG resources retain their published identity and version.

## Boundaries and the future profile

The example patients, dates, input snapshots, and result values are synthetic. The result values were not calculated. Input documents illustrate linking only; neither a clinical input mapping nor sufficient inputs to reproduce the sample values are claimed. The MRCI source's external input schema remains unresolved. Observation `final` indicates the fictional result lifecycle, not approval or clinical validation.

The future profile should specify the conclusion and its clinical coding, supporting inputs, capability association, artifact identity/version, execution provenance, and uncertainty where appropriate. Execution provenance, runtime identity, uncertainty representation, and validation against native clinical algorithms remain future work. A capability assertion alone does not establish that an organization performed a computation.

## Validation

Run the dependency-free consistency checks with:

```sh
node tests/fhir-examples.test.cjs
```

Pass an output directory to export the exact generated fragments and two example packages for external validation. The tests check all 22 capability exports, package identity uniqueness, contained-reference resolution, association codes and versions, and separation of capability, artifact, and clinical-result identities.

The initial examples were checked with the official HL7 FHIR validator 7.0.1 against R4 4.0.1, loading the embedded custom definitions and CPG 2.0.0 definitions. Example URLs are explicitly allowed. Validation uses `-tx n/a`: no remote terminology-server validation is claimed. See [the validation report](FHIR-VALIDATION.md) for results and remaining warnings.
