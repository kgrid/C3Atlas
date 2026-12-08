# C3Atlas APIs — Starting Position

## 1. Foundational concept and purpose

C3Atlas provides programmatic access to its reference terminology content independently of its human-oriented interfaces.

C3Atlas Application Programming Interfaces (APIs) enable computational agents, software systems, organizations, practitioners, and researchers to retrieve, discover, and independently utilize information about clinical computational capabilities.

C3Atlas favors simple, standards-aligned, and economically sustainable approaches to programmatic information access. Static publication of machine-readable resources provides an important foundation upon which more sophisticated terminology and discovery services may subsequently be developed.

C3Atlas APIs provide information about what can be computed in healthcare. They do not perform clinical computations.

## 2. Relationship to the independent utilization goal

API development should advance the previously established C3Atlas independent utilization goal:

**Independent utilization goal.** C3Atlas content should be readily obtainable, intelligible, and usable by external parties without requiring ongoing access to C3Atlas-operated software or services.

C3Atlas APIs should facilitate independent acquisition and utilization of reference terminology content rather than establish unnecessary dependencies upon centrally operated software services.

External parties should be able to retrieve C3Atlas content and subsequently undertake substantial activities involving that content within their own computational environments.

The provision of centralized terminology and discovery services complements, rather than replaces, independent utilization.

## 3. Existing C3Atlas static API

The initial C3Atlas prototype establishes programmatic access to its collection of Capability Records through a publicly accessible static JSON resource.

**Endpoint:**

https://kgrid.org/C3Atlas/api/capabilities.json

**Access method:** HTTP GET

**Representation:** JSON

This initial implementation establishes several important architectural precedents:

- C3Atlas content is accessible independently of its user interface.
- External systems can acquire the existing collection of Capability Records through a single HTTP request.
- Computational agents can directly consume machine-readable C3Atlas content.
- External parties can retain and independently process acquired content.
- Programmatic access can be provided without a dedicated application server or database.

This implementation provides a starting foundation for subsequent API development.

Static publication should be recognized as a legitimate means of providing programmatic access rather than merely a temporary substitute for dynamic software services.

## 4. Established LOINC precedent

LOINC provides three complementary forms of programmatic access to its terminology content.

| LOINC API | Principal purpose |
|---|---|
| **FHIR Terminology Service API** | Retrieve, validate, and interrogate terminology content using established HL7 FHIR mechanisms. |
| **Search API** | Discover terminology concepts through searches of LOINC content. |
| **Download API** | Obtain complete terminology releases and associated release information. |

These APIs address distinct but complementary programmatic information needs.

The LOINC precedent also demonstrates that centralized programmatic services can coexist with widespread independent utilization of terminology content.

C3Atlas should draw upon this precedent without presuming that it must immediately reproduce the full extent of LOINC's API functionality or technical infrastructure.

## 5. Foundational API principles

C3Atlas API development should adhere to eight complementary principles.

**Programmatic accessibility principle.** C3Atlas reference content should be accessible independently of human-oriented interfaces.

**Content parity principle.** Authoritative reference information made available through human-oriented interfaces should also be available programmatically.

**Identity consistency principle.** All authoritative API representations of clinical computational capabilities should preserve C3Atlas identifiers, definitions, and the identity-defining semantic characteristics of computational inputs and results, independently of the computational methods employed.

**Technical simplicity principle.** C3Atlas should favor the least complex technical mechanisms sufficient to satisfy established programmatic information needs.

**Independent utilization principle.** C3Atlas APIs should enable external parties to acquire, retain, interpret, and independently utilize C3Atlas content.

**Programmatic discoverability principle.** Available C3Atlas API resources, operations, and information structures should themselves be programmatically discoverable.

**Standards alignment principle.** C3Atlas should leverage established standards where they provide meaningful interoperability, portability, and utilization benefits.

**Execution independence principle.** C3Atlas APIs provide information about clinical computational capabilities without realizing those capabilities.

