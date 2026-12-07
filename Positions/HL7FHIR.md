# C3Atlas and HL7 FHIR: Starting Architectural Position

## 1. Purpose

C3Atlas establishes a universal reference terminology for identifying and describing clinical computational capabilities. HL7 Fast Healthcare Interoperability Resources (FHIR) provides established mechanisms for representing, publishing, exchanging, and using standardized terminology alongside other kinds of healthcare information.

C3Atlas seeks to leverage existing FHIR resources wherever appropriate, following precedents established by LOINC and other internationally recognized healthcare terminology standards.

The relationship between C3Atlas and FHIR extends beyond terminology representation. FHIR provides mechanisms through which C3Atlas identifiers can be incorporated into independently maintained descriptions of computable knowledge, technology products, clinical practice environments, computational services, and computational results.

Of particular importance is the opportunity to associate individual computational results represented in FHIR with the clinical computational capabilities exercised to produce them.

## 2. Foundational architectural principles

The relationship between C3Atlas and FHIR rests on six principles.

**Terminology primacy.** C3Atlas is fundamentally a reference terminology. Its primary responsibility is establishing and maintaining the standardized identities and descriptions of clinical computational capabilities.

**Implementation independence.** C3Atlas distinguishes clinical computational capabilities according to the semantics of their inputs and results, independently of the particular computational methods, technologies, and implementations through which capabilities are realized.

**Separation of responsibilities.** C3Atlas does not develop, maintain, distribute, or operate executable implementations of clinical computational capabilities. Just as LOINC does not maintain laboratory equipment, C3Atlas does not maintain the computational implementations that produce clinically meaningful results.

**Standards reuse.** C3Atlas leverages existing FHIR resources and established interoperability mechanisms rather than introducing new representation or exchange standards where suitable mechanisms already exist.

**Semantic reuse.** C3Atlas leverages established biomedical terminology identifiers and semantic relationships to characterize computational inputs and results. C3Atlas identifiers complement rather than replace terminology identifiers characterizing the clinical meaning of information represented in FHIR resources.

**Distributed stewardship.** Organizations and individuals can independently develop, publish, and maintain FHIR resources that reference C3Atlas identifiers. C3Atlas does not assume responsibility for the content or maintenance of these resources.

These principles are consistent with the foundational C3Atlas position on computational capability identity:

**C3Atlas identifies what can be computed from what, independently of how.**

## 3. Three foundational entities

C3Atlas distinguishes three fundamentally different entities involved in clinical computation.

| Entity | Definition |
|---|---|
| **Computational capability** | The ability to computationally produce a specified kind or collection of kinds of clinically meaningful information from specified kinds of input information, irrespective of the computational method employed. |
| **Computational implementation** | A particular realization of a computational capability. |
| **Computational result** | Information produced through the exercise of a computational capability. |

C3Atlas establishes standardized identities for computational capabilities. It does not establish identities for individual implementations or particular computational results.

The semantic characteristics of computational inputs and results are constitutive of capability identity. Meaningful semantic differences in inputs, results, or both provide the basis for distinguishing clinical computational capabilities.

A C3Atlas capability identifier is therefore not equivalent to an identifier for the kind of clinical information produced through exercising that capability.

Distinct computational capabilities may produce the same or closely related kinds of clinical information from meaningfully different kinds of input information.

Nevertheless, C3Atlas identifiers can be referenced in descriptions of both implementations and results, thereby establishing explicit relationships among these three entities.

FHIR provides several mechanisms for representing these entities and their relationships.

## 4. FHIR resources of interest

Eight existing FHIR resource types are of particular interest to C3Atlas.

