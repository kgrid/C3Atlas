# FHIR example validation — 2026-12-06

Validated the actual JSON produced by the prototype generators, not separate hand-maintained examples.

| Check | Result |
| --- | --- |
| 22 capability CodeSystem fragments | 0 errors; 0 warnings |
| Two linked example collection Bundles | 0 errors; 8 warnings; 4 informational notices |
| Dependency-free consistency tests | Passed for all 22 records and both worked examples |
| Browser interactions | Copy JSON, package download, tab selection and arrow-key navigation, return to record, and links to worked examples checked |
| Download fidelity | Browser-downloaded lesion-classification package matched the validated JSON |

Official HL7 FHIR validator **7.0.1**, **FHIR R4 4.0.1**. Loaded custom extension definitions and CPG **2.0.0** extension/terminology resources. Used `-allow-example-urls true` because these are expressly synthetic examples and `-tx n/a` (no remote terminology service). Core terminology packages were available locally. Generated resources have no claimed future Inference profile.

The eight Bundle warnings are six notices that the UN M49 jurisdiction code system referenced by the included CPG artifacts was unavailable for terminology validation, and two recommendations to provide an Observation performer. No performer was invented for an example that does not represent an actual execution. Four informational notices concern terminology validation of MIME type `text/plain` and the CPG ValueSet without a remote terminology server.

Structural validation does not establish clinical correctness, complete terminology conformance, executable input mappings, real execution, or local operational capability. The embedded input documents are illustrative placeholders, and the example result values were not computed.

To reproduce generator consistency checks and export validation inputs:

```sh
node tests/fhir-examples.test.cjs /tmp/c3atlas-fhir-examples
```

For HL7 validation, validate the two `*-package.json` Bundles separately from the 22 `*-capability.json` fragments. Load the package CodeSystem and StructureDefinitions as supporting definitions; this avoids caching multiple CodeSystem fragments with the same canonical/version as competing terminology definitions. Use FHIR 4.0.1, allow example URLs, and document whether terminology validation is enabled.
