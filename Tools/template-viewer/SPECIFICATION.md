# C3Atlas Template Viewer — Specification

**Specification Version:** 0.5

## 1. Purpose

The C3Atlas Template Viewer provides human-readable rendering, inspection, and export of C3Atlas Capability Record templates from their authoritative machine-readable representations.

The Template Viewer serves three purposes:

- **Practical utilization:** Make C3Atlas templates readily accessible and understandable to people without requiring direct examination of JSON-LD.
- **Architectural testing:** Identify ambiguities, deficiencies, and opportunities for improvement in the C3Atlas Template Information Model through practical utilization.
- **Demonstration:** Demonstrate that C3Atlas information artifacts can be utilized independently through their published representations.

The Template Viewer and the C3Atlas Template Information Model are expected to co-evolve through development and utilization experience.

## 2. Scope

The Template Viewer is a general-purpose C3Atlas template utilization application.

It must support all C3Atlas Capability Record templates conforming to the versions of the Template Information Model supported by the application.

Its implementation must not be specific to:

- The Basic Capability Record template.
- A particular template version.
- A particular curatorial level.
- A predetermined collection or number of information elements.

The introduction of new conforming templates, or new versions of existing templates, should not require corresponding software changes unless the underlying Template Information Model or representation conventions have changed.

Template editing, Capability Record authoring, and substantive conformance validation are outside the scope of the initial application.

## 3. Inputs

The Template Viewer utilizes authoritative C3Atlas information artifacts, including:

- Capability Record templates represented in JSON-LD.
- C3Atlas vocabulary definitions.
- Applicable JSON-LD contexts.
- References to governing documentation.

The application must support loading templates from both local files and accessible web URLs.

Supporting vocabulary and context information must be obtainable from published C3Atlas resources or supplied locally when needed.

The application must not depend on unpublished information concerning the semantics or structure of C3Atlas templates.

## 4. Functional Requirements

### 4.1 Template Loading

The application must:

- Load a JSON-LD template selected by the user from a local file.
- Load a JSON-LD template from a user-supplied web URL.
- Support selection of published C3Atlas templates when their locations are available.
- Identify unsuccessful loading or interpretation and communicate the problem to the user.

### 4.2 Template Interpretation

The application must interpret supplied templates using their applicable JSON-LD contexts, vocabulary references, and established representation conventions.

Template interpretation must preserve distinctions among identified entities, information elements, information requirements, and relationships to supporting documentation.

Information elements and their specifications must be discovered from the supplied template rather than from template-specific assumptions embedded in the application.

### 4.3 Template Rendering

The application must generate a human-readable representation of the supplied template.

The rendered representation must present, where supplied:

- Template name, identifier, description, and version.
- Applicable curatorial level.
- Information element names and descriptions.
- Semantic identifiers associated with information elements.
- Cardinalities and corresponding required or optional designations.
- Value requirements.
- Authoring guidance.
- Examples.
- Relationships to supporting documentation.

Information element groupings and other meaningful organizational structures established in the template must be preserved.

The application must distinguish information supplied by the authoritative template from information derived for presentation purposes.

The application must not invent missing definitions, requirements, examples, or other substantive information.

### 4.4 Semantic and Documentation Navigation

The application must provide accessible references to identified C3Atlas resources associated with the template.

Where available, these include vocabulary terms, template identities, template versions, and governing documentation.

Resolvable web references should be presented as navigable links.

An inability to retrieve a referenced resource must not prevent the presentation of otherwise available template information.

### 4.5 Source Inspection

The application must provide users with access to the underlying JSON-LD representation of the loaded template.

Users must be able to distinguish the authoritative source representation from its generated human-readable presentation.

The source representation should be available for copying or downloading without modification.

### 4.6 Markdown Export

The application must generate and export a human-readable Markdown representation of the loaded template.

The exported representation must preserve the substantive information requirements and documentation relationships established in the source template.

The exported Markdown must identify the source template and its version and indicate that it is a derivative representation.

Markdown export must not depend on a separately maintained, manually authored template specification.

## 5. Browser Application and User Interface Requirements

### 5.1 Mandatory Browser-Based Implementation

**Every implementation of this specification must result in a browser-ready web application with a human-facing user interface.**

