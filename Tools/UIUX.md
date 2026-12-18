# C3Atlas User Interface and User Experience Specification

**Specification Version:** 0.1

## 1. Purpose and Scope

This specification establishes common user interface and user experience requirements for C3Atlas browser-based tools.

Its purpose is to ensure that users experience C3Atlas as a coherent environment, with a recognizable visual identity, consistent presentation conventions, and familiar interaction mechanisms across its tools.

The existing C3Atlas prototype provides the initial foundation for the visual identity and styling conventions established in this specification.

All C3Atlas tool-specific specifications must reference this specification. Individual tools may establish additional user interface and user experience requirements appropriate to their purposes.

## 2. Consistency and Functional Appropriateness Principle

**The common specification establishes a consistent C3Atlas experience without prescribing identical application workflows or layouts.**

C3Atlas tools share a common visual identity, styling conventions, and general user interaction conventions. Individual tools retain flexibility in their interface organization, information presentation, and workflows to accommodate their distinct purposes and functional requirements.

Visual consistency must not come at the expense of functional appropriateness or ease of use.

## 3. Browser-Based Utilization

C3Atlas is committed to conducting development, curatorial, and utilization activities through custom browser-based tools rather than command-line interfaces.

Every user-facing C3Atlas tool must provide a browser-ready application with a human-facing user interface.

All functionality intended for users must be accessible through that interface without requiring software installation, manual script execution, or configuration of a local development environment.

Technical implementation details should not unnecessarily intrude upon the user experience.

## 4. Visual Identity

### 4.1 Logo and Wordmark

All C3Atlas tools must display the established C3Atlas logo and wordmark as noninteractive branding. Neither should be a link, a control, or a keyboard focus target.

The logo, including its layered atlas imagery, must be maintained as a shared graphical asset. Individual tools must not independently recreate, recolor, or redesign it.

The capitalization and presentation of the name **C3Atlas** must be consistent across applications.

Each tool must use the common C3Atlas favicon.

### 4.2 Color Palette

The common C3Atlas color palette is derived from the existing prototype. Its principal colors are:

| Color | Hexadecimal Value | Intended Use |
|---|---|---|
| Primary aubergine | `#352041` | Brand identity and application headers |
| Dark aubergine | `#2C1939` | Navigation and structural elements |
| Primary violet | `#7040AA` | Interactive elements, links, and primary actions |
| Accent violet | `#A67BCE` | Visual accents and secondary emphasis |
| Primary text | `#2D2438` | Main informational content |
| Muted text | `#6E637A` | Secondary information |
| Border | `#E7E0ED` | Dividers and information boundaries |
| Pale violet | `#F6F3FA` | Secondary surfaces and backgrounds |
| White | `#FFFFFF` | Primary content and workspace backgrounds |
| Charcoal | `#242424` | Institutional footer |

Additional colors may be used when necessary to communicate meaningful distinctions, including errors, warnings, success, and information visualizations.

Color must not be the sole means of communicating substantive information or application state.

The palette must be maintained centrally through the shared C3Atlas stylesheet. Adjustments may be made to address accessibility, contrast, and demonstrated presentation needs.

### 4.3 Typography

C3Atlas tools must share common typography conventions derived from the existing prototype.

These conventions include:

- System-based sans-serif font families for general textual content.
- Monospaced font families for identifiers, source code, and machine-readable representations where appropriate.
- Consistent heading hierarchies, font weights, and text sizing.
- Clear visual distinctions between primary and secondary information.
- Legible presentation of technical and clinical information.

Typography should support sustained examination of information-rich content without unnecessary visual complexity.

Font families, standard text sizes, weights, and line spacing must be maintained through the shared stylesheet.

## 5. Common Application Elements

### 5.1 Application Header

Each C3Atlas tool must provide a recognizable C3Atlas application header containing:

- The common C3Atlas logo and wordmark.
- The name of the individual tool.

Application headers should share common styling and branding while accommodating tool-specific navigation and controls.

### 5.2 Navigation

C3Atlas tools must provide clear and predictable navigation.