| FHIR resource | Role vis-à-vis C3Atlas |
|---|---|
| **CodeSystem** | Represent standardized capability identities, definitions, and associated terminology properties. |
| **ValueSet** | Represent collections of C3Atlas capability identifiers, including collections underlying Profiles and Panels. |
| **ConceptMap** | Represent appropriate semantic mappings involving C3Atlas capability identifiers. |
| **ObservationDefinition** | Specify definitional characteristics of computational inputs and results that constitute observations. |
| **Library** | Enable externally maintained knowledge artifacts to be associated with C3Atlas capabilities. |
| **CapabilityStatement** | Potentially associate declarations of system functionality with C3Atlas capabilities. |
| **OperationDefinition** | Enable computational interfaces to be associated with the capabilities they help realize. |
| **Observation** | Represent individual computational results and identify the computational capabilities exercised to produce them, where appropriate. |

The first three are established FHIR terminology resources with direct precedents in the LOINC ecosystem. ObservationDefinition provides a potential mechanism for representing additional definitional information concerning computational inputs and results.

The remaining resources principally provide mechanisms through which independently maintained artifacts, systems, services, and computational results can make use of C3Atlas.

Additional FHIR resources, including StructureDefinition, SearchParameter, and Provenance, can support these applications through extension definition, resource discovery, and documentation of computational provenance.

The eight resources identified above remain the principal starting points for C3Atlas engagement with FHIR.

## 5. FHIR CodeSystem: Capability identity and definition

CodeSystem provides the primary FHIR terminology representation of C3Atlas.

Each formally included clinical computational capability is assigned a unique C3Atlas identifier and associated descriptive information.

Relevant CodeSystem elements include:

| Element | C3Atlas application |
|---|---|
| `concept.code` | Unique computational capability identifier. |
| `concept.display` | Computational capability name. |
| `concept.definition` | Definition of the capability according to the essential semantic characteristics of its computational inputs and results. |
| `concept.designation` | Alternative names and language-specific designations. |
| `concept.property` | Additional capability characteristics and curatorial metadata. |
| `url` | Canonical identity of the C3Atlas code system. |
| `version` | Version of the published terminology. |
| `status` | Publication status of the CodeSystem resource. |

C3Atlas's two levels of curatorial development, Basic and Refined, may be represented through defined concept-level properties.

Curatorial level is distinct from the publication status of the CodeSystem and from the standing of individual terminology concepts. Basic and Refined Capability Records represent different extents of curatorial development, not different levels of clinical importance or scientific validity.

Consistent with the C3Atlas inclusion policy, the essential semantic characteristics of computational inputs and results must be established at the Basic curatorial level.

CodeSystem representations must preserve the identity-defining semantics of each capability. Additional structured information concerning computational inputs and results may be represented through defined concept properties or maintained in associated, independently referenceable resources.

The FHIR CodeSystem representation must remain consistent with other authoritative C3Atlas representations and must not establish a separate or divergent set of capability identities.

Refinement of a Capability Record should not silently change the identity-defining input or result semantics associated with its identifier.

CodeSystem should provide the authoritative FHIR terminology representation of C3Atlas capability identities.

## 6. FHIR ValueSet: Collections of capabilities

ValueSet provides an established mechanism for representing purpose-specific collections of terminology concepts.

C3Atlas ValueSets can identify collections of clinical computational capabilities relevant to particular specialties, clinical conditions, professional activities, research purposes, or computational goals.

ValueSet also provides a potential foundation for representing collections of capabilities associated with C3Atlas Profiles and Panels.

### Profiles

Four types of C3Atlas Profiles are envisioned:

- **Product Profiles:** Capabilities supported by technology products or services.
- **Availability Profiles:** Capabilities available within actual clinical or computational environments.
- **Requirements Profiles:** Capabilities recommended, desired, or required within specified contexts.
- **Utilization Profiles:** Capabilities actually exercised within specified contexts and periods.

A ValueSet identifies a collection of capability identifiers. Additional contextual information is necessary to establish the nature of the relationship between those capabilities and the entity or context being characterized.

Profile comparisons may distinguish identical capability membership from semantic commonalities among the computational inputs and results of distinct capabilities.

Two Profiles may contain different capabilities whose results nevertheless concern the same clinical quantities, entities, or phenomena.

Such commonalities do not establish equivalent capability coverage or clinical interchangeability.

### Panels