Together, these principles establish a foundation for API development that is consistent with the broader purposes, architectural goals, and responsibility boundaries of C3Atlas.

Consistent with the C3Atlas computational capability identity position, programmatic representations should enable external parties to distinguish clinical computational capabilities according to the semantics of their inputs and results.

Established biomedical terminology identifiers and semantic relationships should be made programmatically accessible where they are used to characterize computational inputs and results.

## 6. Principal API families

Three principal API families are initially envisioned.

| C3Atlas API family | Principal purpose |
|---|---|
| **Distribution API** | Enable acquisition of collections and versioned releases of C3Atlas content. |
| **Terminology API** | Enable retrieval and interrogation of identified C3Atlas concepts and associated reference information. |
| **Search API** | Enable discovery of C3Atlas concepts satisfying specified search criteria or information needs. |

These API families are distinguished by the programmatic information needs they address rather than by their underlying implementation technologies.

They need not correspond to separately deployed software systems, independent application servers, or distinct operational infrastructures.

Individual resources or services may contribute to more than one API family.

## 7. C3Atlas Distribution API

The Distribution API enables external parties to obtain C3Atlas reference content for independent utilization.

Potential Distribution API functionality includes:

- Retrieval of the complete collection of Capability Records.
- Retrieval of identifiable terminology releases.
- Retrieval of historical terminology releases.
- Retrieval of release metadata.
- Retrieval of associated information specifications and schemas.
- Identification of changes between successive releases.
- Retrieval of additional C3Atlas-maintained reference content as it becomes available.

The existing `capabilities.json` resource constitutes the first realization of the C3Atlas Distribution API.

Subsequent development should prioritize identifiable releases, content versioning, documentation, and reliable synchronization between published representations.

The Distribution API should enable external parties to maintain independently usable copies of C3Atlas content without requiring continuous access to centrally operated services.

Given the independent utilization goal, the Distribution API is foundational to C3Atlas API development.

## 8. C3Atlas Terminology API

The Terminology API enables external systems to retrieve and interrogate identified C3Atlas concepts and associated reference information.

Potential functionality includes:

| Function | Purpose |
|---|---|
| **Identifier lookup** | Retrieve the Capability Record associated with a specified C3Atlas identifier. |
| **Definition retrieval** | Retrieve the authoritative definition of an identified capability. |
| **Metadata retrieval** | Retrieve information describing particular capability characteristics. |
| **Identifier validation** | Determine whether an identifier is recognized within a specified C3Atlas release. |
| **Collection retrieval** | Retrieve identified collections of C3Atlas capabilities. |
| **Membership validation** | Determine whether an identified capability belongs to a specified collection. |
| **Relationship retrieval** | Retrieve documented relationships involving C3Atlas capabilities. |
| **Mapping retrieval** | Retrieve established mappings involving C3Atlas identifiers. |
| **Historical retrieval** | Retrieve previously published representations of identified capabilities. |

Initially, individual Capability Record retrieval could be realized through static, independently dereferenceable resources.

More sophisticated terminology operations may subsequently be provided through established standards-based terminology services.

The Terminology API does not assume responsibility for determining the clinical appropriateness of exercising an identified capability or selecting an implementation of that capability.

## 9. C3Atlas Search API

The Search API enables external systems to discover clinical computational capabilities whose identifiers may not already be known.

Search and terminology lookup address different information needs.

Terminology lookup begins with an identified concept. Search begins with a description of information sought or criteria that relevant concepts should satisfy.

Potential searchable characteristics include:

- Capability names and definitions.
- Clinical subject matter.
- Computational result types.
- Computational inputs.
- Computational results.
- Clinical purposes.
- Applicability characteristics.
- Knowledge bases and associated references.
- Typological classifications.
- Curatorial levels.
- Orders of clinical computation.

### Input-oriented, result-oriented, and combined searches

The C3Atlas computational capability identity position establishes that clinical computational capabilities are distinguished according to the semantics of their inputs and results, independently of the computational methods employed.

This establishes a foundation for three complementary forms of capability discovery.

