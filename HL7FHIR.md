# C3Atlas and HL7 FHIR: Starting Architectural Position

## 1. Purpose

C3Atlas establishes a universal reference terminology for identifying and describing clinical computational capabilities. HL7 Fast Healthcare Interoperability Resources (FHIR) provides established mechanisms for representing, publishing, exchanging, and using standardized terminology alongside other kinds of healthcare information.

C3Atlas seeks to leverage existing FHIR resources wherever appropriate, following precedents established by LOINC and other internationally recognized healthcare terminology standards.

The relationship between C3Atlas and FHIR extends beyond terminology representation. FHIR provides mechanisms through which C3Atlas identifiers can be incorporated into independently maintained descriptions of computable knowledge, technology products, clinical practice environments, computational services, and computational results.

## 2. Foundational architectural principles

The relationship between C3Atlas and FHIR rests on five principles.

**Terminology primacy.** C3Atlas is fundamentally a reference terminology. Its primary responsibility is establishing and maintaining the standardized identities and descriptions of clinical computational capabilities.

**Implementation independence.** C3Atlas identifies what can be computed independently of the particular computational methods, technologies, and implementations through which capabilities are realized.

**Separation of responsibilities.** C3Atlas does not develop, maintain, distribute, or operate executable implementations of clinical computational capabilities. Just as LOINC does not maintain laboratory equipment, C3Atlas does not maintain the computational implementations that produce clinically meaningful results.

**Standards reuse.** C3Atlas leverages existing FHIR resources and established interoperability mechanisms rather than introducing new representation or exchange standards where suitable mechanisms already exist.

**Distributed stewardship.** Organizations and individuals can independently develop, publish, and maintain FHIR resources that reference C3Atlas identifiers. C3Atlas does not assume responsibility for the content or maintenance of these resources.

## 3. Three foundational entities

C3Atlas distinguishes three fundamentally different entities involved in clinical computation.

| Entity | Definition |
|---|---|
| **Computational capability** | What can be computed. |
| **Computational implementation** | A particular realization of a computational capability. |
| **Computational result** | Information produced through the exercise of a computational capability. |

C3Atlas establishes standardized identities for computational capabilities. It does not establish identities for individual implementations or particular computational results.

Nevertheless, C3Atlas identifiers can be referenced in descriptions of both implementations and results, thereby establishing explicit relationships among these three entities.

FHIR provides several mechanisms for representing these entities and their relationships.

## 4. FHIR resources of interest

Eight existing FHIR resource types are of particular interest to C3Atlas.

| FHIR resource | Role vis-à-vis C3Atlas |
|---|---|
| **CodeSystem** | Represent standardized capability identities, definitions, and associated terminology properties. |
| **ValueSet** | Represent collections of C3Atlas capability identifiers. |
| **ConceptMap** | Represent mappings involving C3Atlas capability identifiers. |
| **ObservationDefinition** | Specify definitional characteristics of computational results that constitute observations. |
| **Library** | Enable externally maintained knowledge artifacts to be associated with C3Atlas capabilities. |
| **CapabilityStatement** | Potentially associate declarations of system functionality with C3Atlas capabilities. |
| **OperationDefinition** | Enable computational interfaces to be associated with the capabilities they help realize. |
| **Observation** | Enable particular computational results to be associated with C3Atlas capabilities, where appropriate. |

The first three are established FHIR terminology resources with direct precedents in the LOINC ecosystem. ObservationDefinition provides a potential mechanism for representing additional definitional information.

The remaining resources principally provide mechanisms through which independently maintained artifacts, systems, services, and computational results can make use of C3Atlas.

## 5. FHIR CodeSystem: Capability identity and definition

CodeSystem provides the primary FHIR representation of C3Atlas.

Each formally included clinical computational capability is assigned a unique C3Atlas identifier and associated descriptive information.

Relevant CodeSystem elements include:

| Element | C3Atlas application |
|---|---|
| `concept.code` | Unique computational capability identifier. |
| `concept.display` | Computational capability name. |
| `concept.definition` | Definition of what can be computed. |
| `concept.designation` | Alternative names and language-specific designations. |
| `concept.property` | Additional capability characteristics and curatorial metadata. |
| `url` | Canonical identity of the C3Atlas code system. |
| `version` | Version of the published terminology. |
| `status` | Publication status of the CodeSystem resource. |

C3Atlas's two levels of curatorial development, Basic and Refined, may be represented through defined concept-level properties.

Curatorial level is distinct from the publication status of the CodeSystem and from the standing of individual terminology concepts. Basic and Refined Capability Records represent different extents of curatorial development, not different levels of clinical importance or scientific validity.

CodeSystem should provide the authoritative terminology representation of C3Atlas capability identities. More complex descriptive information may be maintained in associated, independently referenceable resources where appropriate.

## 6. FHIR ValueSet: Collections of capabilities

ValueSet provides an established mechanism for representing purpose-specific collections of terminology concepts.

C3Atlas ValueSets can identify collections of clinical computational capabilities relevant to particular specialties, clinical conditions, professional activities, research purposes, or computational goals.

ValueSet also provides a foundation for C3Atlas Profiles, which characterize collections of capabilities associated with specified entities, contexts, and purposes.

Four types of C3Atlas Profiles are envisioned:

- **Product Profiles:** Capabilities supported by technology products or services.
- **Availability Profiles:** Capabilities available within actual clinical or computational environments.
- **Requirements Profiles:** Capabilities recommended, desired, or required within specified contexts.
- **Utilization Profiles:** Capabilities actually exercised within specified contexts and periods.

A ValueSet identifies a collection of capability identifiers. Additional contextual information is necessary to establish the nature of the relationship between those capabilities and the entity or context being characterized.

The use of ValueSet follows established practices in the LOINC ecosystem, including terminology subsets, groups, and other purpose-specific collections of standardized concepts.

## 7. FHIR ConceptMap: Terminology alignment

ConceptMap provides mechanisms for representing mappings between concepts in different code systems.

Potential applications include:

- Mapping locally defined computational capability identifiers to C3Atlas identifiers.
- Mapping proprietary capability terminology to C3Atlas.
- Relating C3Atlas concepts to appropriate concepts in other established terminologies.
- Supporting terminology migration and reconciliation.

Mappings must preserve distinctions between genuinely equivalent concepts and concepts that are merely related.

In particular, the identity of a computational capability is not necessarily equivalent to the identity of the information it produces, the knowledge it applies, or the implementation that realizes it.

ConceptMap should be used for appropriate semantic mappings rather than as a general-purpose mechanism for associating computational capabilities with arbitrary artifacts.

## 8. FHIR ObservationDefinition: Computational result specifications

The nature and meaning of computational results are integral to establishing the identity of a clinical computational capability.

C3Atlas Capability Records may therefore include structured Computational Result Specifications describing the kinds of information a capability can produce.

For results that constitute observations, ObservationDefinition provides potentially useful mechanisms for specifying:

- The identity and meaning of the result.
- Permitted data types.
- Permitted units of measure.
- Coded value domains.
- Constituent result components.
- Relevant contextual qualifications.

ObservationDefinition may enable reuse of existing LOINC identifiers, UCUM units, terminology value sets, and other established conventions for specifying clinical information.

Its applicability is limited to computational results consistent with the semantics of an observation. Not all computational results are observations, and C3Atlas should not impose ObservationDefinition as a universal representation of Computational Result Specifications.

## 9. FHIR Library: Relationships to computable biomedical knowledge

FHIR Library provides mechanisms for representing and exchanging knowledge artifacts, including computable biomedical knowledge.

Independently maintained Library resources may carry or reference clinical logic, models, rules, and other knowledge used to realize clinical computational capabilities.

