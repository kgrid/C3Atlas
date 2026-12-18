# C3Atlas Contexts

## Purpose

C3Atlas JSON-LD contexts establish the semantic mappings used in machine-readable representations of C3Atlas information artifacts.

A context associates compact names with persistent semantic identifiers and establishes applicable representation conventions, including datatype assignments and interpretation of resource references.

Contexts support consistent semantic interpretation and independent utilization of C3Atlas information artifacts.

## Governing Documentation

C3Atlas contexts are developed and maintained in accordance with the following Starting Positions:

- [VOCABULARY.md](../Positions/VOCABULARY.md) — Vocabulary design principles and semantic reuse conventions.
- [NAMESPACE.md](../Positions/NAMESPACE.md) — Persistent semantic identifiers and namespace organization.
- [TEMPLATES.md](../Positions/TEMPLATES.md) — Capability Record template architecture and JSON-LD representation requirements.

## Relationship to the Vocabulary

The C3Atlas vocabulary establishes the meanings and identities of C3Atlas-specific vocabulary terms. JSON-LD contexts establish how those terms and reused external vocabulary terms are referenced within information artifacts.

Contexts do not establish independent semantic definitions or substantive information requirements.

The authoritative C3Atlas vocabulary is maintained separately in the [Vocabulary](../Vocabulary/) directory.

The conventional compact prefix for the C3Atlas vocabulary is `c3atlas:`, corresponding to:

`https://c3atlas.org/vocabulary/`

## Organization and Versioning

JSON-LD context versions are maintained in version-specific subdirectories.

```text
Contexts/
├── README.md
└── 0.6/
    └── context.jsonld
```

Contexts are versioned independently of the C3Atlas vocabulary, templates, tools, and terminology releases.

Each context version has a persistent identifier established in accordance with the C3Atlas namespace architecture.

Changes to contexts must be evaluated for their effects on the semantic interpretation of existing C3Atlas information artifacts.

## Available Versions

| Version | Status | Context |
|---|---|---|
| 0.6 | Development draft | [context.jsonld](0.6/context.jsonld) |

Version 0.6 was developed in conjunction with the corresponding initial C3Atlas vocabulary and Basic Capability Record template.

Publication of a development draft in the C3Atlas repository does not constitute formal adoption.

## Utilization

C3Atlas contexts are intended for utilization by C3Atlas tools and independent third-party applications using established JSON-LD processing mechanisms.

Information artifacts should identify or incorporate their applicable context so that their semantic interpretation does not depend on undocumented conventions or C3Atlas-specific software.

Context development and maintenance are governed by demonstrated information representation needs and the principles established in VOCABULARY.md.
