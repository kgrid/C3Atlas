# C3Atlas: Independent Utilization — Starting Position

## 1. Foundational goal

**Independent utilization goal.** C3Atlas content should be readily obtainable, intelligible, and usable by external parties without requiring ongoing access to C3Atlas-operated software or services.

Independent utilization is a high-level architectural and strategic goal for C3Atlas. It extends beyond the provision of programmatic access to terminology content and informs the development of C3Atlas information models, metadata, identifiers, documentation, distribution mechanisms, licensing, and associated specifications.

C3Atlas should enable people, organizations, software systems, and computational agents to incorporate its reference content into their own activities, environments, and independently developed applications.

The widespread utilization of C3Atlas should not depend upon the development and operation of an extensive centralized software infrastructure by C3Atlas itself.

## 2. Established precedent

LOINC provides an important precedent for independent terminology utilization.

Organizations obtain LOINC terminology content, incorporate it into their information systems, map local concepts to standardized identifiers, and undertake numerous activities involving LOINC without requiring continuous interaction with centrally operated LOINC services.

The provision of centralized terminology, search, and distribution services complements rather than replaces independent utilization.

C3Atlas should adopt a comparable approach, enabling extensive independent utilization of its content while providing centrally operated services where they offer meaningful additional value.

## 3. Centralized stewardship and decentralized utilization

A fundamental distinction exists between the stewardship of reference terminology content and the utilization of that content.

C3Atlas is responsible for establishing, curating, maintaining, and publishing authoritative identities and definitions for clinical computational capabilities.

External parties are responsible for determining how they utilize those identities and definitions in their own activities.

| C3Atlas stewardship | Independent utilization |
|---|---|
| Establishing persistent capability identifiers | Incorporating identifiers into external systems |
| Curating capability definitions and metadata | Developing applications that consume capability metadata |
| Publishing authoritative terminology releases | Maintaining local copies of terminology content |
| Establishing common information specifications | Developing independently managed information resources |
| Maintaining terminology integrity | Investigating and applying terminology content |
| Providing reference information | Producing new information using that reference information |

Centralized terminology stewardship provides a common semantic foundation for decentralized utilization.

Independent utilization does not imply decentralized authority over the meanings of C3Atlas identifiers. The value of independent utilization derives in substantial part from the continued availability of authoritative, consistently maintained reference content.

## 4. Foundational principles

The independent utilization goal is supported by seven complementary principles.

**Content accessibility principle.** C3Atlas content should be readily obtainable in complete, machine-readable forms independently of its human-oriented interfaces.

**Independent intelligibility principle.** C3Atlas content should be accompanied by sufficient documentation and specifications to enable its interpretation and use outside C3Atlas-operated environments.

**Identity persistence principle.** C3Atlas identifiers and their associated meanings should remain consistently interpretable across independently operated systems, environments, and applications.

**Operational independence principle.** External parties should be able to utilize acquired C3Atlas content without requiring continuous access to centrally operated C3Atlas software or services.

**Utilization freedom principle.** C3Atlas should accommodate independently conceived applications of its content without requiring those applications to be anticipated, developed, or approved by C3Atlas.

**Technical portability principle.** C3Atlas content should be represented and distributed using information structures and technical mechanisms conducive to utilization across diverse computational environments.

**Distributed stewardship principle.** External parties should be able to independently develop, maintain, publish, and utilize information resources that reference C3Atlas content.

Together, these principles establish a foundation for widespread utilization while preserving the authoritative character of the reference terminology.

## 5. Levels of independent utilization

Independent utilization encompasses activities of varying scope and complexity.

| Level | Illustrative activity |
|---|---|
| **Reference** | Incorporating C3Atlas identifiers into independently maintained information resources. |
| **Retrieval** | Obtaining individual Capability Records or collections of records. |
| **Replication** | Maintaining local copies of complete or partial C3Atlas content. |
| **Integration** | Incorporating C3Atlas content into independently operated software systems. |
| **Analysis** | Investigating the characteristics and relationships of clinical computational capabilities. |
| **Derived resource development** | Creating Profiles, Graphs, Landscapes, mappings, and other resources referencing C3Atlas. |
| **Computation** | Exercising computational capabilities that operate over C3Atlas content. |