| Search orientation | Principal purpose |
|---|---|
| **Input-oriented search** | Discover capabilities that require or accept specified kinds of input information. |
| **Result-oriented search** | Discover capabilities that can produce specified kinds of computational results, irrespective of their input requirements. |
| **Combined input–result search** | Discover capabilities that can produce specified kinds of computational results from specified kinds of input information. |

These forms of searching address different programmatic information needs.

Input-oriented searching can assist computational agents and other users in investigating what kinds of clinically meaningful information might be computed given the kinds of information already available.

Result-oriented searching can assist in discovering capabilities that can produce desired kinds of clinical information, including distinct capabilities producing the same or closely related kinds of computational results.

Combined input–result searching can assist in identifying capabilities that satisfy both specified computational input criteria and specified computational result criteria.

### Illustrative example: eGFR estimation

The C3Atlas computational capability identity position distinguishes three clinical computational capabilities for estimating glomerular filtration rate (eGFR).

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | Body surface area-indexed eGFR | Capability A |
| Age, sex, and serum cystatin C | Body surface area-indexed eGFR | Capability B |
| Age, sex, and both serum creatinine and cystatin C | Body surface area-indexed eGFR | Capability C |

Different forms of searching could identify different collections of capabilities.

| Illustrative search | Matching capabilities among the three examples |
|---|---|
| Identify capabilities that use serum creatinine as an input. | A and C |
| Identify capabilities that produce body surface area-indexed eGFR. | A, B, and C |
| Identify capabilities that produce body surface area-indexed eGFR using only age, sex, and serum creatinine as inputs. | A |
| Identify capabilities that can be exercised given only age, sex, and serum cystatin C as available input information. | B, subject to implementation availability and other applicable constraints |

An important distinction exists between identifying capabilities that use a specified kind of input information and identifying capabilities for which all required kinds of input information are available.

The latter requires consideration of the complete computational input requirements associated with a capability.

### Semantic searching

Established biomedical terminology identifiers and semantic relationships can support searching according to the meanings of computational inputs and results.

Semantic searching may reveal commonalities among distinct capabilities even when their names, definitions, and external terminology bindings differ.

For example, related LOINC concepts, LOINC Groups, LOINC Parts, and applicable SNOMED CT concepts may assist in discovering capabilities producing semantically common or related kinds of clinical information.

Search mechanisms should distinguish exact semantic correspondence from broader, narrower, and other forms of semantic relatedness.

Shared or related terminology references do not necessarily establish identical capability identities, complete semantic equivalence, scientific suitability, or clinical interchangeability.

The ability to discover capabilities through semantic searching will depend in part upon the extent and precision of the Computational Input Specifications, Computational Result Specifications, and external terminology bindings maintained within Capability Records.

### Independent and centrally operated searching

Search functionality may initially be undertaken independently by external systems using content acquired through the Distribution API.

Centrally operated search services should be developed where they provide demonstrated advantages over independently performed searching.

Potential subsequent approaches include keyword searching, structured metadata filtering, terminology-based searching, and semantic similarity searching.

Input-oriented, result-oriented, and combined input–result searching do not necessarily require separate APIs, dedicated software services, or new technical infrastructure.

Search results should remain distinguishable from recommendations concerning the exercise of clinical computational capabilities.

Identification of a potentially relevant capability does not establish that its exercise is clinically warranted.

Similarly, a match between available kinds of input information and the input requirements of a capability does not establish that a suitable implementation is accessible, that the available information satisfies all applicable scientific and technical constraints, or that exercising the capability is clinically appropriate.

## 10. Static and dynamic API approaches

C3Atlas API functionality may be realized through static resources, dynamic software services, or combinations of both.

| Approach | Description |
|---|---|
| **Static resource access** | Retrieve previously generated, machine-readable resources published at identifiable web locations. |
| **Dynamic service access** | Submit requests to software services that process those requests and generate corresponding responses. |
| **Independent processing** | Acquire C3Atlas content and perform desired operations within external computational environments. |

Many foundational programmatic information needs can be addressed through static resource publication.

