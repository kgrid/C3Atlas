# C3Atlas: Capability Record Templates — Starting Position

## Purpose

C3Atlas uses templates to represent its Capability Record information models and guide the creation, curation, representation, and exchange of Capability Records.

Templates provide a practical means for humans and computational agents to understand and apply C3Atlas information models.

## Template design principle

**A C3Atlas Capability Record template represents all information elements established for its applicable information model, explicitly distinguishing required and optional elements.**

The objective is minimum mandatory content, not minimum template content.

This principle applies to both Basic and Refined Capability Record templates.

## Information models, templates, records, and schemas

C3Atlas distinguishes four related information artifacts:

| Artifact | Purpose |
|---|---|
| Information model | Establishes the constituent information elements of Capability Records, their meanings, and their requirements. |
| Record template | Provides a reusable structure for representing and authoring Capability Records in accordance with an information model. |
| Capability Record | A populated instance of a template representing an identified clinical computational capability. |
| Technical schema | Provides a machine-processable specification of structural and other formally expressible conformance requirements. |

These artifacts are conceptually distinct, although particular technical representations may combine some of their functions.

## Basic and Refined Capability Record templates

C3Atlas establishes templates for Basic and Refined Capability Records, corresponding to its two levels of curatorial development.

The Basic template supports breadth of coverage by minimizing mandatory authoring and formalization requirements.

The Refined template extends the Basic template through greater formalization of existing information elements and the introduction of additional information elements.

Refinement preserves the established identity of a computational capability.

### Threshold for refinement

A Basic Capability Record becomes a Refined Capability Record when either:

- At least one of its Basic information elements is developed to satisfy the corresponding Refined information element specification; or
- At least one information element exclusive to the Refined Capability Record template is populated in accordance with its specification.

All Basic information requirements continue to apply to Refined Capability Records.

**Designation as Refined indicates that a Capability Record has undergone refinement in at least one respect, not that its refinement is complete.**

Refinement may be incremental and selective. Refined Capability Records may differ considerably in the nature and extent of their refinement. There is no requirement to complete the Refined Capability Record template.

Populating optional Basic information elements does not, by itself, constitute refinement.

## Initial Basic Capability Record template

The initial Basic Capability Record template comprises thirteen information elements, nine required and four optional.

| Information element | Requirement | Responsibility |
|---|---|---|
| Capability Identifier | Required | C3Atlas-assigned |
| Capability Name | Required | Author |
| Capability Definition | Optional | Author |
| Computational Input Specification (CIS) | Required | Author |
| Computational Result Specification (CRS) | Required | Author |
| Evidence of Realization | Required | Author |
| Date of Documented Realization | Optional | Author |
| Knowledge Basis | Optional | Author |
| Typological Classification | Optional | Author or curator |
| Curatorial Level | Required | C3Atlas-assigned |
| Record Status | Required | C3Atlas-assigned |
| Date and Time Created | Required | System-generated |
| Date and Time Last Modified | Required | System-generated |

Only four information elements require mandatory substantive authoring: Capability Name, CIS, CRS, and Evidence of Realization.

Basic CIS and CRS consist of lists of one or more intelligibly described computational inputs and results, respectively. Greater semantic formalization is reserved for Refined Capability Records.

## Template identification and maintenance

Templates are independently managed information artifacts.

C3Atlas templates should have:

- A descriptive name.
- A unique template identifier.
- An explicit template version.
- An identified applicable curatorial level.
- A human-readable representation.
- Accompanying definitions and authoring guidance.
- A machine-readable representation when established.

Template versioning is distinct from Capability Record administration and C3Atlas release-level versioning.

## Independent utilization

C3Atlas templates should be publicly available, independently obtainable, and usable without access to C3Atlas-operated software or services.

Independent utilization of templates supports record authoring, external contributions, independent inventories of computational capabilities, information exchange, and the development of third-party authoring and curation tools.

## Implementation independence

C3Atlas templates concern the representation of information about computational capabilities, not the implementation or execution of computational capabilities.

Templates must respect C3Atlas's established principles of method neutrality, evaluative neutrality, semantic reuse, and implementation independence.

No particular templating technology, serialization format, database technology, or software environment is constitutive of a C3Atlas information model.

## Template development

Information models and their associated templates should be developed and tested together.

Proposed templates should be evaluated through their application to diverse, previously realized clinical computational capabilities.

Reusable subordinate templates may be introduced where demonstrated information-modeling needs warrant them, particularly in the development of Refined Capability Records.

Unnecessary template specialization, formalization, and complexity should be avoided.

## Template representation

Linked data representation principle. JSON-LD is the foundational representation for C3Atlas Capability Record templates and Capability Records at all levels of curatorial development. Other representations may be derived from these foundational representations to support authoring, validation, presentation, exchange, and independent utilization.

## Foundational position

**C3Atlas uses publicly available, reusable templates to make its Capability Record information models explicit, understandable, and practically applicable by humans and computational agents.**