C3Atlas should enable all these forms of utilization without assuming responsibility for developing or operating the associated applications.

The independent utilization goal is not satisfied merely by making terminology records downloadable. Acquired content must also be sufficiently interpretable and technically usable to support substantive independent activity.

## 6. Content distribution

Complete, versioned, machine-readable terminology releases provide a fundamental mechanism for independent utilization.

C3Atlas distribution mechanisms should enable external parties to:

- Obtain complete releases of C3Atlas content.
- Retrieve individual Capability Records.
- Identify the version and publication date of acquired content.
- Obtain associated information specifications and documentation.
- Retain and utilize historical releases.
- Identify changes between successive releases.
- Update independently maintained copies.

The initial C3Atlas static API, which provides the existing collection of Capability Records as a directly retrievable JSON resource, establishes an early foundation for independent utilization.

Static publication of machine-readable resources should be recognized as a legitimate architectural approach rather than merely a preliminary substitute for dynamic software services.

Where complete reference content can be readily distributed, many operations involving that content can be undertaken independently by external systems.

## 7. Information models and metadata

Independent utilization requires attention to the intelligibility of C3Atlas content outside its originating environment.

Capability Records should not depend upon undocumented conventions, interface-specific interpretations, or proprietary software behaviors for their meaning.

Independently distributed Capability Records must preserve the essential semantic characteristics of computational inputs and results upon which capability identities are established.

Where established biomedical terminology identifiers and semantic relationships are used to characterize computational inputs and results, sufficient information should accompany those references to enable their independent interpretation.

C3Atlas should provide publicly accessible specifications describing:

- Capability Record structures.
- Metadata element definitions.
- Identifier conventions.
- Computational capability definitions.
- Typological classifications.
- Computational Input Specifications.
- Computational Result Specifications.
- Curatorial levels and record status.
- Versioning conventions.
- Relationships among C3Atlas information constructs.

Where appropriate, machine-readable schemas should complement human-readable documentation.

The objective is to enable independent interpretation and processing of C3Atlas content without requiring external parties to reverse-engineer C3Atlas-operated software.

This objective should be pursued incrementally and in accordance with the Basic and Refined approach to capability curation. Independent utilization does not require every Capability Record to contain exhaustive metadata.

## 8. Relationship to C3Atlas APIs

C3Atlas APIs provide convenient mechanisms for obtaining and interrogating reference terminology content.

However, the provision of centralized APIs should not make ongoing access to those APIs a prerequisite for substantive utilization.

| Centrally provided functionality | Independently realizable functionality |
|---|---|
| Capability Record distribution | Local record retrieval |
| Terminology search | Independently implemented search |
| Terminology validation | Local validation against an identified release |
| Collection retrieval | Independent collection construction |
| Metadata retrieval | Independent metadata analysis |
| Relationship retrieval | Independent relationship discovery |

C3Atlas may provide terminology services, search services, and other programmatic functionality where demonstrated needs warrant their development.

External parties should remain free to implement equivalent or additional functionality using acquired C3Atlas content.

API development should advance the independent utilization goal rather than create avoidable operational dependencies.

## 9. Relationship to established standards

The utilization of established information representation and interoperability standards can contribute substantially to independent utilization.

HL7 FHIR provides one important foundation for representing and distributing terminology content, including standardized mechanisms for terminology retrieval, validation, mapping, and collection representation.

C3Atlas should leverage established standards wherever they provide meaningful interoperability and portability benefits.

However, independent utilization should not depend exclusively upon adoption of any particular interoperability framework, programming language, software platform, or computational architecture.

C3Atlas content should remain accessible to FHIR and non-FHIR environments alike.

Multiple representations of C3Atlas content may be supported, provided they preserve authoritative identities, definitions, and relevant semantic distinctions.

## 10. Independent utilization of C3Atlas Profiles

C3Atlas Profiles provide a particularly important opportunity for distributed development and stewardship.

External parties should be able to independently construct and maintain:

| Profile type | Illustrative independent utilization |
|---|---|
| **Product Profiles** | Technology developers characterize capabilities supported by their products. |
| **Availability Profiles** | Healthcare organizations characterize capabilities available within their operational environments. |
| **Requirements Profiles** | Professional associations, organizations, researchers, or computational agents characterize recommended or required capabilities. |
| **Utilization Profiles** | Organizations and researchers characterize actual computational activity. |

C3Atlas provides the common capability identifiers that make these independently developed Profiles interpretable and comparable.

C3Atlas need not centrally register, store, maintain, or approve all Profiles.

Profile developers and stewards remain responsible for the accuracy, completeness, purpose, provenance, and interpretation of their Profiles.

Independent Profile development enables C3Atlas to support many organizational, scientific, professional, and commercial activities without requiring centralized management of those activities.

## 11. Independent utilization of C3Atlas Panels

C3Atlas Panels identify established, determinate collections of clinical computational capabilities whose results are collectively needed to accomplish recurring clinical or clinically oriented research tasks.

Once established and published, C3Atlas Panel definitions should be independently retrievable, interpretable, and usable.

External parties may use Panels to investigate computational support for recurring tasks, develop independently operated applications, and examine the availability and utilization of constituent capabilities.

External parties may also identify and propose candidate Panels based on documented practice.

However, independently constructed collections do not automatically acquire the status of authoritative C3Atlas Panels. Formal Panel inclusion remains subject to established C3Atlas inclusion criteria and curatorial processes.

This distinction preserves authoritative Panel identities while enabling independent investigation and application.

## 12. Independent utilization of C3Atlas Graphs

C3Atlas Graphs provide opportunities for independently investigating computational dependencies and connectivity among clinical computational capabilities.

Researchers, healthcare organizations, technology developers, and computational agents may independently:

- Discover relationships between computational inputs and results.
- Construct graphs of potential computational connectivity.
- Document established computational dependencies.
- Investigate realized computational relationships using external provenance information.
- Analyze the extent, distribution, and clinical significance of computational connectivity.

C3Atlas provides the common capability identities and descriptions underlying these investigations.

It need not construct or maintain all graphs that can be derived from its content.

Independently developed graphs should be distinguishable according to their purposes, methods of generation, provenance, scope, and underlying C3Atlas content versions.

The opportunity for independent graph development does not presuppose that clinical computational networks are extensively interconnected.

## 13. Independent utilization of C3Atlas Landscapes

C3Atlas content may be used to generate visual representations of the landscape of clinical computation.

Different external parties may develop landscapes organized according to clinical subject matter, computational result types, computational inputs, knowledge bases, clinical purposes, or other characteristics.

Multiple landscapes may be generated from the same body of C3Atlas content.

External parties may also overlay independently developed Profiles onto common visual reference spaces to investigate differences in computational availability, requirements, product support, or utilization.

Spatial coordinates, region assignments, visual encodings, and analytical mapping methods should remain distinguishable from authoritative capability identities and definitions.

C3Atlas need not establish or maintain a single authoritative visual representation of clinical computation.

Independent landscape development provides opportunities for scientific experimentation, visualization innovation, and new forms of capability discovery.

## 14. Independent utilization and higher-order clinical computation

Higher-order clinical computational capabilities introduce an especially significant opportunity for independent utilization.

C3Atlas can serve both as a reference terminology and as a reference information space over which computation can operate.

For example, an independently operated second-order clinical computational capability might accept an individual's longitudinal health information and generate a prioritized collection of patient-relevant C3Atlas capability identifiers.

Other independently operated capabilities might assess computational information needs, recommend computational activities, or investigate the adequacy of computational support within particular environments.

These activities need not involve transmitting patient-specific information to C3Atlas.

External parties could obtain C3Atlas content and undertake such computations entirely within their own operational environments.

C3Atlas does not assume responsibility for the development, execution, scientific validity, or clinical appropriateness of these independently realized computational capabilities.

Independent utilization supports the development of higher-order clinical computation while preserving C3Atlas's implementation independence and computational activity neutrality.

## 15. Licensing and permissions

The independent utilization goal requires licensing and permissions conducive to widespread utilization of C3Atlas content.