This requirement reflects a C3Atlas-level commitment to conducting C3Atlas development, curatorial, and utilization activities through custom browser-based tools rather than command-line interfaces.

All user-facing functionality specified in this document must be accessible through the application's browser-based user interface.

Users must not be required to:

- Install application-specific software.
- Install programming language runtimes.
- Use a terminal or command-line interface.
- Execute scripts manually.
- Compile application source code.
- Configure a local software development environment.

A command-line program, software library, application programming interface, or collection of scripts alone does not constitute a conforming implementation of this specification.

Development, testing, build, and deployment processes may utilize command-line tools. Such processes must remain distinct from the utilization of the deployed application.

### 5.2 User Interface

The user interface must provide straightforward access to all required application functions, including template loading, rendered template inspection, semantic and documentation navigation, source inspection, and Markdown export.

The interface must:

- Be usable in modern web browsers.
- Clearly identify the template and version being displayed.
- Make required and optional information elements readily distinguishable.
- Present information requirements in an intelligible and organized manner.
- Provide understandable feedback concerning loading and interpretation problems.
- Support ordinary keyboard navigation and accessible interaction.

The user interface should remain focused on the substantive information contained in C3Atlas templates rather than unnecessary visual or technical complexity.

### 5.3 Common C3Atlas User Interface and User Experience Requirements

