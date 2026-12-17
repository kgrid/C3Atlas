# C3Atlas Starting Positions

These documents describe the initial policy, concepts, and architecture guiding C3Atlas development. They provide a basis for discussion, refinement, and implementation as practical needs and evidence emerge. They are starting positions, not finalized standards or claims about features already implemented in the prototype.

## Document guide

This folder contains **eleven starting-position documents**, listed below by filename. This README is their index.

| File | Position | Question addressed |
| --- | --- | --- |
| [INDEPENDENT.md](INDEPENDENT.md) | Independent utilization | How can external parties obtain, interpret, and use C3Atlas content without depending on centrally operated services? |
| [API.md](API.md) | APIs | How should programmatic access evolve from static publication to terminology and discovery services while supporting independent utilization? |
| [IDENTITY.md](IDENTITY.md) | Computational capability identity | How do input and result semantics distinguish capabilities independently of computational methods? |
| [INCLUSION.md](INCLUSION.md) | Inclusion policy | Which computational capabilities belong in C3Atlas, and how should they be distinguished and curated? |
| [TEMPLATES.md](TEMPLATES.md) | Capability Record templates | How do templates represent required and optional information elements and support Basic and Refined Capability Records? |
| [LABELING.md](LABELING.md) | Identification and labeling | How can capabilities in products and artifacts be identified and labeled, and how can purchaser demand encourage adoption? |
| [NAMESPACE.md](LABELING.md) | Use of Unique Namespace | How can dereferenceable URIs be associated with key C3Atlas elements and content? |
| [PROFILE.md](PROFILE.md) | Computational capability profiles | How can collections describe what products support, environments provide, contexts require, and users actually exercise? |
| [PANELS.md](PANELS.md) | Panels | How can established collections of capabilities identify the information needed for recurring clinical tasks? |
| [GRAPHS.md](GRAPHS.md) | Graphs | How can computational dependencies and potential connectivity among capabilities be described and investigated? |
| [ORDERS.md](ORDERS.md) | Orders of clinical computation | How do computations about clinical phenomena differ from computations about other computations? |
| [HL7FHIR.md](HL7FHIR.md) | HL7 FHIR architecture | How can existing interoperability standards represent capability terminology and its relationships to implementations and results? |
| [VOCABULARY.md](VOCABULARY.md) | C3Atlas approach to its vocabulary | What will be the terms used in C3Atlas to describe computational capabilities, and which terminologies will they be drawn from? |

## How the positions fit together

Identity establishes how input and result semantics distinguish capabilities independently of computational methods. Inclusion establishes which capabilities qualify for records and how those records are curated. Templates describe the record structures, required and optional information elements, and threshold for incremental refinement. Identification and labeling addresses associating those identities with documented capabilities in products, systems, services, and knowledge artifacts, including procurement incentives for adoption. Profiles characterize collections associated with entities, contexts, or purposes; panels identify collections associated with recurring tasks. Graphs describe computational connectivity, while orders distinguish the subject matter of computational results. The FHIR position addresses representation and exchange using established standards. Independent utilization establishes the broader goal of making reference content usable outside C3Atlas-operated environments while preserving authoritative terminology stewardship.

The API position applies the independent utilization goal to programmatic access and its incremental development. For the currently implemented endpoint and retrieval examples, see the [static API guide](../api/README.md).

Across these positions, a capability remains distinct from a particular implementation or result. Inclusion does not establish local availability, actual utilization, clinical effectiveness, or safety. Collections and relationships do not by themselves prescribe executable workflows.

For project rationale and adoption priorities, see [VALUE.md](../VALUE.md) and [STRATEGY.md](../STRATEGY.md). For the working prototype, setup, and implemented conventions, return to the [repository README](../README.md).