Licensing arrangements should support, to the extent legally permissible:

- Acquisition and retention of terminology content.
- Incorporation into independently operated software systems.
- Scientific and educational utilization.
- Commercial and noncommercial applications.
- Development and distribution of independently derived information resources.
- Redistribution of authoritative terminology content under applicable conditions.

Appropriate licensing provisions may be necessary to preserve terminology integrity, attribution, provenance, and the distinction between authoritative C3Atlas content and independently modified or derived content.

C3Atlas should also account for rights and restrictions associated with referenced external knowledge sources and terminology content.

C3Atlas's distribution of capability descriptions and references does not necessarily confer permissions to reproduce or utilize all referenced external materials.

Specific licensing decisions should be evaluated in relation to the independent utilization goal and the long-term public-interest purposes of C3Atlas.

## 16. Versioning, provenance, and reproducibility

Independent utilization requires mechanisms for identifying precisely which body of C3Atlas content is being utilized.

External parties should be able to establish:

- The C3Atlas release underlying an application or investigation.
- The revisions of Capability Records being referenced.
- The information specifications used to interpret those records.
- The versions of external terminologies and associated semantic specifications used to characterize computational inputs and results, where applicable.
- The provenance of independently derived information resources.
- The relationship between historical and current terminology content.

Independently maintained Profiles, Graphs, Landscapes, and other resources should identify their relevant C3Atlas content versions where appropriate.

Such practices support reproducibility, longitudinal investigation, reliable comparisons, and responsible terminology updates.

Independent utilization does not imply that acquired terminology content remains indefinitely current. External parties remain responsible for determining when updates are warranted for their particular uses.

## 17. Operational autonomy, resilience, and privacy

Independent utilization can contribute to the operational autonomy and resilience of healthcare organizations and other C3Atlas users.

Locally maintained terminology content may reduce dependence upon:

- Continuous network connectivity.
- Centrally operated terminology services.
- Particular software vendors.
- Externally imposed service availability constraints.
- Changes in centralized application functionality.

Independent utilization may also enable activities involving sensitive clinical information to occur entirely within appropriately governed external environments.

For example, an organization could undertake patient-specific computational capability discovery using a locally maintained copy of C3Atlas without disclosing patient information to C3Atlas.

These characteristics are particularly relevant as computational agents become more extensively involved in clinical activities.

Independent utilization does not itself establish the privacy, security, reliability, or regulatory compliance of external applications. Responsibility for those characteristics remains with the parties developing and operating them.

## 18. Economics and sustainability

Independent utilization has important implications for the economics of developing and sustaining C3Atlas.

A centrally operated service model could require C3Atlas to continually expand its software infrastructure, operational capacity, and technical support in response to growing utilization.

By contrast, widespread independent utilization enables much of the development and operational expenditure associated with applications of C3Atlas to be distributed among the parties deriving value from those applications.

C3Atlas can thereby concentrate its resources on its principal responsibilities:

- Identifying clinical computational capabilities.
- Establishing and maintaining authoritative definitions.
- Curating terminology metadata.
- Maintaining identifier integrity.
- Publishing reliable terminology releases.
- Developing and maintaining common specifications.

This does not eliminate the costs of terminology stewardship, distribution, documentation, or user support.

Nor does it preclude investment in centralized services when those services provide substantial collective benefits.

Rather, independent utilization provides an architectural means of separating the costs of maintaining the reference terminology from the potentially much larger costs of developing and operating applications of that terminology.

The growth of C3Atlas utilization should not necessarily require a proportional expansion of C3Atlas-operated computational infrastructure.

## 19. Independent utilization and innovation

The independent utilization goal is particularly important to the innovation-related societal objectives of C3Atlas.

Many potentially valuable applications of C3Atlas may not be foreseeable during its initial development.

External parties may develop novel approaches to:

- Clinical computational capability discovery.
- Computational adequacy assessment.
- Healthcare technology procurement.
- Clinical computational activity analysis.
- Accreditation and quality assurance.
- Computational agent design.
- Scientific mapping of clinical computation.
- Investigation of computational disparities.
- Higher-order clinical computation.

