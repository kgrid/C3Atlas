# C3Atlas

**A reference atlas of clinical computational capabilities.** C3Atlas aims to give clinically meaningful computations shared names, stable codes, and explicit definitions, independent of their implementations.

This repository contains a working browser prototype and the starting policy, conceptual, and architectural documents for C3Atlas. The prototype demonstrates capability discovery and links among capability definitions, source knowledge objects, and illustrative FHIR resources. Profiles, panels, graphs, and computational orders are documented proposals, not implemented application features.

## Prototype

The entire application is [`index.html`](index.html): HTML, CSS, JavaScript, SVG icons, and embedded JSON datasets. There is no build step, package installation, backend, or runtime dependency on a CDN or API.

- **Search** the 22 seed records by text or C3Atlas code; no records appear until a search is submitted.
- **Browse capabilities** through a provisional hierarchy with branch counts.
- **Visualize** every seed record in provisional clinical regions, open any capability’s record with one click.
- **Inspect a capability** through what it computes, what it needs, what it returns, its knowledge basis, and its curatorial review status.
- **Use this code** to copy or download proposed FHIR representations.

## Static API

The complete capability collection is available as [JSON over HTTP GET](https://kgrid.github.io/C3Atlas/api/capabilities.json). See the [API guide](api/README.md) for its structure and retrieval examples. The app remains self-contained and continues to read its embedded records.

After editing capability data in `index.html`, regenerate and verify the committed export:

```sh
node scripts/export-capabilities.cjs
node scripts/export-capabilities.cjs --check
```

The export script uses only Node.js built-in modules and preserves every record field and value.

## Repository documents

The [Positions folder](Positions/README.md) collects the starting policy, conceptual, and architectural positions. These guide development; they do not imply that the prototype implements the full architecture. Project rationale, strategy, numbering, and prototype validation documents remain at the repository root.

| Document | Focus |
| --- | --- |
| [VALUE.md](VALUE.md) | Value to computational agents, organizations, people, and society. |
| [STRATEGY.md](STRATEGY.md) | Development priorities, adoption incentives, and sustainability. |
| [INDEPENDENT.md](Positions/INDEPENDENT.md) | Independent use of C3Atlas content, with shared terminology stewardship and decentralized applications. |
| [API.md](Positions/API.md) | Starting position on programmatic access, static publication, and future terminology and discovery services. |
| [IDENTITY.md](Positions/IDENTITY.md) | Capability identity based on input and result semantics, independent of computational methods. |
| [INCLUSION.md](Positions/INCLUSION.md) | Inclusion criteria, capability granularity, and stages of curatorial review. |
| [NUMBERING.md](NUMBERING.md) | C3-prefixed identifiers, check digits, allocation, and initial assignments. |
| [TEMPLATES.md](Positions/TEMPLATES.md) | Basic and Refined Capability Record templates, required and optional elements, and the threshold for refinement. |
| [LABELING.md](Positions/LABELING.md) | Capability identification and labeling, independent assertions, and procurement-driven adoption. |
| [NAMESPACE.md](Positions/NAMESPACE.md) | Use of c3atlas.org to organize and make c3atlas content available on the web. |
| [PROFILE.md](Positions/PROFILE.md) | Collections describing product support, availability, requirements, and utilization. |
| [PANELS.md](Positions/PANELS.md) | Collections of capabilities whose results are needed for recurring clinical tasks. |
| [GRAPHS.md](Positions/GRAPHS.md) | Computational dependencies and potential connectivity among capabilities. |
| [ORDERS.md](Positions/ORDERS.md) | Computations about clinical phenomena and computations about computation itself. |
| [HL7FHIR.md](Positions/HL7FHIR.md) | Architectural position on using FHIR for terminology, implementations, and results. |
| [FHIR-EXAMPLES.md](FHIR-EXAMPLES.md) | Conventions and downloads implemented in the prototype. |
| [FHIR-VALIDATION.md](FHIR-VALIDATION.md) | Recorded validation results, limitations, and reproduction guidance. |

## Run

Open `index.html` in a modern browser, or serve the repository locally:

```sh
python3 -m http.server 8000
```

Visit **http://localhost:8000**. Enter a query such as `risk`, `opioid`, `diabetes`, or `HBOT`, then press **Search** or **Enter**. The app opens on Search, with no records shown before a search. **Browse** in the left navigation opens a provisional hierarchy with record counts. Select a result to inspect its inputs, output, scope, knowledge basis, source implementation, and review notes.

Search uses case-insensitive text matching across record fields; multiple search terms must all match. It is not semantic search. Clearing or editing the query hides results until the next submission.

## FHIR examples

Select **Use this code** in a record to copy or download a draft FHIR R4 capability definition. Lesion classification and medication-regimen complexity also demonstrate a Library and a synthetic inferred Observation. Packages include the proposed extension definitions and CPG inferred-information terminology. These are illustrative conventions toward a future Inference profile, not executed computations. See [FHIR examples and conventions](FHIR-EXAMPLES.md).

## Seed data and provenance

The prototype contains **22 source-derived draft records from seven public [kgrid-objects repositories](https://github.com/kgrid-objects)**, captured on December 5, 2026. Coverage includes cancer and cardiovascular risk, pharmacogenomics, medication checks, preventive screening, and diabetic-foot/HBOT capabilities.

Each record retains its source KO identifier and version, with links pinned to the repository revision inspected. Atlas names, categories, and summaries are provisional interpretations of source metadata and accompanying specifications. Missing information and source inconsistencies are recorded explicitly.

**C3Atlas codes use the `C3-10001-6` format with a numeric-body Luhn check digit.** See [the numbering specification](NUMBERING.md) for allocation, validation, and the initial assignments. Earlier `C3-DEMO-*` labels remain searchable aliases. The records have not undergone Atlas curatorial confirmation. The prototype does not execute clinical algorithms, collect patient data, or establish clinical validity, safety, or local operational availability.

## Implementation and editing

Within `index.html`:

- `<style>` defines the purple visual identity and responsive layouts.
- `<script id="atlas-data" type="application/json">` holds the record array.
- `<script id="landscape-data" type="application/json">` holds provisional clinical region assignments and short display labels, separately from capability definitions.
- `<script id="fhir-data" type="application/json">` holds the worked FHIR examples and extension definitions.
- The final script handles search, result rendering, navigation, and the keyboard-accessible detail panel.

To add a record, follow an existing entry's structure, assign a unique code according to [NUMBERING.md](NUMBERING.md), and preserve provenance. Add a provisional `browsePaths` entry keyed by the numeric body of the code. Add a clinical region assignment in `landscape-data`; records without an assignment appear under Other capabilities. Landscape counts are calculated from the dataset. Keep the capability description separate from its source implementation. Result totals, the seed-record count, and the About-page repository count are calculated from the dataset at runtime. Update the static fallback counts and snapshot date when appropriate.

Before committing, check a matching query, an empty/no-match query, record opening and closing (including Escape), and a narrow-screen layout. Keep all application assets embedded so the app remains portable. External source links require an internet connection; search and record viewing do not.

## Validation

Run the dependency-free FHIR generator consistency checks with Node.js:

```sh
node tests/fhir-examples.test.cjs
```

An optional output directory exports the generated resources for inspection or separate HL7 validation:

```sh
node tests/fhir-examples.test.cjs /tmp/c3atlas-fhir-examples
```

The tests check all 22 capability fragments, the two worked examples, package references, and separation of capability, implementation, and result identities. Update the test counts when expanding the seed dataset. These checks do not replace HL7 FHIR validation; see [FHIR-VALIDATION.md](FHIR-VALIDATION.md) for the recorded validator results and remaining warnings.

## GitHub Pages

Publish the repository's **`main` branch, root directory (`/`)** through GitHub Pages. No build workflow is required; `index.html` is the entry point. Deployment configuration is managed in the repository's Pages settings.

## Position Summary

The following statements summarize the principal policies and architectural commitments guiding C3Atlas development at the outset.

1. **Terminology primacy.** C3Atlas is a universal reference terminology of clinical computational capabilities, with responsibility for establishing and maintaining their authoritative identities and descriptions.

2. **Capability identity.** C3Atlas identifies what can be computed from what, independently of how. Meaningful semantic differences in computational inputs, computational results, or both establish distinct capability identities.

3. **Method neutrality.** Capability identity is independent of computational methods, implementations, and their relative scientific merits. Identification and labeling do not require disclosure of proprietary computational methods.

4. **Inclusion.** Capabilities must satisfy six inclusion criteria: actual computational realization, clinical relevance, knowledge basis, definitional sufficiency, significance, and distinctness. Significance derives from the potential informational value of computational results.

5. **Selective curation.** C3Atlas pursues breadth through Basic Capability Records and selective depth through Refined Capability Records. Essential input and result semantics must be established before assigning a permanent identifier.

6. **Semantic reuse.** Established biomedical terminologies and semantic relationships should be reused wherever appropriate to characterize computational inputs and results and establish commonalities among distinct capabilities.

7. **Implementation independence.** C3Atlas does not develop, maintain, distribute, or operate executable implementations of clinical computational capabilities.

8. **Computational activity neutrality.** C3Atlas does not prescribe the extent, timing, frequency, or circumstances of clinical computation. Inclusion does not constitute scientific validation, clinical endorsement, or authorization to exercise a capability.

9. **Independent utilization.** C3Atlas content should be readily obtainable, intelligible, and usable without ongoing access to C3Atlas-operated software or services. Authoritative terminology stewardship supports decentralized utilization and innovation.

10. **Programmatic accessibility.** C3Atlas provides machine-readable, versioned reference content, prioritizing static publication and developing additional distribution, terminology, and discovery services in response to demonstrated needs.

11. **Identification and labeling.** C3Atlas actively promotes standardized computational capability disclosure, particularly by cultivating purchaser demand for C3Atlas-coded capability inventories in healthcare technology RFI and RFP activities.

12. **Profiles.** C3Atlas supports independently maintained Product, Availability, Requirements, and Utilization Profiles. Capabilities supported, available, required, and actually exercised must remain distinguishable.

13. **Panels.** C3Atlas Panels identify determinate collections of computational capabilities whose results are collectively needed to accomplish actual, recurring tasks. Different established collections warrant distinct Panels, subject to inclusion criteria.

14. **Graphs.** C3Atlas enables the discovery and investigation of computational dependencies through input–result relationships without presupposing extensive connectivity or prescribing computational workflows.

15. **Orders of computation.** C3Atlas accommodates capabilities producing information about clinical phenomena and capabilities producing information about clinical computation itself, subject to the same inclusion policies.

16. **Standards alignment.** C3Atlas leverages existing interoperability standards, particularly HL7 FHIR. A direct `computational-capability` extension carrying a C3Atlas identifier is the preferred starting mechanism for associating FHIR-represented computational results with the capabilities exercised to produce them.

**C3Atlas should aspire to become indispensable as a reference terminology without becoming indispensable as an operational service provider.**

## Research Related to C3Atlas

The Research folder in this repository contains formalized Research Objects conforming to the RO-Crate specification. Each Research Object describes and provides verifiable results for a single study. 