A C3Atlas Panel identifies a determinate collection of clinical computational capabilities whose results are collectively needed to accomplish a task repeatedly undertaken in clinical practice or clinically oriented research.

ValueSet provides a potential mechanism for representing the constituent capability identifiers of a Panel.

Any such representation must preserve the complete and unambiguous membership of the identified Panel.

A Panel representation must not permit the substitution of alternative capability identifiers merely because their computational results are semantically related.

Meaningfully different collections of computational capabilities needed and used in recurring practice warrant distinct Panels, subject to the Panel inclusion criteria.

ValueSet membership alone does not establish the identity, task association, or evidence of recurring practice required for a C3Atlas Panel. Additional Panel-defining information must be maintained in appropriate associated representations.

The identity of a Panel must remain distinguishable from the canonical identity of a FHIR ValueSet representing its constituent capabilities.

The use of ValueSet follows established practices in the LOINC ecosystem, including terminology subsets, groups, and other purpose-specific collections of standardized concepts.

## 7. FHIR ConceptMap: Terminology alignment

ConceptMap provides mechanisms for representing mappings between concepts in different code systems.

Potential applications include:

- Mapping existing locally defined computational capability identifiers to C3Atlas identifiers.
- Mapping existing proprietary capability terminology to C3Atlas.
- Relating C3Atlas concepts to appropriate concepts in other established terminologies where meaningful semantic mappings exist.
- Supporting terminology migration and reconciliation.

Mappings must preserve distinctions between genuinely equivalent concepts and concepts that are merely related.

The identity of a computational capability is distinct from the identity of the information it produces, the knowledge it applies, and the implementation that realizes it.

Consequently, an external terminology identifier characterizing a computational input or result is not necessarily a mapping of the C3Atlas capability identifier itself.

### Capability mappings and semantic bindings

Two distinct uses of terminology relationships should be recognized.

| Terminology relationship | Purpose |
|---|---|
| **Capability mapping** | Establish a semantic relationship between a C3Atlas capability concept and another terminology concept identifying a computational capability or a related concept. |
| **Input or result semantic binding** | Characterize a computational input or result using an applicable external terminology identifier. |

Input and result semantic bindings should be represented in association with the relevant Computational Input Specifications and Computational Result Specifications.

ConceptMap may support these specifications where meaningful mappings between terminology concepts are needed. It should not be used to imply equivalence between a capability and one of its inputs or results.

For example, three distinct C3Atlas capabilities for estimating glomerular filtration rate may have result specifications referencing related LOINC concepts.

These references can help establish common result semantics without implying that the three capabilities are equivalent or that any capability is equivalent to a LOINC observation concept.

C3Atlas should distinguish exact semantic correspondence from broader, narrower, and other forms of semantic relatedness when establishing external terminology bindings.

ConceptMap should be used for appropriate semantic mappings rather than as a general-purpose mechanism for associating computational capabilities with arbitrary artifacts.

## 8. FHIR ObservationDefinition: Computational input and result specifications

The semantic characteristics of both computational inputs and computational results are integral to establishing the identity of a clinical computational capability.

C3Atlas Capability Records therefore include two complementary kinds of specifications.

| Specification | Foundational purpose |
|---|---|
| **Computational Input Specification (CIS)** | Establish the kinds of information from which a capability can produce its computational results. |
| **Computational Result Specification (CRS)** | Establish the kinds of information that a capability can computationally produce. |

For inputs and results that constitute observations, ObservationDefinition provides potentially useful mechanisms for specifying:

- The identity and meaning of the observation.
- Permitted data types.
- Permitted units of measure.
- Coded value domains.
- Constituent observation components.
- Relevant contextual qualifications.

ObservationDefinition may enable reuse of existing LOINC identifiers, UCUM units, terminology value sets, and other established conventions for specifying clinical information.

The same ObservationDefinition may potentially be referenced by multiple Computational Input Specifications or Computational Result Specifications where the relevant observation semantics are shared.

This provides an opportunity to reuse existing information definitions rather than independently respecifying common clinical information across multiple Capability Records.