Examples include:

- Complete terminology retrieval.
- Individual Capability Record retrieval.
- Release metadata retrieval.
- Historical release retrieval.
- Published Panel retrieval.
- Information specification retrieval.
- Landscape data retrieval.

Dynamic services may be warranted for more elaborate operations, including server-side searching, filtering, collection expansion, terminology validation, and other forms of terminology interrogation.

C3Atlas should initially favor static resource publication wherever it is sufficient.

The introduction of dynamic services should be justified by demonstrated programmatic information needs, interoperability requirements, or meaningful operational advantages.

Increasing technical sophistication is not, by itself, an objective of C3Atlas API development.

## 11. Programmatic discoverability and intelligibility

C3Atlas should be programmatically discoverable and intelligible, not merely programmatically accessible.

External software systems and computational agents should be able to determine:

- What C3Atlas API resources are available.
- Where those resources are located.
- What information each resource provides.
- Which operations are supported.
- What information structures are used.
- Which content and API versions are represented.
- What limitations or conditions govern utilization.

Initially, a small machine-readable API manifest could provide descriptions of available resources and their access mechanisms.

Such a manifest could subsequently be supplemented or replaced by established specification mechanisms where appropriate.

JSON Schema, OpenAPI, and HL7 FHIR CapabilityStatement resources provide potentially useful means of describing different aspects of C3Atlas programmatic interfaces.

C3Atlas should avoid maintaining redundant interface descriptions where an established representation adequately addresses the relevant information needs.

Human-readable documentation should complement machine-readable specifications.

## 12. Content consistency and authoritative representations

C3Atlas may provide multiple representations of the same reference terminology content.

These may include:

- Human-oriented web representations.
- Native JSON representations.
- HL7 FHIR representations.
- Downloadable terminology distributions.
- Other machine-readable representations where warranted.

All authoritative representations of clinical computational capabilities should preserve C3Atlas capability identities, definitions, and the identity-defining semantic characteristics of computational inputs and results.

Information provided through different representations may vary in structure, format, or extent, but such differences should be explicit and should not introduce unintended semantic inconsistencies.

### Preservation of computational capability identity

Consistent with the C3Atlas computational capability identity position, the following distinctions must be preserved across authoritative representations:

- Meaningful semantic differences in computational inputs.
- Meaningful semantic differences in computational results.
- Semantic commonalities among the inputs and results of distinct capabilities.
- The distinction between computational capability identity and computational method or implementation identity.
- The distinction between computational capability identifiers and external terminology identifiers characterizing computational inputs and results.

An authoritative representation of a clinical computational capability must not omit or alter essential input or result semantics in ways that obscure or change the identity of that capability.

For example, the three distinct eGFR estimation capabilities must remain distinguishable in native JSON, FHIR CodeSystem representations, human-oriented representations, and downloadable terminology distributions.

Representing all three capabilities merely as eGFR estimation would fail to preserve their identity-defining distinctions.

Conversely, differences in the technical representation of semantically equivalent input or result information must not be interpreted as differences in capability identity.

### Computational Input and Result Specifications

Where Computational Input Specifications and Computational Result Specifications are maintained separately from other Capability Record content, authoritative representations should provide sufficient information to establish their relationships to the corresponding capability identifiers.

These specifications may be included directly or made accessible through appropriately identified and independently retrievable resources.

Basic and Refined Capability Records may differ in the extent of their semantic and technical specifications. However, both must preserve the essential input and result semantics necessary to establish distinct capability identity.

External terminology bindings should retain their intended meanings and relationship types across representations.

Where applicable, information concerning the referenced terminology systems and versions should be preserved to support independent interpretation and utilization.

### Complete and partial representations

Not every API response must contain a complete Capability Record.

Search results, identifier lists, collection membership representations, and other partial responses may provide selected information appropriate to their purposes.

Such representations should remain consistent with authoritative capability identities and enable users to obtain the relevant authoritative definitions and specifications.

A partial representation must not be presented as a complete definition when essential identity-defining information has been omitted.