Associating these resources with C3Atlas identifiers could enable users and computational agents to discover knowledge artifacts relevant to particular computational capabilities.

The relationships between capabilities and knowledge artifacts are potentially many-to-many. Multiple knowledge artifacts may support realization of the same capability, and individual knowledge artifacts may support realization of multiple capabilities.

C3Atlas may reference externally maintained Library resources as part of documenting the knowledge basis or known realizations of computational capabilities.

**C3Atlas does not maintain executable knowledge artifacts or their implementations.** Responsibility for Library content, executable logic, dependencies, validation, versioning, and maintenance remains with the respective knowledge publishers and implementation developers.

C3Atlas provides common capability identities that help make the computational contributions of independently maintained knowledge artifacts more readily discoverable.

## 10. FHIR CapabilityStatement: Declaring computational functionality

FHIR CapabilityStatement provides an established means of describing the technical functionality of FHIR systems.

Of particular relevance to C3Atlas is its distinction among three kinds of capability declarations:

| CapabilityStatement kind | C3Atlas Profile analogue |
|---|---|
| `capability` | Product Profile |
| `instance` | Availability Profile |
| `requirements` | Requirements Profile |

FHIR CapabilityStatement also provides precedents for machine-mediated capability discovery, procurement, requirements specification, and comparison of required and supported functionality.

However, existing FHIR CapabilityStatements primarily describe technical system behaviors, not the clinically meaningful computations those systems can perform.

A system may declare that it supports the evaluation of Clinical Quality Language without identifying the particular clinical computational capabilities it makes available.

C3Atlas can potentially complement CapabilityStatement by supplying standardized identities for such capabilities.

The use of profiled or extended CapabilityStatements to reference C3Atlas identifiers or collections of identifiers warrants investigation. Such use must preserve the established semantics and scope of CapabilityStatement.

C3Atlas Profiles must also accommodate products and clinical computational environments that are not FHIR-enabled.

## 11. FHIR OperationDefinition: Computational interfaces

FHIR OperationDefinition provides mechanisms for formally describing operations accessible through FHIR interfaces, including their parameters, data types, cardinalities, and other characteristics.

Externally maintained OperationDefinitions may be associated with C3Atlas identifiers to indicate the clinical computational capabilities that can be exercised through particular interfaces.

The identity of a computational operation is distinct from the identity of a clinical computational capability.

Multiple operational interfaces may support the same clinical computational capability. Conversely, a general-purpose operation, such as an operation for evaluating a computable knowledge artifact, may support numerous clinical computational capabilities.

C3Atlas does not define or maintain the operational interfaces through which individual implementations are invoked. Responsibility for those interfaces remains with the corresponding standards developers, service providers, and system developers.

## 12. FHIR Observation: Computational results

FHIR Observation provides an established mechanism for recording and exchanging many kinds of clinically meaningful information, including computationally derived information.

For appropriate kinds of computational results, C3Atlas identifiers may help establish what was computed, independently of the particular implementation used.

This application has a particularly direct parallel with LOINC's role in identifying laboratory and clinical observations.

Where C3Atlas identifiers appropriately identify the meaning of an observation, they may be used in `Observation.code`, subject to applicable terminology bindings and implementation requirements.

Where an established LOINC or other terminology identifier already identifies the result, that identifier should be preserved. The computational capability through which the result was produced may be identified separately through appropriate metadata or provenance mechanisms.

Not all computational results are appropriately represented as Observations. Depending on their nature, results may instead be represented using RiskAssessment, Condition, MedicationRequest, CarePlan, MeasureReport, or other suitable FHIR resources.

Associating computational results with C3Atlas identifiers could provide a foundation for developing Utilization Profiles and for investigating the extent, distribution, and consequences of clinical computational activity.

The responsibility for producing, recording, exchanging, and maintaining individual computational results remains entirely outside C3Atlas.