ObservationDefinition may also help establish semantic commonalities between the results of one capability and the inputs of another, thereby supporting investigation of potential computational connectivity.

However, the suitability of a particular computational result for use as an input to another capability cannot be established solely through shared observation definitions.

ObservationDefinition's applicability is limited to inputs and results consistent with the semantics of an observation.

Not all computational inputs and results are observations. C3Atlas should not impose ObservationDefinition as a universal representation of Computational Input Specifications or Computational Result Specifications.

Other established FHIR resources and data types should be investigated where appropriate to the nature of the information being specified.

## 9. FHIR Library: Relationships to computable biomedical knowledge

FHIR Library provides mechanisms for representing and exchanging knowledge artifacts, including computable biomedical knowledge.

Independently maintained Library resources may carry or reference clinical logic, models, rules, and other knowledge used to realize clinical computational capabilities.

Associating these resources with C3Atlas identifiers could enable users and computational agents to discover knowledge artifacts relevant to particular computational capabilities.

The relationships between capabilities and knowledge artifacts are potentially many-to-many. Multiple knowledge artifacts may support realization of the same capability, and individual knowledge artifacts may support realization of multiple capabilities.

Knowledge artifacts that use meaningfully different kinds of input information to produce the same kind of computational result may realize distinct C3Atlas capabilities.

Conversely, distinct knowledge artifacts operating upon semantically equivalent kinds of input information and producing semantically equivalent kinds of results may realize the same C3Atlas capability, irrespective of their internal computational methods.

C3Atlas may reference externally maintained Library resources as part of documenting the knowledge basis or known realizations of computational capabilities.

The identification of a computational capability and the identification of a particular knowledge artifact used in its realization are separate matters.

A C3Atlas capability identifier can be associated with a Library without making the Library's identity, executable content, or internal computational methods constitutive of capability identity.

**C3Atlas does not maintain executable knowledge artifacts or their implementations.**

Responsibility for Library content, executable logic, dependencies, validation, versioning, and maintenance remains with the respective knowledge publishers and implementation developers.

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

These identities enable system developers to declare support for specific informational transformations without necessarily disclosing proprietary computational methods.

Such declarations should establish support for the input and result semantics associated with the referenced C3Atlas capability identifiers rather than merely assert that the system can produce particular kinds of clinical information.

The use of profiled or extended CapabilityStatements to reference C3Atlas identifiers or collections of identifiers warrants investigation. Such use must preserve the established semantics and scope of CapabilityStatement.

CapabilityStatement declarations should remain distinguishable from records documenting actual computational activity.

A declaration that a system supports a capability does not establish that the capability has been exercised in providing care.

C3Atlas Profiles must also accommodate products and clinical computational environments that are not FHIR-enabled.

## 11. FHIR OperationDefinition: Computational interfaces

FHIR OperationDefinition provides mechanisms for formally describing operations accessible through FHIR interfaces, including their parameters, data types, cardinalities, and other characteristics.

Externally maintained OperationDefinitions may be associated with C3Atlas identifiers to indicate the clinical computational capabilities that can be exercised through particular interfaces.

The identity of a computational operation is distinct from the identity of a clinical computational capability.

Multiple operational interfaces may support the same clinical computational capability. Conversely, a general-purpose operation, such as an operation for evaluating a computable knowledge artifact, may support numerous clinical computational capabilities.

OperationDefinition parameter specifications may provide useful information concerning the inputs and results of particular computational implementations.

However, the technical characteristics of these parameters are not necessarily constitutive of the identities of the clinical computational capabilities realized through those implementations.

Meaningful semantic differences in computational inputs and results may warrant distinct C3Atlas capability identities. Differences in operational interfaces, parameter ordering, technical representations, or invocation mechanisms do not, by themselves, warrant distinct capability identities.

C3Atlas does not define or maintain the operational interfaces through which individual implementations are invoked.

Responsibility for those interfaces remains with the corresponding standards developers, service providers, and system developers.

## 12. FHIR Observation: Computational results and capability identification

FHIR Observation provides an established mechanism for recording and exchanging many kinds of clinically meaningful information, including computationally derived information.