### Generation and publication consistency

Where multiple representations are derived from the same authoritative content, generation and publication mechanisms should minimize opportunities for divergence.

The initial C3Atlas prototype generates static API content from existing Capability Records embedded within its human-oriented application.

Subsequent development may establish a shared authoritative content source from which multiple representations are generated.

The particular technical arrangement should remain a matter of implementation design rather than a foundational API requirement.

## 13. Identifiers and dereferenceable resources

Persistent C3Atlas identifiers provide the common foundation for programmatic retrieval, reference, comparison, and utilization of capability information.

Where practical, C3Atlas should provide independently dereferenceable representations of identified concepts.

For example, an individual Capability Record might eventually be retrievable through a predictable resource location such as:

`https://kgrid.org/C3Atlas/api/capabilities/{identifier}.json`

The specific resource path is illustrative and does not constitute an established endpoint specification.

A distinction should be maintained between:

| Element | Purpose |
|---|---|
| **C3Atlas identifier** | Establish the persistent identity of a clinical computational capability. |
| **Resource location** | Enable retrieval of a representation of that capability. |
| **Representation** | Provide capability information in a specified information structure and format. |

Capability identity should remain independent of particular resource locations, API implementations, and information representation technologies.

Changes in hosting arrangements or API implementations should not require changes to authoritative capability identifiers.

## 14. Versioning and reproducibility

C3Atlas API development should distinguish among at least three levels of versioning.

| Versioning level | Subject of versioning |
|---|---|
| **Content version** | An identifiable published release of C3Atlas reference terminology content. |
| **Record version** | A particular published revision of an individual Capability Record. |
| **API version** | The programmatic interface and associated information contracts. |

These versioning levels are related but need not change together.

Changes to API implementations should not necessarily alter content versions. Changes to individual Capability Records should not necessarily alter API specifications.

Versioning should enable external parties to:

- Identify the reference content underlying their applications.
- Reproduce analyses using previously acquired terminology releases.
- Determine whether updated content is available.
- Manage changes to independently maintained copies.
- Identify changes to information structures and interface expectations.

Specific versioning conventions should be developed incrementally as terminology publication and API utilization practices mature.

## 15. Relationship to HL7 FHIR

HL7 FHIR provides an established foundation for standardized terminology services and information exchange.

Consistent with *C3Atlas and HL7 FHIR — Starting Architectural Position*, C3Atlas should investigate the use of relevant FHIR resources and terminology operations.

| FHIR mechanism | Potential C3Atlas application |
|---|---|
| **CodeSystem** | Representation of authoritative capability identifiers, definitions, and properties. |
| **ValueSet** | Representation of defined collections of capability identifiers. |
| **ConceptMap** | Representation of established mappings involving C3Atlas concepts. |
| **CapabilityStatement** | Description of supported FHIR interactions and operations where a FHIR service is provided. |
| **$lookup** | Retrieval of information concerning identified capabilities. |
| **$validate-code** | Validation of identifiers or collection membership within specified terminology contexts. |
| **$expand** | Retrieval of concepts satisfying defined ValueSet membership criteria. |
| **$translate** | Retrieval of established terminology mappings. |

FHIR-based representations and services should preserve the semantic distinctions established within C3Atlas.

FHIR should not become a prerequisite for independent utilization of C3Atlas content.

Native JSON distribution, static FHIR resource publication, and dynamically operated FHIR terminology services may coexist where each provides meaningful value.

Publication of static FHIR resources should remain distinguishable from operation of a conformant FHIR terminology service.

## 16. Programmatic access to C3Atlas Profiles

C3Atlas APIs should support independent development and utilization of Profiles.

External parties should be able to obtain the capability identities and descriptions needed to independently construct, interpret, compare, and maintain:

- Product Profiles.
- Availability Profiles.
- Requirements Profiles.
- Utilization Profiles.

C3Atlas may publish Profile specifications and selected Profiles where appropriate.

