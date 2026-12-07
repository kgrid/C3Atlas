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
| [LABELING.md](Positions/LABELING.md) | Capability identification and labeling, independent assertions, and procurement-driven adoption. |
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
