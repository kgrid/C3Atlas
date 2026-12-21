# C3Atlas Starting Positions

These documents describe the initial policy, concepts, and architecture guiding C3Atlas development. They provide a basis for discussion, refinement, and implementation as practical needs and evidence emerge. They are starting positions, not finalized standards or claims about features already implemented in the prototype.

## Document guide

This folder contains **16 starting-position documents**, listed below by filename. This README is their index.

| File | Position | Question addressed |
| --- | --- | --- |
| [SCOPE.md](SCOPE.md) | Scope of undertaking | What does C3Atlas undertake to document, and when may it develop computational capabilities? |
| [INDEPENDENT.md](INDEPENDENT.md) | Independent utilization | How can external parties obtain, interpret, and use C3Atlas content without depending on centrally operated services? |
| [API.md](API.md) | APIs | How should programmatic access evolve from static publication to terminology and discovery services while supporting independent utilization? |
| [IDENTITY.md](IDENTITY.md) | Computational capability identity | How do input and result semantics distinguish capabilities independently of computational methods? |
| [INCLUSION.md](INCLUSION.md) | Inclusion policy | Which computational capabilities belong in C3Atlas, and how should they be distinguished and curated? |
| [TEMPLATES.md](TEMPLATES.md) | Capability Record templates | How do templates represent required and optional information elements and support Basic and Refined Capability Records? |
| [LABELING.md](LABELING.md) | Identification and labeling | How can capabilities in products and artifacts be identified and labeled, and how can purchaser demand encourage adoption? |
| [NAMESPACE.md](NAMESPACE.md) | Namespace and URI organization | How can persistent URIs identify C3Atlas entities and artifacts independently of their hosting location? |
| [PROFILE.md](PROFILE.md) | Computational capability profiles | How can collections describe what products support, environments provide, contexts require, and users actually exercise? |
| [PANELS.md](PANELS.md) | Panels | How can established collections of capabilities identify the information needed for recurring clinical tasks? |
| [GRAPHS.md](GRAPHS.md) | Graphs | How can computational dependencies and potential connectivity among capabilities be described and investigated? |
| [ORDERS.md](ORDERS.md) | Orders of clinical computation | How do computations about clinical phenomena differ from computations about other computations? |
| [HL7FHIR.md](HL7FHIR.md) | HL7 FHIR architecture | How can existing interoperability standards represent capability terminology and its relationships to implementations and results? |
| [VOCABULARY.md](VOCABULARY.md) | Vocabulary | Which terms describe C3Atlas entities, information artifacts, and their relationships? |
| [LHS.md](LHS.md) | Learning Health Systems | How can learning health systems identify the computations that produced clinical information and trace its origins? |
| [TOOLS.md](TOOLS.md) | Software tools | How should tools support creation, curation, inspection, and independent use of C3Atlas artifacts? |

## How the positions fit together

- **Setting the scope.** C3Atlas documents realized capabilities and supports their discovery and use. It may also develop capabilities that make substantive use of C3Atlas content as a computational resource.
- **Defining a capability.** Identity distinguishes capabilities by their inputs and results. Inclusion sets the criteria for a record. Clinical relevance determines scope. C3Atlas does not assess quality, clinical utility, or value.
- **Representing a record.** The namespace supplies persistent identifiers. The [vocabulary](../Vocabulary/README.md) defines terms, [JSON-LD contexts](../Contexts/README.md) map compact names to identifiers, and [templates](../Templates/README.md) specify required and optional information.
- **Relating capabilities.** Profiles describe capabilities associated with an entity or context. Panels group capabilities for recurring tasks. Graphs describe dependencies. Orders distinguish computations about clinical phenomena from computations about computation itself.
- **Tracing clinical computation.** Labeling connects capabilities to products and knowledge artifacts. The FHIR position describes how to link definitions, implementations, and results. Learning Health Systems can use those links to trace the computational origins of clinical information.
- **Using content independently.** The API and software tools positions describe how people and systems can work with C3Atlas content outside centrally operated services. See the [static API](../api/README.md) for current access and the [Tools guide](../Tools/README.md) for software specifications and shared resources.

Across these positions, a capability remains distinct from a particular implementation or result. Inclusion does not establish local availability, actual utilization, clinical effectiveness, or safety. Collections and relationships do not by themselves prescribe executable workflows.

For project rationale and adoption priorities, see [VALUE.md](../VALUE.md) and [STRATEGY.md](../STRATEGY.md). For the working prototype, setup, and implemented conventions, return to the [repository README](../README.md).
