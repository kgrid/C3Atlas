# C3Atlas static API

Retrieve the complete prototype capability collection with a standard HTTP GET:

**https://kgrid.github.io/C3Atlas/api/capabilities.json**

This read-only endpoint is a static JSON file served by GitHub Pages. No authentication, server, database, or API runtime is required. There are no query parameters, pagination, or write operations; clients retrieve the collection and filter it locally.

## JSON structure

The response is a JSON array of capability records, currently **22**. It preserves the record order and every field and value from the `atlas-data` block in `index.html`, including nested data, Unicode text, empty values, and source identifiers. Nothing is renamed, summarized, or inferred.

| Fields | Content |
| --- | --- |
| `id`, `aliases` | C3Atlas identifier and earlier prototype identifiers. |
| `title`, `description` | Capability name and description of what it computes. |
| `category`, `operation`, `output`, `scope` | Classification, operation, result description, and applicability. |
| `inputs` | Input objects, preserving `name`, `type`, `required`, `children`, and any other source fields. |
| `inputNote` | Additional input explanation, where present. |
| `sourceTitle`, `koId`, `version`, `repository` | Source knowledge-object identity, version, and repository. `version` is the source version, not an API version. |
| `metadataUrl`, `specUrl`, `specLabel`, `commit` | Source links, optional specification label, and inspected source revision. |
| `keywords`, `citations`, `notes` | Search terms, source references, and review notes. |

Optional fields remain absent where absent in the prototype. Consumers should tolerate additional fields as records evolve. The file contains capability records; UI presentation settings and the separately embedded worked FHIR examples are not part of these records. See [FHIR-EXAMPLES.md](../FHIR-EXAMPLES.md) for those examples.

The records are source-derived drafts, not curator-confirmed capabilities or evidence of local deployment, clinical effectiveness, or safety. Exporting them does not change their review status. No clinical computation is executed by this endpoint.

## Retrieve programmatically

JavaScript using the standard Fetch API:

```js
const response = await fetch('https://kgrid.github.io/C3Atlas/api/capabilities.json');
if (!response.ok) throw new Error(`C3Atlas request failed: ${response.status}`);
const capabilities = await response.json();
const capability = capabilities.find(record => record.id === 'C3-10005-7');
console.log(capability);
```

Or download the collection:

```sh
curl --fail https://kgrid.github.io/C3Atlas/api/capabilities.json -o capabilities.json
```

## Regenerate and verify

`index.html` remains the source of truth. After changing its capability records, run:

```sh
node scripts/export-capabilities.cjs
node scripts/export-capabilities.cjs --check
```

The script uses only Node.js built-in modules, runs from any working directory, and never modifies `index.html`. Output is deterministic: no generated timestamp or reordered records. Check mode fails if the export is missing or differs from the source, including any nested field. It also checks JSON validity, a nonempty collection, and unique identifiers.

Commit the regenerated `api/capabilities.json` alongside changes to the embedded records. Publishing the repository root through GitHub Pages publishes the endpoint at the URL above; deployment and cache propagation may take time. The prototype continues to use its embedded data and does not depend on this endpoint.

The URL serves the current collection, not a version-pinned API release. Git history preserves earlier exports. Any future incompatible API structure should receive an explicit versioned endpoint.
