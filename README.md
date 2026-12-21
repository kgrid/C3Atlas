# C3Atlas

**A reference atlas of clinical computational capabilities.** C3Atlas aims to give clinically meaningful computations shared names, stable codes, and explicit definitions, independent of their implementations.

This repository brings together the browser prototype, the Starting Positions, versioned JSON-LD drafts, software tool specifications, and research outputs. The prototype demonstrates capability discovery and links among capability definitions, source knowledge objects, and illustrative FHIR resources.

## Repository guide

- **Project direction.** Start with the [purpose](PURPOSE.md), [value proposition](VALUE.md), and [adoption strategy](STRATEGY.md). The [Starting Positions](Positions/README.md) explain the policies and architecture summarized below.
- **Prototype and data.** Explore the [browser application](index.html), consult the [numbering scheme](NUMBERING.md), or retrieve the [seed records](api/capabilities.json) through the [static API](api/README.md).
- **[Typology](Typology/README.md)** explores how to classify capabilities by the kinds of results they produce. See the current [report 0.4](Typology/0.4/README.md) ([PDF](Typology/0.4/C3Atlas-Typology-Consolidation-v0.4.pdf) · [sources](Typology/0.4/sources/README.md)), [previous report 0.3](Typology/0.3/README.md), and [proposed checks against computer science resources](Typology/CHECKING.md).
- **Research.** The [Research Object series](Research/README.md) collects studies and their supporting materials.

### Machine-readable definitions

Three related version 0.6 development drafts describe how to represent C3Atlas content. The prototype and its static export still use the embedded seed record format.

- [Vocabulary](Vocabulary/README.md) defines the terms used to describe C3Atlas entities and information artifacts. See [vocabulary.jsonld](Vocabulary/0.6/vocabulary.jsonld).
- The [JSON-LD context](Contexts/README.md) maps compact JSON-LD names to persistent identifiers and specifies how to interpret values and references. See [context.jsonld](Contexts/0.6/context.jsonld).
- [Capability Record templates](Templates/README.md) specify the information a Capability Record should contain. The [Basic template](Templates/Basic/0.6/template.jsonld) defines nine required and three optional elements.

### Software tools

