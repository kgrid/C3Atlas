# C3Atlas Template Viewer

Version 0.1.0 · Local review · [Specification 0.3](SPECIFICATION.md)

The viewer opens a Capability Record template, shows its information requirements, and exports a Markdown derivative. It runs in the browser. It does not edit templates, author records, or determine substantive conformance.

## Using the viewer

Open the built `template-viewer.html` in a modern browser. The hosted build offers the same file through **Download Viewer**. No installation or local server is required.

- **Open file** reads UTF-8 JSON-LD locally. **Load URL** retrieves a browser-accessible HTTP or HTTPS resource. The repository shortcut fills in the Basic template URL.
- **Supporting files** lets you supply a vocabulary and associate a local JSON-LD context with a context URL. Apply these before opening a template that references them. Embedded contexts apply directly. The viewer does not automatically fetch remote contexts.
- Expand a row for guidance, examples, semantic identifiers, and governing documents. Select a vocabulary definition to inspect it locally. **Template details** and **Group details** show metadata at their respective levels.
- **JSON-LD** displays the original source and offers copy and download. **Export Markdown** generates a human-readable derivative. **Bundled template** restores the original template and supporting files.

Local inspection and export work offline. Opening external references and retrieving URLs require connectivity. If the browser blocks a request, download the file separately and use **Open file**. A failed template load leaves the previous template available.

## Compatibility

The build reads the [Basic template](../../Templates/Basic/0.6/template.jsonld), [vocabulary](../../Vocabulary/0.6/vocabulary.jsonld), and [context](../../Contexts/0.6/context.jsonld) development drafts, each version 0.6. These artifacts are versioned independently of the viewer.

The viewer uses JSON-LD expansion and the representation conventions exemplified by those drafts. It expects one C3Atlas TemplateVersion with nested Schema.org hasPart relationships. It interprets groups, element specifications, about, exampleOfWork, isBasedOn, and C3Atlas requirement properties by expanded identifier. It preserves the supplied presentation sequence without assigning semantic order to sets. Template versions, element names, and group counts can vary.

Required and optional labels derive from the four documented cardinalities. Missing or unfamiliar cardinalities appear as undetermined. The source view preserves additional properties outside the supported model. The Markdown export covers the supported fields.

## Development and verification

From this directory with Node.js 22 and npm, run

```sh
npm ci
npm test
node tests/preview.mjs
```

The test command builds both files, checks byte equality, and runs the standalone artifact in an isolated DOM with local fixtures. The preview command serves the [viewer](http://127.0.0.1:8375/) and [browser checks](http://127.0.0.1:8375/test) on loopback. The checks exercise URL loading, then repeat local operations with network connections blocked. They compare rendering and export with the source and change the context, vocabulary, version, groups, elements, cardinalities, and documentation. Download payloads are captured in memory.

For the native offline check, save **Download Viewer** to an empty folder. Disable network access, open the saved HTML in a fresh browser profile, and supply the three artifacts from a different folder. Verify keyboard access, styling, local vocabulary definitions, copy, source download, Markdown export, and recovery from an unavailable URL. Repeat with a compatible variation.

## Distribution

`npm run build` type-checks TypeScript and bundles JavaScript, dependency licenses, [shared assets](../shared/README.md), and source artifacts into byte-identical `dist/index.html` and `dist/template-viewer.html`. The source HTML contains build placeholders. Only the built files are browser-ready. Generated files and installed dependencies are ignored by Git.

The proposed Pages destination is `/tools/template-viewer/`. Publication is a separate milestone.
