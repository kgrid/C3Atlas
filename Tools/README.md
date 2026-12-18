# C3Atlas Tools

## Purpose

C3Atlas tools facilitate the development, maintenance, and independent utilization of C3Atlas information artifacts.

These tools consume authoritative C3Atlas vocabulary, contexts, templates, Capability Records, and other information artifacts. They are distinct from those artifacts and do not establish or alter their semantics or information requirements.

Tool development co-evolves with the C3Atlas information architecture. Practical utilization of C3Atlas information artifacts helps identify deficiencies, ambiguities, and opportunities for improvement in that architecture.

The [Software Tools position](../Positions/TOOLS.md) establishes the principles for developing, distributing, and independently using C3Atlas tools.

## Tool Development Principles

### Browser First

User-facing C3Atlas tools should run in ordinary web browsers wherever practicable, without requiring users to install software, configure local development environments, or use command-line interfaces.

### Standalone applications

Each tool provides its own navigation and can be used independently. The [standalone application principle](../Positions/TOOLS.md#23-standalone-application-principle) guides initial tool design. This directory lists available tools for discovery outside the applications.

### Independent Utilization

C3Atlas tools utilize the same authoritative, independently accessible information artifacts available to other parties.

The utilization of C3Atlas information artifacts must not depend upon the availability or use of C3Atlas-developed tools.

### Source and distribution artifacts

C3Atlas maintains tool source, build instructions, and completed single-file applications together. Build and verify the distributable HTML locally before committing it with its sources. Exclude installed dependencies, intermediate files, and temporary build directories.

### Single-file distribution

Wherever practicable, the build produces one self-contained HTML file named `{tool-name}.html`. It incorporates browser-ready JavaScript, runtime dependencies, styles, and graphical resources directly from their maintained sources, including the [shared UI resources](shared/README.md). Users can download the file and open it directly without installation, a companion directory, or a local server.

With applicable information artifacts supplied locally, users should be able to complete local tasks offline. Tools must identify any functions requiring network access. Information artifacts retain their own versions and identities. If bundled, their sources and versions must be identified and users must be able to supply compatible alternatives.

Each tool specification should define its distribution format and offline tests. If single-file distribution is impracticable, document the constraint and the additional resources needed.

### Template Generality

Tools that utilize Capability Record templates should support all compatible C3Atlas templates and template versions without unnecessary template-specific programming.

Changes to the underlying Template Information Model may warrant corresponding changes to the tools.

### Independent Versioning

C3Atlas tools are versioned independently of the vocabulary, templates, Capability Records, and terminology releases.

A tool may support multiple versions of the information artifacts it utilizes.

### Implementation Independence

The C3Atlas information architecture drives tool development rather than tool development driving the information architecture.

Technical requirements arising from tool development do not, by themselves, justify changes to the C3Atlas vocabulary, information models, or templates.

## Development Environment

The preferred development environment for user-facing C3Atlas tools is:

| Component | Preferred Technology |
|---|---|
| Development language | TypeScript |
| Runtime language | JavaScript |
| User interface | HTML and CSS |
| Information representation | JSON-LD |
| Processing environment | Web browser |
| Build and verification | Local scripts and tests |
| Hosting | GitHub Pages |

Tools should initially rely on standard browser technologies and minimize external software dependencies.

Application frameworks, backend services, databases, and other infrastructure should be introduced only when demonstrated requirements warrant them.

Other programming languages, including Python, may be used for research, batch processing, analysis, and internal automation where appropriate.

## Repository Organization

Each user-facing tool is maintained in a dedicated subdirectory of the `Tools/` directory.

Tool directories use lowercase, hyphen-separated names.

A typical tool project may be organized as follows:

```text
Tools/
├── README.md
└── template-viewer/
    ├── README.md
    ├── template-viewer.template.html
    ├── template-viewer.html
    ├── src/
    ├── styles/
    ├── tests/
    ├── package.json
    ├── package-lock.json
    └── tsconfig.json
```

Individual tool directories should contain their source code, documentation, configuration, and tests.

Each tool's README should describe its purpose, scope, supported information artifacts, usage, development requirements, and deployment arrangements.

Reusable information-processing functions should be separated from user-interface code wherever practicable.

Internal development, maintenance, and deployment scripts that are not intended as user-facing applications may be maintained separately in the repository's `scripts/` directory.

## Deployment and Public Access

C3Atlas browser-based tools are deployed through the existing C3Atlas GitHub Pages site at [https://c3atlas.org/](https://c3atlas.org/).

GitHub Pages serves the root of `main`. Each tool uses the same case-sensitive path in the repository and on the website. The root C3Atlas prototype is the repository’s only `index.html`.

| Resource | Location |
|---|---|
| Tool sources | `Tools/{tool-name}/` |
| Source HTML template | `{tool-name}.template.html` |
| Browser application and download | `https://c3atlas.org/Tools/{tool-name}/{tool-name}.html` |

Build locally and check that the named HTML file matches a fresh build before pushing to `main`. Verify the published file against the local output and test the download offline. Preserve the existing prototype, API, and other published resources.

## Relationship to the C3Atlas Namespace

Public tool access URLs are distinct from the persistent semantic identifiers established for C3Atlas entities and information artifacts.

The organization of tool source code within the repository does not determine the C3Atlas semantic namespace.

Tools should utilize persistent C3Atlas identifiers when referencing vocabulary terms, templates, Capability Records, computational capabilities, and other identified resources.

Tool access URLs identify locations through which applications can be utilized. They do not require the establishment of additional C3Atlas vocabulary classes or properties.

The C3Atlas namespace architecture is described in [NAMESPACE.md](../Positions/NAMESPACE.md).

## Tools

| Tool | Purpose | Development Status |
|---|---|---|
| [C3Atlas Template Viewer](template-viewer/README.md) | Browser-based rendering, inspection, and export of C3Atlas Capability Record templates. | [Open version 0.1.0](https://c3atlas.org/Tools/template-viewer/template-viewer.html) |

The collection of C3Atlas tools will expand incrementally in response to demonstrated development, curatorial, and utilization needs.