The [Tools guide](Tools/README.md) covers software for working with C3Atlas artifacts. Open the [Template Viewer](https://c3atlas.org/Tools/template-viewer/template-viewer.html) to inspect templates and export Markdown. The [viewer guide](Tools/template-viewer/README.md) explains local use and verification. The [interface guidelines](Tools/UIUX.md) and [shared resources](Tools/shared/README.md) include a [browser preview](Tools/shared/preview.html), [stylesheet](Tools/shared/c3atlas.css), [logo](Tools/shared/logo.svg), and [favicon](Tools/shared/favicon.svg).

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

The [export script](scripts/export-capabilities.cjs) uses only Node.js built-in modules and preserves every record field and value.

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

Run the dependency-free [FHIR generator consistency checks](tests/fhir-examples.test.cjs) with Node.js:

```sh
node tests/fhir-examples.test.cjs
```

An optional output directory exports the generated resources for inspection or separate HL7 validation:

```sh
node tests/fhir-examples.test.cjs /tmp/c3atlas-fhir-examples
```

The tests check all 22 capability fragments, the two worked examples, package references, and separation of capability, implementation, and result identities. Update the test counts when expanding the seed dataset. These checks do not replace HL7 FHIR validation; see [FHIR-VALIDATION.md](FHIR-VALIDATION.md) for the recorded validator results and remaining warnings.

## GitHub Pages

Publish the repository's **`main` branch, root directory (`/`)** through GitHub Pages. No build workflow is required; `index.html` is the entry point. The [CNAME file](CNAME) specifies the custom domain `c3atlas.org`.

## Position Summary

These [Starting Positions](Positions/README.md) guide development. Profiles, panels, graphs, and computational orders remain proposals for future work.

1. **Terminology primacy.** C3Atlas is a universal reference terminology of clinical computational capabilities, with responsibility for establishing and maintaining their authoritative identities and descriptions.

2. **[Capability identity](Positions/IDENTITY.md).** C3Atlas identifies what can be computed from what, independently of how. Meaningful semantic differences in computational inputs, computational results, or both establish distinct capability identities.

3. **Method neutrality.** Capability identity is independent of computational methods, implementations, and their relative scientific merits. Identification and labeling do not require disclosure of proprietary computational methods.

4. **[Inclusion](Positions/INCLUSION.md).** Inclusion requires realization, clinical relevance, definitional sufficiency, and distinctness. Clinical relevance defines scope. Under the evaluative neutrality principle, C3Atlas identifies and documents realized clinical computational capabilities without assessing their quality, clinical utility, or value.

5. **Selective curation.** C3Atlas pursues breadth through Basic Capability Records and selective depth through Refined Capability Records. Essential input and result semantics must be established before assigning a permanent identifier.

6. **Semantic reuse.** Established biomedical terminologies and semantic relationships should be reused wherever appropriate to characterize computational inputs and results and establish commonalities among distinct capabilities.

7. **[Scope of undertaking](Positions/SCOPE.md).** C3Atlas identifies and characterizes realized clinical computational capabilities independently of their implementations. It assumes no general responsibility for developing capabilities or operating clinical computational services. It may develop capabilities that make substantive use of C3Atlas content as a computational resource. Citing a C3Atlas identifier alone does not qualify.

8. **Computational activity neutrality.** C3Atlas does not prescribe the extent, timing, frequency, or circumstances of clinical computation. Inclusion does not constitute scientific validation, clinical endorsement, or authorization to exercise a capability.

9. **[Independent utilization](Positions/INDEPENDENT.md).** C3Atlas content should be readily obtainable, intelligible, and usable without ongoing access to C3Atlas-operated software or services. Authoritative terminology stewardship supports decentralized utilization and innovation.

10. **[Programmatic accessibility](Positions/API.md).** C3Atlas provides machine-readable, versioned reference content, prioritizing static publication and developing additional distribution, terminology, and discovery services in response to demonstrated needs.

11. **[Identification and labeling](Positions/LABELING.md).** C3Atlas actively promotes standardized computational capability disclosure, particularly by cultivating purchaser demand for C3Atlas-coded capability inventories in healthcare technology RFI and RFP activities.

12. **[Profiles](Positions/PROFILE.md).** C3Atlas supports independently maintained Product, Availability, Requirements, and Utilization Profiles. Capabilities supported, available, required, and actually exercised must remain distinguishable.

13. **[Panels](Positions/PANELS.md).** C3Atlas Panels identify determinate collections of computational capabilities whose results are collectively needed to accomplish actual, recurring tasks. Different established collections warrant distinct Panels, subject to inclusion criteria.

14. **[Graphs](Positions/GRAPHS.md).** C3Atlas enables the discovery and investigation of computational dependencies through input–result relationships without presupposing extensive connectivity or prescribing computational workflows.

15. **[Orders of computation](Positions/ORDERS.md).** C3Atlas accommodates capabilities producing information about clinical phenomena and capabilities producing information about clinical computation itself, subject to the same inclusion policies.

16. **[Standards alignment](Positions/HL7FHIR.md).** C3Atlas leverages existing interoperability standards, particularly HL7 FHIR. A direct `computational-capability` extension carrying a C3Atlas identifier is the preferred starting mechanism for associating FHIR-represented computational results with the capabilities exercised to produce them.

17. **[Record templates](Positions/TEMPLATES.md).** Templates distinguish required and optional information so curators can create Basic Capability Records and refine selected records over time.

18. **[Namespace](Positions/NAMESPACE.md).** Persistent URIs under `https://c3atlas.org/` identify entities and artifacts independently of where their files are hosted.

19. **[Vocabulary](Positions/VOCABULARY.md).** A shared vocabulary defines the terms used to describe and relate C3Atlas entities. Capability codes identify the individual clinical computations.

20. **[Learning Health Systems](Positions/LHS.md).** Identifying the capabilities that produced clinical information helps people trace its origins and study how computation contributes to learning and care.

21. **[Software tools](Positions/TOOLS.md).** Tools help people create, curate, inspect, and independently use C3Atlas artifacts. The underlying artifacts define their meaning and information requirements.

**C3Atlas should aspire to become indispensable as a reference terminology without becoming indispensable as an operational service provider.**

## Research Related to C3Atlas

The [Research collection](Research/README.md) preserves each study and its supporting materials as an RO-Crate. The first Research Object, **C3Atlas-RO-0001**, is [An Initial Analysis of Computation-related Records in LOINC](Research/RO-0001-LOINC-Computational-Content/README.md). It examines LOINC 2.83 and is a working review copy pending publication review.