C3Atlas identifiers can complement existing observation terminology by identifying the clinical computational capabilities exercised to produce computational results.

### Separation of observation semantics and capability identity

The identity of the kind of information represented in an Observation is distinct from the identity of the computational capability exercised to produce it.

For example, distinct capabilities for estimating glomerular filtration rate may produce observations concerning the same underlying physiological quantity while operating upon meaningfully different kinds of input information.

| Information being represented | FHIR representation |
|---|---|
| Clinical meaning of the observation | `Observation.code` |
| Individual computational result value | `Observation.value[x]` |
| Particular method employed, where appropriate | `Observation.method` |
| Source information used to produce the result, where applicable | `Observation.derivedFrom` |
| Computational capability exercised to produce the result | C3Atlas computational-capability extension |

Established LOINC, SNOMED CT, and other appropriate terminology identifiers should be used to characterize the clinical meaning of observations, consistent with applicable FHIR terminology bindings and implementation requirements.

C3Atlas capability identifiers should not be used in `Observation.code` as substitutes for identifiers characterizing the meaning of the observation.

This distinction applies even when an appropriate existing terminology identifier for the observation is unavailable.

### Preferred mechanism for computational capability identification

**C3Atlas adopts a FHIR extension carrying a C3Atlas capability identifier as its preferred starting mechanism for associating an individual computational result represented in FHIR with the clinical computational capability exercised to produce it.**

The extension is designated `computational-capability` and uses the FHIR `Coding` data type to reference the C3Atlas CodeSystem.

The extension identifies the computational capability exercised to produce the information represented in the associated FHIR resource.

It does not identify:

- The particular computational method employed.
- The executable implementation.
- The individual execution event.
- The computable knowledge artifact used.
- The clinical meaning of the computational result independently of its production.

These aspects may be represented separately using appropriate FHIR elements and associated resources.

The proposed starting representation is illustrated below.

```json
{
  "url": "https://kgrid.github.io/C3Atlas/fhir/StructureDefinition/computational-capability",
  "valueCoding": {
    "system": "https://kgrid.github.io/C3Atlas/fhir/CodeSystem/capabilities",
    "version": "0.1.0",
    "code": "C3-10019-8",
    "display": "Meggitt–Wagner diabetic-foot lesion classification"
  }
}
```

The use of a direct extension enables the C3Atlas capability identifier to accompany the computational result wherever the containing FHIR resource is appropriately exchanged, stored, or retrieved.

The approach does not require disclosure of proprietary computational methods or access to comprehensive execution provenance.

The formal extension definition should be published as a FHIR StructureDefinition.

### Illustrative example: Meggitt–Wagner diabetic-foot lesion classification

The following synthetic FHIR Observation illustrates the separation of computational result semantics, individual result values, and computational capability identity.

```json
{
  "resourceType": "Observation",
  "id": "kgrid-wagner-synthetic-result",
  "extension": [
    {
      "url": "https://kgrid.github.io/C3Atlas/fhir/StructureDefinition/computational-capability",
      "valueCoding": {
        "system": "https://kgrid.github.io/C3Atlas/fhir/CodeSystem/capabilities",
        "version": "0.1.0",
        "code": "C3-10019-8",
        "display": "Meggitt–Wagner diabetic-foot lesion classification"
      }
    }
  ],
  "status": "final",
  "code": {
    "text": "Meggitt-Wagner diabetic-foot lesion grade"
  },
  "valueInteger": 2,
  "note": [
    {
      "text": "SYNTHETIC EXAMPLE ONLY. The sample value was not computed. No actual computational execution, clinical correctness, or patient care is represented."
    }
  ]
}
```

This example illustrates the proposed representation rather than a record of actual computational activity.

In this example:

- `Observation.code` describes the kind of information represented.
- `Observation.valueInteger` carries the illustrative result value.
- The `computational-capability` extension identifies the capability associated with the demonstration.

Additional information concerning inference, knowledge artifacts, input information, and computational provenance may be represented independently.