The viewer follows the [standalone application principle](../../Positions/TOOLS.md#23-standalone-application-principle). Its header offers viewer documentation and, when hosted, **Download Viewer**. Semantic and documentation references remain available as described in Section 4.4.

The Template Viewer must conform to the [C3Atlas User Interface and User Experience Specification](../UIUX.md).

The application must utilize the centrally maintained C3Atlas styling and branding resources located in [`Tools/shared/`](../shared/), including:

- `c3atlas.css` — the common C3Atlas stylesheet.
- `logo.svg` — the common C3Atlas logo.
- `favicon.svg` — the common C3Atlas browser tab icon.

The build must incorporate these resources directly from [their centrally maintained sources](../shared/README.md#single-file-builds). The application must not maintain independent copies or require runtime access to `/assets/`.

Application-specific styling may supplement these shared resources where necessary to accommodate the Template Viewer's functional requirements.

The Template Viewer must maintain a consistent C3Atlas visual identity and user experience without unnecessarily constraining its application-specific layout, information presentation, or workflows.

The common styling conventions may be examined through the [C3Atlas shared resources preview](../shared/preview.html). The preview demonstrates the shared styling implementation but does not supersede the requirements established in UIUX.md.

### 5.4 Single-file distribution and offline use

In accordance with the [Software Tools position](../../Positions/TOOLS.md), each release must provide a downloadable, self-contained `template-viewer.html`. The file must include all application JavaScript, runtime dependencies, CSS, the shared logo, and the favicon. Users must be able to open it directly in a browser without installation, companion application files, a local server, or network access.

Users must be able to supply a template, context, and vocabulary through local file controls. With compatible local artifacts, the viewer must support interpretation, inspection of requirements and locally available definitions, access to identifiers and documentation references, source copying and download, and Markdown export offline. Any bundled information artifacts must identify their sources and versions and allow substitution with compatible local artifacts.

The interface must distinguish network-dependent operations, including fetching remote templates and opening external documentation. When a remote resource is unavailable, explain the limitation, offer local file selection where applicable, and preserve the current view and available local functions.

## 6. Architectural Boundaries

### 6.1 Authority of C3Atlas Information Artifacts

The authoritative C3Atlas templates, vocabulary, contexts, and governing documentation establish the semantics and information requirements utilized by the application.

The Template Viewer must not establish independent definitions or information requirements that supersede or supplement those established by C3Atlas information artifacts.

### 6.2 Template Generality

The application may incorporate knowledge of the C3Atlas Template Information Model and its representation conventions.

It must not incorporate template-specific assumptions concerning information element names, cardinalities, permissible values, or other requirements that are established in the supplied templates.

The need for template-specific programming should prompt examination of the Template Information Model before such programming is introduced.

### 6.3 Separation of Processing and Presentation

Template interpretation and information-processing functions should be separated from user-interface and presentation functions.

This separation should facilitate testing, maintenance, and potential reuse of information-processing functions in other C3Atlas tools.

### 6.4 Independent Versioning

The Template Viewer is versioned independently of the C3Atlas vocabulary, templates, contexts, and terminology releases.

Each application release must document its compatibility with the applicable C3Atlas Template Information Model and representation conventions.

### 6.5 Implementation Environment

The preferred implementation environment is TypeScript for application development, JavaScript for browser execution, and standard HTML and CSS for user-interface presentation.

The initial implementation must be deployable as a static web application without requiring a dedicated application server, database, or user accounts.

Additional software dependencies and infrastructure should be introduced only when demonstrated requirements warrant them.

The general C3Atlas tooling principles established in [Tools/README.md](../README.md) apply.

## 7. Verification and Acceptance Criteria

The initial implementation must be tested using the C3Atlas Basic Capability Record template Version 0.6 and its associated vocabulary and context.

Additional test artifacts should exercise variations in template versions, information elements, cardinalities, organizational structures, and supporting documentation relationships.

The initial implementation is acceptable when the following criteria are satisfied:

| ID | Acceptance Criterion |
|---|---|
| AC-01 | The application is available as a browser-ready web application with a functional user interface. |
| AC-02 | All specified user-facing functionality is accessible without command-line interaction or local software installation. |
| AC-03 | A user can load a conforming template from a local file and an accessible web URL. |
| AC-04 | All twelve information elements in the Basic Version 0.6 template are rendered accurately and completely. |
| AC-05 | The nine required and three optional information elements are correctly distinguished. |
| AC-06 | Information requirements, authoring guidance, examples, and documentation relationships are presented faithfully where supplied. |
| AC-07 | The application provides access to the underlying JSON-LD source. |
| AC-08 | The application generates and exports a faithful Markdown representation of the loaded template. |
| AC-09 | Compatible templates with differing information elements and version identifiers can be rendered without template-specific software modification. |
| AC-10 | Changes to information element requirements in a compatible test template are reflected in its rendered representation without software modification. |
| AC-11 | Loading and interpretation problems are communicated intelligibly without inventing missing information. |
| AC-12 | The application does not depend on unpublished C3Atlas information or independently maintained template definitions. |
| AC-13 | The application can be deployed through the existing C3Atlas GitHub Pages environment. |
| AC-14 | The application conforms to the common C3Atlas User Interface and User Experience Specification and utilizes the shared C3Atlas styling and branding resources. |
| AC-15 | The hosted viewer and its download control use the same committed `template-viewer.html`. A fresh local build matches the published file byte for byte. |
| AC-16 | The downloaded file opens directly in an otherwise empty directory with networking disabled and no cached site resources. The shared styling, logo, favicon, and controls work without external requests. |
| AC-17 | In that offline session, a user can select local template, context, and vocabulary files, inspect the rendered template and local definitions, copy and download the unchanged source, and export faithful Markdown. |
| AC-18 | An unavailable remote template or documentation resource leaves the current template and local functions usable. The viewer explains network requirements and offers applicable local alternatives. |

Repeat the offline test with a compatible variation supplied from a separate directory to verify that the viewer uses the selected artifacts. Compare the downloaded source byte for byte with the input and verify the rendered and exported requirements against the selected version.

Testing must include direct comparison of rendered and exported representations with their authoritative source templates.

Verification must also include browser-based examination of the application's visual identity, interaction conventions, accessibility, and utilization of the shared C3Atlas resources.

Successful rendering does not establish that a template is substantively correct or that it represents approved C3Atlas information requirements.

## 8. Deployment

The Template Viewer is maintained within the existing C3Atlas repository.

| Attribute | Value |
|---|---|
| Application name | C3Atlas Template Viewer |
| Technical name | `template-viewer` |
| Source repository | https://github.com/kgrid/C3Atlas |
| Repository location | `Tools/template-viewer/` |
| Public application and download URL | https://c3atlas.org/Tools/template-viewer/template-viewer.html |
| Shared resource source location | `Tools/shared/` |

Build `template-viewer.html` locally from `template-viewer.template.html`, the application sources, shared resources, and versioned information artifacts. Verify reproducibility and run the tests before committing the completed HTML file alongside its sources. Keep intermediate outputs and installed dependencies out of Git.

GitHub Pages serves the file directly from `main`. The **Download Viewer** control saves that same file. Reserve `index.html` for the root prototype. Publication must preserve the existing website, API, and other published resources.
