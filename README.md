# C3Atlas

**A searchable reference atlas of clinical computational capabilities.** This prototype demonstrates how a capability can be described independently of its implementation, then linked to the knowledge objects and sources that support its definition.

The entire application is [`index.html`](index.html): HTML, CSS, JavaScript, SVG icons, and an embedded JSON dataset. There is no build step, package installation, backend, or runtime dependency on a CDN or API.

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
- `<script id="fhir-data" type="application/json">` holds the worked FHIR examples and extension definitions.
- The final script handles search, result rendering, navigation, and the keyboard-accessible detail panel.

To add a record, follow an existing entry's structure, assign a unique code according to [NUMBERING.md](NUMBERING.md), and preserve provenance. Add a provisional `browsePaths` entry keyed by the numeric body of the code. Keep the capability description separate from its source implementation. Result totals, the seed-record count, and the About-page repository count are calculated from the dataset at runtime. Update the static fallback counts and snapshot date when appropriate.

Before committing, check a matching query, an empty/no-match query, record opening and closing (including Escape), and a narrow-screen layout. Keep all application assets embedded so the app remains portable. External source links require an internet connection; search and record viewing do not.

## GitHub Pages

Publish the repository's **`main` branch, root directory (`/`)** through GitHub Pages. No build workflow is required; `index.html` is the entry point. Deployment configuration is managed in the repository's Pages settings.