For example, the HL7 Clinical Practice Guidelines `cpg-caseFeatureType` extension may be relevant to characterizing inferred information where its defined semantics apply.

A separately defined knowledge-artifact extension may reference a Library or another appropriate knowledge artifact.

`Observation.derivedFrom` may reference source information actually used to produce a computational result, subject to its established FHIR semantics.

The identification of a particular knowledge artifact, the identification of a computational capability, and the documentation of computational origin should remain separate.

Neither the illustrative extension nor the synthetic Observation establishes formal profile conformance, actual computational realization, or clinical validation.

### Illustrative example: Estimated glomerular filtration rate

The C3Atlas computational capability identity position distinguishes three capabilities for estimating glomerular filtration rate from meaningfully different kinds of input information.

| C3Atlas capability | Example of an applicable Observation.code |
|---|---|
| Creatinine-based eGFR estimation | LOINC 98979-8 |
| Cystatin C-based eGFR estimation | LOINC 50210-4 |
| Combined creatinine and cystatin C-based eGFR estimation | LOINC 98980-6 |

Each capability would be identified through its distinct C3Atlas identifier in the `computational-capability` extension.

The applicable LOINC identifier would characterize the observation produced.

These LOINC codes are illustrative result representations associated with particular estimating methods. They are not necessarily applicable to every realization of the corresponding method-neutral C3Atlas capability.

A change in estimating equation may warrant a change in the applicable LOINC observation code without warranting a change in the C3Atlas capability identifier, provided the identity-defining input and result semantics remain unchanged.

Conversely, distinct C3Atlas capability identifiers may be associated with observations having shared or closely related result semantics.

This separation enables computational capability identification to remain consistent with the C3Atlas method neutrality and semantic reuse principles.

### Relationship to computational provenance

The `computational-capability` extension and FHIR Provenance serve complementary purposes.

| Representation | Principal purpose |
|---|---|
| Computational-capability extension | Identify the clinical computational capability exercised to produce the represented information. |
| FHIR Provenance | Document relevant circumstances, activities, agents, and entities associated with the production or subsequent modification of information. |

Capability identification should not require the availability of a separate Provenance resource.

Where more extensive computational provenance is available, it can supplement the capability identifier through appropriate FHIR representations.

A capability identifier associated with a computational result is an assertion concerning the capability exercised. The presence of the identifier does not independently establish the correctness of that assertion, the accuracy of the result, or the scientific validity of the implementation.

Responsibility for the accuracy of capability identification and associated provenance remains with the organizations and systems producing or maintaining those assertions.

### Applicability beyond Observation

Not all computational results are appropriately represented as Observations.

Depending on their nature, results may instead be represented using RiskAssessment, Condition, MedicationRequest, CarePlan, MeasureReport, GuidanceResponse, DiagnosticReport, or other suitable FHIR resources.

The `computational-capability` extension is envisioned as a consistent means of associating computational capabilities with computationally produced information across appropriate FHIR resource types.

Its use must preserve the established semantics of each resource, including distinctions between findings, predictions, recommendations, proposals, orders, and completed activities.

The extension does not require computational results to be represented as Observations.

### Matters for technical specification

The starting architectural choice is established: a direct FHIR extension carrying a C3Atlas capability identifier using the `Coding` data type.

Remaining technical specification matters include:

- Formal definition and publication of the StructureDefinition.
- Permitted FHIR resource and element contexts.
- Cardinality and representation of cases involving multiple computational capabilities.
- Treatment of computational results represented across multiple resources or within individual resource components.
- Constraints on the Coding elements and applicable terminology bindings.
- Representation and interpretation of terminology versions.
- Appropriate SearchParameter definitions for capability-based resource discovery.
- Relationships to existing HL7 profiles, extensions, and provenance mechanisms.

These matters concern the formal specification and appropriate use of the extension rather than the selection of the starting representation mechanism.

### Implications for computational capability accountability

Associating individual computational results with C3Atlas identifiers provides an opportunity to label clinical computational activity at its point of production.

Such labeling could provide a foundation for:

- Developing empirically derived C3Atlas Utilization Profiles.
- Discovering computational results according to the capabilities exercised to produce them.
- Investigating actual clinical computational activity.
- Examining variation in clinical computational activity across healthcare environments.
- Investigating computational adequacy and equity.
- Improving transparency and accountability for clinical computation.

The interpretation of such information must account for incomplete labeling, repeated or copied representations of results, and the distinction between result production and subsequent result use.

The existence of a labeled computational result does not necessarily establish a unique execution event or that the result was used in clinical decision-making.

The responsibility for producing, recording, exchanging, labeling, and maintaining individual computational results remains entirely outside C3Atlas.

## 13. C3Atlas, FHIR, and computational agents

FHIR and C3Atlas provide complementary forms of information to computational agents.

FHIR resources describe available healthcare information, knowledge artifacts, system behaviors, and operational interfaces. C3Atlas supplies common identities for the clinical computational capabilities that can be realized using such information, artifacts, and interfaces.

The semantic characterization of computational inputs and results provides a foundation for discovering capabilities relevant to available information and desired computational results.

Together, these mechanisms could assist computational agents in:

- Identifying capabilities relevant to explicit computational goals.
- Identifying capabilities capable of producing desired kinds of clinical information.
- Identifying capabilities that can be exercised using available kinds of input information.
- Discovering capabilities with semantically related computational results.
- Discovering knowledge artifacts and implementations associated with those capabilities.
- Determining whether relevant capabilities are available within operational environments.
- Identifying appropriate computational interfaces.
- Discovering existing computational results according to the capabilities exercised to produce them.
- Interpreting and communicating computational results.
- Identifying the determinate constituent capabilities of C3Atlas Panels.
- Investigating potential computational dependencies.
- Accounting for the capabilities exercised in providing care.

The proposed computational-capability extension is particularly important because it enables computational agents to discover not only the kinds of clinical information represented in FHIR resources but also the capabilities exercised to produce that information.

This relationship builds upon prior work on Computable Knowledge Layers and Goal-Directed Intelligence Layers.

Semantic commonality among computational inputs or results does not establish scientific suitability, clinical interchangeability, or the appropriateness of exercising particular capabilities.

C3Atlas does not itself perform goal–knowledge alignment, select computational methods, orchestrate computational services, or execute clinical computations.

It provides semantic infrastructure that can support systems undertaking those activities.

## 14. Stewardship and scope

A clear distinction must be maintained between FHIR resources constitutive of C3Atlas and independently maintained FHIR resources that make use of C3Atlas.

| Resource or content | Primary stewardship |
|---|---|
| C3Atlas CodeSystem | C3Atlas |
| C3Atlas-maintained ValueSets and ConceptMaps | C3Atlas |
| C3Atlas Panel Records and their authoritative constituent collections | C3Atlas |
| Independently developed ValueSets, ConceptMaps, and Profiles | Their respective publishers |
| Capability-related input and result specifications | C3Atlas or independent specification developers, as appropriate |
| C3Atlas-defined computational-capability extension and associated conformance resources | C3Atlas, in coordination with relevant standards organizations as appropriate |
| Library resources and computable knowledge | Knowledge publishers |
| CapabilityStatements | System developers, operators, and requirements authors |
| OperationDefinitions | Standards developers and computational service providers |
| Individual computational results | Organizations and systems producing those results |
| Capability identification assertions and computational provenance | Organizations and systems establishing and maintaining those assertions |

C3Atlas may describe, identify, and reference resources maintained by others without assuming responsibility for their content or operation.

C3Atlas stewardship of a computational-capability extension concerns its standardized meaning, representation, and appropriate terminology use.

It does not establish responsibility for the accuracy of capability identification assertions made using that extension.

Similarly, C3Atlas stewardship of input and result specifications does not establish responsibility for particular computational implementations or the clinical information those implementations produce.

Authoritative C3Atlas terminology content and associated specifications should remain independently obtainable and usable without requiring ongoing access to C3Atlas-operated FHIR services.

