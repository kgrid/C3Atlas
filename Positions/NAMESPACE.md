# C3Atlas: Namespace and URI Organization — Starting Position

**Position identifier:** https://c3atlas.org/position/namespace

## Purpose

C3Atlas establishes and maintains its own namespace to support the persistent identification, logical organization, referencing, and independent utilization of its entities and information artifacts.

The foundational C3Atlas namespace is:

`https://c3atlas.org/`

## Namespace independence principle

**C3Atlas uses c3atlas.org as its enduring namespace for the identification, logical organization, and reference of its entities and information artifacts, independently of their physical storage, hosting infrastructure, technical representations, and means of presentation.**

The organization of the C3Atlas namespace need not correspond directly to the organization of files, directories, repositories, databases, or software systems.

Changes to technical infrastructure should not necessitate changes to established C3Atlas identifiers.

## Namespace organization

C3Atlas establishes the following initial namespaces.

| Namespace | Identifies |
|---|---|
| `/capability/` | Clinical computational capabilities. |
| `/record/` | Capability Records. |
| `/template/` | Capability Record templates, particular template versions, and Information Element Specifications. |
| `/vocabulary/` | C3Atlas-defined semantic vocabulary terms. |
| `/position/` | C3Atlas stated positions. |
| `/context/` | JSON-LD contexts. |

Additional namespaces may be established where demonstrated needs arise.

## Distinct identities

C3Atlas distinguishes the identities of computational capabilities from those of the information artifacts that describe them.

Similarly, C3Atlas distinguishes:

- Templates from particular template versions.
- Information elements from their specifications within particular template versions.
- Stated positions from their technical representations.

Distinct identities do not necessarily require independently administered identifier assignment mechanisms.

## Identifier construction

C3Atlas favors intelligible, descriptive, and systematically constructed URIs.

The following URI patterns illustrate the initial namespace organization.

| Identifiable entity | Illustrative URI |
|---|---|
| Computational capability | `https://c3atlas.org/capability/C3-10001-6` |
| Capability Record | `https://c3atlas.org/record/C3-10001-6` |
| Capability Record template | `https://c3atlas.org/template/basic` |
| Particular template version | `https://c3atlas.org/template/basic/1.0` |
| Information element | `https://c3atlas.org/vocabulary/computationalInputSpecification` |
| Information Element Specification | `https://c3atlas.org/template/basic/1.0#cis` |
| Stated position | `https://c3atlas.org/position/identity` |
| JSON-LD context | `https://c3atlas.org/context/1.0` |

Namespace paths should favor complete, intelligible words over abbreviations. Entity category paths should use lowercase, singular nouns. Persistent URIs should avoid file extensions and implementation-specific details.

## Identifier assignment and derivation

C3Atlas independently assigns identifiers to:

- Clinical computational capabilities.
- Capability Record templates.
- C3Atlas-defined vocabulary terms.
- C3Atlas stated positions.

Other identifiers should be systematically derived wherever appropriate.

Capability Record identifiers are derived from their associated capability identifiers. Template version identifiers are derived from template identifiers and version designations. Information Element Specification identifiers are derived from particular template version identifiers and element keys.

Unnecessary identifier assignment mechanisms should be avoided.

## Persistence and non-reassignment

Established C3Atlas identifiers are intended to remain persistent.

Previously assigned identifiers must never be reassigned to different entities.

Archiving a Capability Record does not extinguish its identifier or the identifier of its associated computational capability.

Stated positions retain their identities as their content evolves. Published template versions retain their distinct identities and remain independently obtainable.

## Application access paths

The case-sensitive `/Tools/` path is reserved for public access to C3Atlas software tools.

Individual tools are accessible through URLs of the form:

`https://c3atlas.org/Tools/{tool-name}/{tool-name}.html`

Tool names within application access paths should use lowercase, hyphen-separated words.

Application access URLs are distinct from persistent semantic identifiers assigned to C3Atlas entities and information artifacts.

The organization of software source code, build products, and deployment infrastructure need not correspond directly to the organization of public application access paths.

The establishment of application access paths does not, by itself, warrant expansion of the C3Atlas semantic vocabulary.

The development, organization, and deployment of C3Atlas tools are described in [Tools/README.md](../Tools/README.md).

## Dereferenceability

C3Atlas URIs should resolve to meaningful information about the entities they identify.

URI resolution may be supported through different technical mechanisms over time. No particular resolution mechanism, hosting arrangement, or representation format is constitutive of C3Atlas identity.

Persistent identification and technical dereferenceability are distinct architectural concerns.

## Linked data representation

The C3Atlas namespace supports the foundational use of JSON-LD for Capability Record templates and Capability Records.

C3Atlas-defined vocabulary terms establish explicit semantic identities for information elements, entity types, relationships, and controlled values.

Established external semantic identifiers should be reused wherever appropriate.

JSON-LD contexts should be independently distributable and usable without requiring continuous access to C3Atlas-operated services.

## Namespace stewardship

The long-term stewardship of c3atlas.org is a foundational responsibility of C3Atlas.

Namespace development and maintenance should prioritize:

- Continuity of domain ownership and control.
- Persistence of established identifiers.
- Consistency of identifier construction.
- Continued accessibility of identified information artifacts.
- Independence from particular technical infrastructures.
- Controlled expansion of the namespace in response to demonstrated needs.

## Vocabulary scope principle 

C3Atlas establishes vocabulary terms only for concepts necessary to identify, represent, relate, and administer C3Atlas entities and information artifacts. C3Atlas does not establish terminology concepts or authoritative definitions for individual kinds of computational inputs or computational results. Such inputs and results may be described textually and linked to concepts in existing external terminologies, vocabularies, and ontologies. The absence of suitable external terminology concepts does not justify expanding the scope of the C3Atlas vocabulary.

## Foundational position

**The C3Atlas namespace provides enduring identities for C3Atlas entities and information artifacts, independent of the technologies through which they are stored, maintained, represented, and accessed.**
