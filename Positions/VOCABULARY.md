# C3Atlas Vocabulary — Starting Position

## 1. Purpose and Scope

The C3Atlas vocabulary provides the semantic foundation for identifying, representing, relating, and administering C3Atlas entities and information artifacts. It supports consistent, machine-processable representation and independent utilization of C3Atlas content.

The C3Atlas vocabulary is an infrastructural vocabulary. It is distinct from the terminology of identified clinical computational capabilities that C3Atlas establishes and maintains.

The vocabulary is intended to remain small, comprehensible, and stable. Its development is driven by demonstrated information representation needs rather than anticipated technological requirements.

The authoritative machine-readable vocabulary is maintained in JSON-LD. Persistent semantic identifiers are established in accordance with the C3Atlas namespace architecture described in [NAMESPACE.md](NAMESPACE.md).

## 2. Vocabulary Design Principles

### 2.1 Vocabulary Scope Principle

C3Atlas establishes vocabulary terms only for concepts necessary to identify, represent, relate, and administer C3Atlas entities and information artifacts.

C3Atlas does not establish terminology concepts or authoritative definitions for individual kinds of computational inputs or computational results.

Such inputs and results may be described textually and linked to concepts in existing external terminologies, vocabularies, and ontologies. The absence of suitable external terminology concepts does not justify expanding the scope of the C3Atlas vocabulary.

### 2.2 Vocabulary Minimality Principle

C3Atlas establishes its own vocabulary terms only when a demonstrated information representation need warrants them.

The importance of a concept to C3Atlas does not, by itself, establish the need for a dedicated vocabulary term. Similarly, not every distinguishable kind of entity or relationship requires a separately defined class or property.

### 2.3 Semantic Reuse Principle

C3Atlas preferentially reuses established external vocabulary terms when their meanings are sufficient for C3Atlas purposes.

External terms should be selected based on their established meanings, not merely the apparent suitability of their names. Specialized C3Atlas terms should be established only when existing terms are unavailable or semantically insufficient.

### 2.4 Architectural Simplicity Principle

C3Atlas seeks to minimize overall architectural complexity rather than merely minimize the number of C3Atlas-specific vocabulary terms.

Reusing an external vocabulary term should not unnecessarily introduce complex information models, technological dependencies, or representation requirements. Establishing a straightforward C3Atlas term may be preferable to adopting a more elaborate external mechanism.

### 2.5 Explicit Typing Principle

When entity types are represented, they are established explicitly.

Entity types are not established implicitly through names, capitalization conventions, identifier patterns, or namespace paths.

Explicit typing does not require every identifiable entity to belong to a separately established C3Atlas class.

### 2.6 Semantic Traceability Principle

C3Atlas vocabulary terms and Information Element Specifications maintain explicit, machine-readable relationships to the documentation from which their meanings and requirements are derived.

These relationships support understanding, maintenance, impact analysis, and independent utilization of C3Atlas information artifacts.

### 2.7 Implementation Independence Principle

C3Atlas does not introduce foundational vocabulary terms solely to accommodate anticipated software, validation, querying, authoring, or other technical implementation requirements.

Foundational information requirements are distinguished from the technical mechanisms by which those requirements are satisfied or their satisfaction is established.

Technical implementation needs may inform vocabulary development when they reveal substantive information representation requirements.

### 2.8 Definitional Economy Principle

Authoritative definitions and requirements should not be unnecessarily duplicated across C3Atlas information artifacts.

Where an authoritative definition or requirement is established elsewhere, explicit references should be used in preference to maintaining redundant specifications.

## 3. Semantic Reuse Conventions

C3Atlas adopts JSON-LD as its foundational machine-readable representation and selectively reuses established semantic web standards and vocabularies.

The initial conventions are:

- Use JSON-LD `@id` for resource identification and `@type` for explicit typing.
- Reuse RDF and RDF Schema for foundational semantic representation and vocabulary declarations.
- Reuse Schema.org properties for general-purpose information representation, including names, descriptions, identifiers, versions, timestamps, and relationships.
- Use `schema:name` consistently for human-readable names of entities and vocabulary terms.
- Use `schema:description` to express authoritative definitions of vocabulary terms.
- Use `schema:isBasedOn` to establish relationships to supporting documentation.
- Reuse established datatypes, where appropriate.

The conventional compact prefix for the C3Atlas vocabulary is `c3atlas:`.

Selective reuse of external vocabulary terms does not imply adoption of the complete information models, software, or methodological approaches associated with those vocabularies.

## 4. Vocabulary Maintenance and Expansion

The authoritative C3Atlas vocabulary is maintained as a versioned JSON-LD information artifact. Each C3Atlas-defined vocabulary term has a persistent semantic identifier, explicit type, name, definition, and supporting documentation reference.

Vocabulary development and maintenance are coordinated with the development of Capability Record templates and other C3Atlas information artifacts.

**The introduction of a new C3Atlas vocabulary term requires an articulated information representation need and consideration of whether existing terms can adequately address that need.**

Proposals for vocabulary expansion should consider:

- Whether the proposed term addresses a demonstrated need.
- Whether an existing C3Atlas or external vocabulary term is sufficient.
- Whether the information can be represented through a simpler structure.
- Whether the proposed term introduces unnecessary architectural complexity.
- Whether the term falls within the established scope of the C3Atlas vocabulary.

Vocabulary changes should preserve semantic traceability and be evaluated for their effects on existing templates, records, contexts, and other dependent information artifacts.

The vocabulary should be expanded incrementally in response to demonstrated needs. Anticipated future requirements alone are insufficient justification for expansion.
