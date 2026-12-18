# C3Atlas Templates

## Purpose

C3Atlas Capability Record templates establish the information requirements for representing identified clinical computational capabilities in Capability Records.

Templates provide reusable specifications of the information found in Capability Records, supporting consistent record development, curation, representation, and independent utilization.

Templates are distinct from the Capability Records that conform to them.

## Governing Documentation

C3Atlas templates are developed and maintained in accordance with the following Starting Positions:

- [TEMPLATES.md](../Positions/TEMPLATES.md) — Capability Record template architecture, information requirements, and design principles.
- [IDENTITY.md](../Positions/IDENTITY.md) — Computational capability identity.
- [INCLUSION.md](../Positions/INCLUSION.md) — Criteria governing inclusion of computational capabilities in C3Atlas.
- [VOCABULARY.md](../Positions/VOCABULARY.md) — Vocabulary design principles and semantic reuse conventions.
- [NAMESPACE.md](../Positions/NAMESPACE.md) — Persistent semantic identifiers and namespace organization.

## Representation

The authoritative representation of C3Atlas Capability Record templates is JSON-LD.

Templates utilize the semantic definitions established in the [Vocabulary](../Vocabulary/) directory and the applicable semantic mappings maintained in the [Contexts](../Contexts/) directory.

Templates specify information requirements rather than prescribe the technical mechanisms by which conformance to those requirements is established.

Human-readable template representations and technical validation specifications may be derived from the authoritative JSON-LD templates.

## Curatorial Levels

C3Atlas establishes two Capability Record curatorial levels:

| Curatorial Level | Purpose |
|---|---|
| Basic | Establishes the minimum information requirements for Capability Records. |
| Refined | Accommodates further curatorial development of Capability Records. |

The initial template development effort focuses on the Basic Capability Record template.

Development of the Refined template will be informed by experience gained through the creation, curation, and utilization of Basic Capability Records.

## Organization and Versioning

Each C3Atlas template is maintained in a dedicated subdirectory, with successive versions maintained in version-specific subdirectories.

```text
Templates/
├── README.md
└── Basic/
    └── 0.6/
        └── template.jsonld
```

Templates and their particular versions have distinct persistent semantic identifiers established in accordance with the C3Atlas namespace architecture.

For example:

| Resource | Persistent Identifier |
|---|---|
| Basic Capability Record template | `https://c3atlas.org/template/basic` |
| Basic template Version 0.6 | `https://c3atlas.org/template/basic/0.6` |

Templates are versioned independently of the C3Atlas vocabulary, contexts, tools, and terminology releases.

## Available Templates

| Template | Version | Information Elements | Status | Authoritative Representation |
|---|---|---:|---|---|
| Basic | 0.6 | 12 | Development draft | [template.jsonld](Basic/0.6/template.jsonld) |

The Basic template Version 0.6 establishes nine required and three optional information elements.

Publication of a development draft in the C3Atlas repository does not constitute formal adoption.

## Utilization

C3Atlas templates are intended for utilization by record authors, curators, C3Atlas tools, and independent third-party applications.

The [C3Atlas Template Viewer](../Tools/template-viewer/) supports human-readable rendering, inspection, and export of C3Atlas templates.

The interpretation and utilization of C3Atlas templates must not depend upon the availability or use of C3Atlas-developed software.

Template development and supporting tool development are expected to co-evolve through practical utilization, while the authoritative information requirements remain established by C3Atlas templates and their governing documentation.