C3Atlas should enable such innovation without requiring each new application to be developed within its own technical infrastructure or institutional arrangements.

The value of C3Atlas may ultimately derive as much from independently developed uses of its content as from the uses initially envisioned by its developers.

Independent utilization therefore preserves opportunities for experimentation and innovation while maintaining a common semantic foundation.

## 20. Relationship to other foundational principles

Independent utilization complements several previously established C3Atlas positions.

| Foundational position | Relationship to independent utilization |
|---|---|
| **Method neutrality** | External parties may independently select and evaluate methods for realizing capabilities. |
| **Implementation independence** | Utilization of the terminology does not depend upon C3Atlas-maintained computational implementations. |
| **Computational activity neutrality** | External parties may explore different approaches to the extent, timing, frequency, and circumstances of clinical computation. |
| **Composition neutrality** | External parties may investigate and realize computational compositions without requiring separate composite identities. |
| **Distributed stewardship** | Independently developed resources may be maintained by the parties responsible for them. |
| **Basic and Refined curation** | External parties may utilize authoritative content at different levels of curatorial development. |

Independent utilization strengthens these positions by establishing that C3Atlas content should be usable beyond the operational and organizational boundaries of C3Atlas itself.

## 21. Responsibilities and boundaries

The independent utilization goal does not expand C3Atlas's responsibilities into the development or operation of external clinical computational applications.

C3Atlas remains responsible for the stewardship of its authoritative reference content.

External parties remain responsible for their applications, including:

- Selection of computational implementations.
- Scientific and clinical evaluation.
- Patient-specific computational activities.
- Computational orchestration and execution.
- Interpretation and utilization of computational results.
- Clinical governance.
- Independently derived information resources.
- Operational security and regulatory compliance.

C3Atlas identifies and describes clinical computational capabilities. It does not develop, maintain, distribute, or operate executable implementations of those capabilities.

Independent utilization reinforces this separation of responsibilities.

## 22. Starting strategy

Initial work toward independent utilization should prioritize:

1. Providing complete, machine-readable access to existing C3Atlas content.
2. Establishing identifiable, versioned terminology releases.
3. Documenting the structures and semantics of Capability Records.
4. Providing machine-readable information specifications where appropriate.
5. Establishing licensing arrangements conducive to widespread independent utilization.
6. Developing simple mechanisms for identifying, retrieving, and updating terminology content.
7. Demonstrating independent utilization through representative external applications.
8. Supporting independently developed Profiles, Graphs, Landscapes, and other derived information resources.
9. Investigating the programmatic information needs of computational agents and other external systems.
10. Developing additional centralized services where demonstrated needs justify their development and ongoing stewardship.

Initial demonstrations should establish that external parties can undertake meaningful activities using acquired C3Atlas content without requiring continuous interaction with C3Atlas-operated software.

Further architectural development should be informed by experience with actual independent utilization.

## 23. Indicators of progress

Progress toward independent utilization may be reflected in the emergence of:

- Independently maintained copies of C3Atlas terminology content.
- External software systems incorporating C3Atlas identifiers.
- Independently developed terminology search and retrieval mechanisms.
- Independently maintained C3Atlas Profiles.
- Scientific investigations using identified C3Atlas releases.
- Independently generated C3Atlas Graphs and Landscapes.
- Computational agents consuming C3Atlas content.
- Higher-order capabilities operating over C3Atlas content.
- Applications not originally anticipated by C3Atlas developers.

The number of requests received by centrally operated C3Atlas APIs should not be treated as the sole or principal measure of successful utilization.

Substantial utilization may occur without being directly observable to C3Atlas.

This is an anticipated consequence of independent utilization rather than an inherent deficiency.

## 24. Foundational position

Independent utilization is a high-level goal that informs the architecture, development, distribution, stewardship, and long-term sustainability of C3Atlas.

C3Atlas should establish and maintain a common, authoritative semantic foundation for clinical computation while enabling external parties to independently determine how that foundation is utilized.

Its success should not depend upon its ability to anticipate, develop, operate, or govern every application of its reference content.

**C3Atlas should aspire to become indispensable as a reference terminology without becoming indispensable as an operational service provider.**