## 13. C3Atlas, FHIR, and computational agents

FHIR and C3Atlas provide complementary forms of information to computational agents.

FHIR resources describe available healthcare information, knowledge artifacts, system behaviors, and operational interfaces. C3Atlas supplies common identities for the clinically meaningful computations that can be realized using such resources and interfaces.

Together, these mechanisms could assist computational agents in:

- Identifying capabilities relevant to explicit computational goals.
- Discovering knowledge artifacts and implementations associated with those capabilities.
- Determining whether relevant capabilities are available within operational environments.
- Identifying appropriate computational interfaces.
- Interpreting and communicating computational results.
- Accounting for the capabilities exercised in providing care.

This relationship builds upon prior work on Computable Knowledge Layers and Goal-Directed Intelligence Layers.

C3Atlas does not itself perform goal–knowledge alignment, select computational methods, orchestrate computational services, or execute clinical computations. It provides semantic infrastructure that can support systems undertaking those activities.

## 14. Stewardship and scope

A clear distinction must be maintained between FHIR resources constitutive of C3Atlas and independently maintained FHIR resources that make use of C3Atlas.

| Resource or content | Primary stewardship |
|---|---|
| C3Atlas CodeSystem | C3Atlas |
| C3Atlas-maintained ValueSets and ConceptMaps | C3Atlas |
| Independently developed ValueSets, ConceptMaps, and Profiles | Their respective publishers |
| Capability-related result specifications | C3Atlas or independent specification developers, as appropriate |
| Library resources and computable knowledge | Knowledge publishers |
| CapabilityStatements | System developers, operators, and requirements authors |
| OperationDefinitions | Standards developers and computational service providers |
| Individual computational results | Organizations and systems producing those results |

C3Atlas may describe, identify, and reference resources maintained by others without assuming responsibility for their content or operation.

This separation protects C3Atlas's method neutrality, vendor independence, scientific credibility, and long-term sustainability.

## 15. Starting strategy

Initial C3Atlas development should prioritize established FHIR terminology mechanisms, particularly CodeSystem, ValueSet, and ConceptMap.

Further investigation should address the representation of Computational Result Specifications and the means by which externally maintained FHIR resources can reference C3Atlas identifiers.

Demonstrations should establish how existing FHIR resources can collectively support capability discovery, profile development, knowledge discovery, computational result identification, and accountability for clinical computation.

### The eDOS cautionary precedent

The history of HL7's Electronic Directory of Services (eDOS) specification provides a cautionary precedent. Despite the established practice of laboratories maintaining test compendia, the standardized electronic exchange of those compendia achieved limited adoption, and HL7 subsequently retired the eDOS specification.

This experience illustrates that the utility of terminology-based capability collections does not necessarily establish sufficient operational demand for additional representation and exchange standards.

C3Atlas should therefore prioritize demonstrating the utility of computational capability profiles using existing FHIR resources before undertaking further standardization of their representation, exchange, automated comparison, or runtime discovery.

### Demand-driven standards development

Any additional FHIR profiles, extensions, or implementation guides should be developed in response to demonstrated needs, with careful attention to established FHIR semantics and the importance of avoiding unnecessary standards proliferation.

C3Atlas should remain applicable to clinical computational capabilities independently of whether FHIR is used to represent, realize, or communicate them.

## 16. Foundational position

C3Atlas and HL7 FHIR are complementary forms of healthcare information infrastructure.

C3Atlas establishes a universal vocabulary for identifying what can be computed in healthcare. FHIR provides established mechanisms through which that vocabulary can be represented, exchanged, and incorporated into a larger ecosystem of clinical information, computable knowledge, technological functionality, and computational results.

**C3Atlas standardizes the identities of clinical computational capabilities while enabling existing FHIR infrastructure to support their discovery, description, realization by others, and accountability. It remains a reference atlas of computational capabilities, never a repository of their executable implementations.**