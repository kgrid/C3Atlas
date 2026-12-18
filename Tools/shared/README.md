# C3Atlas shared UI resources — 0.1

Governing specification: [UIUX.md](../UIUX.md). This directory is the maintained source for the common stylesheet, logo, and favicon. Builds may embed them directly or publish them under `/assets/`.

- `c3atlas.css`: common palette, typography, chrome, opt-in controls and presentation conventions.
- `logo.svg`: original layered mark extracted from the prototype header, with standalone SVG attributes and a title. Intended for the aubergine header. The wordmark remains live text styled centrally in CSS, as in the prototype.
- `favicon.svg`: decoded original prototype favicon.
- `preview.html`: browser-ready demonstration and manual inspection fixture. No build, server, dependencies or command line required. Open locally after extracting the package. Not a production tool or a required public route.

## Provenance and design decisions

Source: https://raw.githubusercontent.com/kgrid/C3Atlas/main/index.html (inspected December 17, 2026), particularly the effective identity overrides, typography, footer and inline SVG. Specification: https://github.com/kgrid/C3Atlas/blob/main/Tools/UIUX.md. The stylesheet is a selective consolidation and adaptation, not a verbatim copy of the prototype. Prototype search, browse, record details, navigation rail and visualization layouts are deliberately excluded. Shared component selectors use `c3-` names; tools own their layouts. Control borders and focus styles are strengthened for visibility; status colors and common form/dialog conventions are initial additions. No external fonts or libraries are used. Status semantics, labels, keyboard handling and live announcements remain application responsibilities.

## Single-file builds

Under the [single-file distribution convention](../README.md#single-file-distribution), read the three production assets directly from this directory at build time. Embed `c3atlas.css` in a style element and encode `logo.svg` and `favicon.svg` as self-contained image data URLs for the brand image and browser icon. Keep the wordmark as styled text. Apply tool-specific styles after the shared CSS.

Do not maintain copies in individual tool source directories. Verify the generated file offline, including the header, logo, favicon, controls, and focus indicators. The preview is a development aid and is excluded from the build.

## Direct references

Use the shared stylesheet and favicon in the document head; use the logo in a linked brand header. Production paths are proposed deployment paths, not currently verified deployed resources:

```html
<link rel="stylesheet" href="/assets/c3atlas.css">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<header class="c3-header">
  <a class="c3-brand" href="/" aria-label="C3Atlas home">
    <img class="c3-brand-mark" src="/assets/logo.svg" alt="">
    <span class="c3-brand-c3">C3</span><span class="c3-brand-atlas">Atlas</span>
  </a>
  <span class="c3-tool-name">Tool name</span>
  <nav class="c3-header-nav" aria-label="C3Atlas"><a href="/tools/">Tools</a></nav>
</header>
```

Use `c3-button` with `c3-button--primary` for primary actions, `c3-field` and `c3-input` for labeled controls, `c3-panel`, `c3-surface`, `c3-table-scroll`, `c3-table`, `c3-details`, `c3-dialog`, `c3-status` and its error/warning/success modifiers as needed. See the preview for examples. Load tool-specific styles after shared CSS. For direct references, publish the three production assets unchanged.
