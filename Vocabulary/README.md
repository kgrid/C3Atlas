# C3Atlas Vocabulary

## Purpose

The C3Atlas vocabulary establishes the semantic identifiers and definitions necessary to identify, represent, relate, and administer C3Atlas entities and information artifacts.

It is an infrastructural vocabulary, distinct from the terminology of identified clinical computational capabilities maintained by C3Atlas.

The vocabulary supports machine-readable representation and independent utilization of C3Atlas information artifacts.

## Governing Documentation

Vocabulary development and maintenance are governed by the following C3Atlas Starting Positions:

- [VOCABULARY.md](../Positions/VOCABULARY.md) — Vocabulary scope, design principles, semantic reuse, maintenance, and expansion.
- [NAMESPACE.md](../Positions/NAMESPACE.md) — Persistent semantic identifiers and namespace organization.

## Representation

The authoritative C3Atlas vocabulary is represented in JSON-LD.

Each C3Atlas-defined vocabulary term has a persistent semantic identifier, explicit type, name, definition, and supporting documentation reference.

The C3Atlas vocabulary namespace is:

`https://c3atlas.org/vocabulary/`

The conventional compact prefix is `c3atlas:`.

Applicable JSON-LD contexts are maintained separately in the [Contexts](../Contexts/) directory.

## Organization and Versioning

Vocabulary versions are maintained in version-specific subdirectories.

```text
Vocabulary/
├── README.md
└── 0.6/
    └── vocabulary.jsonld
```

The vocabulary is versioned independently of C3Atlas contexts, templates, tools, and terminology releases.

Vocabulary versioning does not alter the persistent semantic identifiers of individual vocabulary terms.

## Available Versions

| Version | C3Atlas-specific terms | Status | Vocabulary |
|---|---:|---|---|
| 0.6 | 21 | Development draft | [vocabulary.jsonld](0.6/vocabulary.jsonld) |

Publication of a development draft in the C3Atlas repository does not constitute formal adoption.

## Utilization

The vocabulary is intended for utilization by C3Atlas tools and independent third-party applications.

Its interpretation and utilization do not depend upon C3Atlas-developed software.

Vocabulary expansion and revision are governed by demonstrated information representation needs and the principles established in VOCABULARY.md.