This separation protects C3Atlas's method neutrality, vendor independence, scientific credibility, and long-term sustainability.

## 15. Starting strategy

Initial C3Atlas development should prioritize established FHIR terminology mechanisms, particularly CodeSystem, ValueSet, and ConceptMap.

Further development should proceed in accordance with the C3Atlas computational capability identity position, the Basic and Refined curatorial model, and the independent utilization objective.

Priority activities include:

1. Develop and maintain FHIR CodeSystem representations preserving the essential computational input and result semantics of C3Atlas capabilities.
2. Investigate FHIR representations of Computational Input Specifications and Computational Result Specifications, including reuse of established biomedical terminology bindings.
3. Demonstrate the representation of C3Atlas Profile collections and determinate Panel membership using appropriate FHIR mechanisms.
4. Develop or verify and publish the formal StructureDefinition for the `computational-capability` extension.
5. Demonstrate the use of the computational-capability extension in FHIR Observation resources representing actual computational results, in addition to clearly designated synthetic examples.
6. Investigate appropriate extension contexts for other FHIR resources representing computationally produced information.
7. Demonstrate complementary use of capability identifiers, clinical terminology identifiers, source information references, knowledge artifact references, and computational provenance.
8. Investigate capability-based discovery of computational results and the potential development of empirically derived Utilization Profiles.
9. Investigate the association of C3Atlas capability identifiers with externally maintained Library, CapabilityStatement, and OperationDefinition resources.
10. Evaluate the utility of these representations for independent utilization, healthcare technology procurement, computational agents, and scientific investigation of clinical computation.

Demonstrations should establish how existing FHIR resources can collectively support capability discovery, Profile and Panel development, knowledge discovery, computational result identification, and accountability for clinical computation.

### The eDOS cautionary precedent

The history of HL7's Electronic Directory of Services (eDOS) specification provides a cautionary precedent. Despite the established practice of laboratories maintaining test compendia, the standardized electronic exchange of those compendia achieved limited adoption, and HL7 subsequently retired the eDOS specification.

This experience illustrates that the utility of terminology-based capability collections does not necessarily establish sufficient operational demand for additional representation and exchange standards.

C3Atlas should therefore prioritize demonstrating the utility of computational capability Profiles using existing FHIR resources before undertaking further standardization of their representation, exchange, automated comparison, or runtime discovery.

### Demand-driven standards development

The computational-capability extension addresses a specific representational need: associating an individual computational result with the independently identified computational capability exercised to produce it.

The extension should be pursued as a focused application of established FHIR extensibility mechanisms.

Its specification does not require the immediate development of a comprehensive C3Atlas FHIR Implementation Guide or an extensive collection of new FHIR profiles and extensions.

Any additional FHIR profiles, extensions, SearchParameters, or implementation guides should be developed in response to demonstrated needs, with careful attention to established FHIR semantics and the importance of avoiding unnecessary standards proliferation.

C3Atlas should remain applicable to clinical computational capabilities independently of whether FHIR is used to represent, realize, or communicate them.

## 16. Foundational position

C3Atlas and HL7 FHIR are complementary forms of healthcare information infrastructure.

C3Atlas establishes a universal reference terminology of clinical computational capabilities distinguished according to the semantics of their inputs and results, independently of the computational methods employed.

FHIR provides established mechanisms through which that terminology can be represented, exchanged, and incorporated into a larger ecosystem of clinical information, computable knowledge, technological functionality, and computational results.

The reuse of established biomedical terminology identifiers supports the semantic characterization of computational inputs and results without conflating those identities with computational capability identities.

The proposed computational-capability extension provides a straightforward means of making clinical computational capability identities explicit within FHIR representations of computationally produced information.

This enables computational capability identification to accompany computational results without requiring disclosure of proprietary computational methods or comprehensive execution provenance.

**C3Atlas standardizes the identities of clinical computational capabilities while enabling existing FHIR infrastructure to support their discovery, description, realization by others, and accountability. It remains a reference atlas of computational capabilities, never a repository of their executable implementations.**