However, C3Atlas should not presume responsibility for centrally registering, hosting, maintaining, or comparing all independently developed Profiles.

Many Profile-related operations can be performed externally using acquired C3Atlas content.

A dedicated Profile API should be considered only where demonstrated information needs warrant its establishment.

## 17. Programmatic access to C3Atlas Panels

As authoritative C3Atlas Panels are established, their definitions should become independently accessible through C3Atlas APIs.

Programmatically accessible Panel information may include:

- Panel identifiers and definitions.
- Associated recurring tasks.
- Constituent capability identifiers.
- Complete and unambiguous specification of determinate Panel membership.
- Evidence supporting Panel inclusion.
- Knowledge-basis references.
- Curatorial information.

Panel retrieval should enable external systems to identify and work with established collections of capabilities needed for recurring task accomplishment.

Retrieval of a Panel definition should not be confused with accomplishment of the associated task or exercise of its constituent computational capabilities.

Panel-related functionality may initially be accommodated within the Distribution and Terminology APIs.

## 18. Programmatic access to C3Atlas Graphs and Landscapes

C3Atlas APIs should enable external parties to obtain the reference information needed to independently construct and investigate C3Atlas Graphs and Landscapes.

For Graphs, relevant information includes Computational Input Specifications, Computational Result Specifications, and documented computational relationships.

For Landscapes, relevant information includes capability identities, definitions, classifications, and other metadata supporting visual organization.

C3Atlas may also publish independently retrievable graph or landscape artifacts where appropriate.

Such artifacts should be distinguishable from authoritative Capability Records and identifiable according to their purposes, methods of generation, provenance, and underlying terminology releases.

C3Atlas should not assume responsibility for enumerating all computational relationships or maintaining a single authoritative visual landscape.

Dedicated Graph or Landscape APIs should be introduced only where demonstrated needs justify them.

## 19. Computational agents as principal API consumers

Computational agents constitute an important prospective constituency for C3Atlas APIs.

Agents may need to obtain reference information concerning:

- What can be computed in healthcare.
- What information particular capabilities require.
- What kinds of information particular capabilities can produce.
- What knowledge underlies those capabilities.
- What documented computational relationships exist.
- What capabilities belong to identified collections.
- What terminology content is available for independent processing.

API design should consider these information needs from the outset.

Agent-oriented accessibility does not necessarily require specialized agent communication protocols or AI-specific API infrastructure.

Complete, well-documented, machine-readable resources may satisfy many agent information needs.

Additional agent-oriented access mechanisms should be considered where they provide demonstrated benefits.

## 20. APIs and higher-order clinical computation

C3Atlas APIs provide access to a reference information space over which higher-order clinical computational capabilities may operate.

For example, an independently realized second-order capability might acquire C3Atlas content and produce a prioritized collection of patient-relevant capability identifiers with recommendations concerning their exercise.

Other independently realized capabilities might investigate computational information requirements, assess capability availability, or examine patterns of computational activity.

Such activities can be undertaken without transmitting patient-specific clinical information to C3Atlas.

The availability of C3Atlas APIs should facilitate the development of higher-order clinical computational capabilities without making C3Atlas responsible for their realization, scientific validity, or clinical appropriateness.

The API architecture should remain consistent with the computational activity neutrality principle.

C3Atlas should support investigation of different approaches to clinical computation without prescribing computational restraint, abundance, frequency, or timing.

## 21. API scope and responsibility boundaries

C3Atlas API responsibilities concern reference terminology information.

| C3Atlas API responsibility | External responsibility |
|---|---|
| Retrieve capability definitions. | Exercise clinical computational capabilities. |
| Retrieve input specifications. | Obtain patient-specific input information. |
| Retrieve result specifications. | Produce patient-specific computational results. |
| Retrieve knowledge-basis references. | Evaluate computational methods and implementations. |
| Retrieve Panel definitions. | Accomplish associated clinical tasks. |
| Discover relevant terminology concepts. | Determine whether exercising particular capabilities is warranted. |
| Distribute Profile specifications. | Assess the adequacy of computational support. |
| Retrieve documented computational relationships. | Select and execute computational pathways. |