Under the [standalone application principle](../Positions/TOOLS.md#23-standalone-application-principle), navigation initially stays within the current tool. Omit application navigation links to the prototype, the tools directory, and other tools. Users may follow optional references to documentation, source code, and supporting information.

Navigation should make the user's current application and location apparent.

### 5.3 Controls

Common interactive controls must share consistent visual and behavioral conventions, including:

- Buttons and links.
- Text inputs and selection controls.
- File loading controls.
- Expandable information sections.
- Dialogs and confirmation mechanisms.

Primary actions should be readily distinguishable from secondary actions.

Control labels should communicate their intended functions directly and intelligibly.

### 5.4 Information Presentation

Common presentation conventions should be established for tables, information panels, headings, identifiers, labels, lists, dividers, and supporting documentation references.

Consistent spacing and visual hierarchy should help users distinguish substantive information from administrative metadata and supporting information.

Individual tools may employ different information presentation structures appropriate to their functional requirements.

### 5.5 Application Footer

C3Atlas tools should maintain consistent institutional attribution and footer styling.

Where appropriate, the footer should identify the software version and provide access to the source repository, tool documentation, and applicable third-party notices.

Institutional identity and attribution must remain consistent with the main C3Atlas website.

## 6. User Experience Requirements

### 6.1 Clarity and Discoverability

The purpose of each tool and its principal functions must be readily apparent.

Users should be able to discover and utilize essential functionality without extensive instruction or prior familiarity with the technical implementation.

Commonly used functions should not be unnecessarily concealed within menus or complicated interaction sequences.

### 6.2 Interaction Consistency

Comparable actions should have comparable names, visual treatments, and interaction behaviors across C3Atlas tools.

These include loading information artifacts, inspecting source representations, downloading files, and following documentation references.

Consistency does not require identical implementations of functionally different interactions.

### 6.3 Information Transparency

C3Atlas tools must clearly distinguish authoritative information artifacts from generated, derivative, or user-modified representations.

Where applicable, tools must make the identities and versions of the information artifacts being utilized readily apparent.

Presentation conventions must not obscure or alter the substantive meaning of authoritative C3Atlas information.

### 6.4 Feedback and Error Handling

Tools must provide intelligible feedback concerning application activities and their outcomes.

Users should receive appropriate indications of:

- Loading and processing activities.
- Successful completion of requested actions.
- Unavailable resources.
- Information interpretation problems.
- Errors requiring user attention.

Error messages should communicate the nature of the problem and, where possible, provide guidance for its resolution.

Technical diagnostic information may be made available without unnecessarily complicating the primary user experience.

### 6.5 User Control

Users must retain appropriate control over their interactions with C3Atlas tools.

Tools should avoid unexpected changes to user-supplied information, unintended loss of work, and actions whose consequences are not apparent.

Where applicable, potentially destructive or irreversible actions must require appropriate confirmation.

## 7. Accessibility and Responsiveness

C3Atlas tools must be designed for accessible utilization through ordinary web browsers.

Common requirements include:

- Legible text and sufficient color contrast.
- Keyboard-accessible navigation and controls.
- Visible keyboard focus indicators.
- Meaningful labels for interactive elements.
- Appropriate semantic HTML structure.
- Accessible descriptions of meaningful graphical content.
- Information presentation that does not depend solely on color.

Applications should accommodate different browser window sizes and display environments.

Responsive presentation should preserve access to essential information and functionality without unnecessarily compromising the usability of information-rich desktop interfaces.

Accessibility considerations must be addressed through both the shared styling resources and individual application implementations.

## 8. Shared Styling and Branding Resources

Common C3Atlas styling and branding must be implemented through centrally maintained, reusable resources.

The initial shared resources are:

| Resource | Purpose |
|---|---|
| `c3atlas.css` | Common colors, typography, spacing, branding, and interface styling. |
| `logo.svg` | Authoritative C3Atlas logo and branding asset. |
| `favicon.svg` | Common C3Atlas browser tab icon. |

These resources are maintained in:

`Tools/shared/`

The common stylesheet should use standard CSS mechanisms, including CSS custom properties where appropriate, to establish reusable styling conventions.

Individual tools must use the centrally maintained resources in `Tools/shared/`. They may reference these files directly or incorporate them at build time. A single-file build must embed the common stylesheet, logo, and favicon from these sources so the visual identity works offline. Tool projects must not maintain separate copies of these assets by hand.

Tool-specific stylesheets may supplement common styling to address application-specific requirements. They must not unnecessarily override established C3Atlas visual identity or common interaction conventions.

The shared resources should be derived initially from the effective styling of the existing C3Atlas prototype.

The main C3Atlas website and its tools should progressively converge upon these common resources.

## 9. Repository Organization and Deployment

The common user interface and user experience specification and its supporting resources are maintained within the existing C3Atlas repository.

```text
Tools/
├── README.md
├── UIUX.md
├── shared/
│   ├── c3atlas.css
│   ├── logo.svg
│   └── favicon.svg
└── template-viewer/
    ├── SPECIFICATION.md
    ├── template-viewer.template.html
    ├── template-viewer.html
    ├── src/
    └── styles/
```

Shared styling and branding resources may be published through the common public access path:

`https://c3atlas.org/assets/`

The deployment process must make the applicable shared resources available to each application. Embedding them at build time satisfies this requirement without runtime requests to `/assets/`.

Public asset access paths are deployment locations and do not constitute additional categories of persistent C3Atlas semantic identifiers.

The general tooling and deployment arrangements established in [Tools/README.md](README.md) apply.

## 10. Conformance and Maintenance

Every C3Atlas tool-specific specification must establish conformance to this common specification as an implementation requirement.

Tool-specific specifications should not duplicate requirements already established here.

Verification of a C3Atlas tool must include examination of its conformance to the common visual identity, styling conventions, browser-based utilization requirements, accessibility requirements, and general interaction conventions.

This specification and the shared styling and branding resources are maintained centrally and evolve through practical experience with C3Atlas tools.

Changes should be evaluated for their effects on existing applications and the coherence of the overall C3Atlas user experience.

The introduction of additional common interface conventions should be justified by demonstrated needs across C3Atlas applications.

C3Atlas should maintain a lightweight, coherent design system without introducing unnecessary dependencies on application frameworks, component libraries, or specialized user interface technologies.