C3Atlas APIs should not include endpoints that perform patient-specific clinical computation, execute clinical computational implementations, orchestrate computational workflows, or independently recommend clinical actions.

C3Atlas identifies and describes clinical computational capabilities. It does not develop, maintain, distribute, or operate executable implementations of those capabilities.

API development should preserve this boundary.

## 22. API reliability and responsible utilization

Published C3Atlas APIs and resources should be accompanied by information concerning their operational status and intended conditions of utilization.

Experimental interfaces should be distinguishable from interfaces intended to provide established operational services.

As appropriate, API documentation should describe:

- Interface stability.
- Supported versions.
- Known limitations.
- Expected update practices.
- Access conditions.
- Availability commitments, if any.
- Procedures for communicating significant changes.

The existence of a publicly accessible API does not, by itself, constitute a commitment to continuous service availability, clinical-grade reliability, or indefinite interface compatibility.

C3Atlas should make operational commitments only where resources and stewardship arrangements support them.

The independent utilization goal provides an important means of reducing avoidable dependence upon centrally operated service availability.

## 23. API economics and sustainability

API development and operation introduce technical, organizational, and economic responsibilities.

Static publication of machine-readable resources offers several potential advantages:

- Limited operational infrastructure.
- Relatively low ongoing hosting costs.
- Straightforward replication and distribution.
- Reproducible resource generation.
- Reduced dependence on continuously operated application services.

Dynamic services may introduce additional responsibilities for software maintenance, performance, availability, security, monitoring, compatibility, and technical support.

Investment in API infrastructure should be proportional to demonstrated programmatic information needs.

C3Atlas should seek to avoid diverting disproportionate resources from its principal responsibility of establishing, curating, maintaining, and publishing authoritative clinical computational capability information.

Where external parties can efficiently undertake operations using acquired C3Atlas content, centrally operated equivalents need not be developed solely to provide functional completeness.

## 24. Incremental development strategy

C3Atlas API development should proceed incrementally from the existing static API implementation.

| Stage | Development objective |
|---|---|
| **1. Collection retrieval** | Provide machine-readable retrieval of the existing collection of Capability Records. Initially realized through `capabilities.json`. |
| **2. Documented distribution** | Establish API documentation, information structure specifications, resource descriptions, and identifiable content versions. |
| **3. Individual concept retrieval** | Provide independently dereferenceable representations of individual Capability Records. |
| **4. Additional reference content** | Extend programmatic access to authoritative Panels and other published C3Atlas resources as they emerge. |
| **5. Standards-based terminology services** | Introduce selected HL7 FHIR representations and terminology operations where warranted. |
| **6. Enhanced discovery services** | Introduce centralized search, filtering, semantic discovery, and other services where demonstrated needs justify them. |

These stages establish a possible progression rather than a mandatory development sequence.

Much of the initial development can be accomplished using static web hosting and existing repository-based publication mechanisms.

Further development should be informed by experience with actual programmatic utilization, including independently developed external applications.

## 25. Foundational position

C3Atlas APIs provide complementary means of acquiring, retrieving, discovering, and independently utilizing information about clinical computational capabilities.

Their development should be guided by the independent utilization goal, established terminology service precedents, technical simplicity, programmatic intelligibility, and long-term sustainability.

C3Atlas should provide centrally operated services where they offer meaningful collective value without making those services unnecessarily indispensable to the utilization of its content.

The sophistication of C3Atlas API infrastructure is not itself a measure of the success of C3Atlas.

**C3Atlas APIs make information about what can be computed in healthcare programmatically accessible. They enable others to make use of that information independently.**

## Reference resources

- LOINC FHIR Terminology Service: https://loinc.org/kb/api/fhir/
- LOINC Search API: https://loinc.org/kb/api/search-api/
- LOINC Download API: https://loinc.org/kb/api/download/
- Initial C3Atlas static API: https://kgrid.org/C3Atlas/api/capabilities.json