# C3Atlas Graphs — Starting Position

## 1. Foundational concept

Beyond identifying and describing individual clinical computational capabilities, C3Atlas provides a foundation for revealing computational dependencies and connectivity among capabilities.

A **C3Atlas Graph** is a graph of clinical computational capabilities, identified using C3Atlas identifiers, in which relationships among capabilities represent computational dependencies or potential computational connectivity.

C3Atlas Graphs can emerge from relationships between the computational results produced by some capabilities and the computational inputs required by others. These relationships exist independently of the particular methods, technologies, temporal arrangements, and organizational environments through which capabilities are realized.

C3Atlas need not separately enumerate and identify compositions of computational capabilities to make these relationships visible.

## 2. Starting hypothesis concerning computational connectivity

The extent of computational connectivity among clinical computational capabilities is not presently well established. A reasonable starting hypothesis is that the networks revealed through C3Atlas will be highly sparse, with many computational capabilities having few or no dependencies upon other clinical computational capabilities.

Much clinical computation may involve producing clinically meaningful information from directly observed, measured, or reported information rather than from the results of other clinical computational capabilities.

Furthermore, clinical tasks may require multiple kinds of computational results without those results being computationally dependent upon one another. The collective consideration of computational results by practitioners does not necessarily entail their computational integration.

The extent, distribution, clinical significance, and evolution of computational connectivity are empirical matters. C3Atlas Graphs provide a means of investigating these matters without presupposing that extensive computational interconnectivity exists or will emerge.

The foundational justification for C3Atlas does not depend upon the existence or emergence of extensively interconnected networks of clinical computational capabilities.

## 3. Foundational principles

The C3Atlas approach to computational dependencies and connectivity rests on five complementary principles.

**Composition neutrality principle.** The identity of a clinical computational capability is independent of whether its realization involves exercising other computational capabilities, provided the identity-defining semantic characteristics of its computational inputs and results remain unchanged.

**Computational dependency principle.** When a clinical computational capability requires a computational result as an input, it necessarily depends upon the prior or concurrent exercise of a computational capability capable of producing a result that satisfies that input requirement.

**Persistence of computational origin principle.** A computational result retains its computational origin regardless of when, where, how, or by whom it was produced and how it is subsequently represented, stored, transmitted, retrieved, or reused.

**Computational connectivity principle.** Networks of clinical computational capabilities arise from relationships between the computational results produced by some capabilities and the computational inputs required by others.

**Implementation independence principle.** C3Atlas describes computational dependencies and connectivity without prescribing, maintaining, or executing the computational implementations and workflows through which capabilities are realized.

These principles are consistent with *C3Atlas: Computational Capability Identity — Starting Position*, which establishes meaningful semantic differences in computational inputs, computational results, or both as the basis for differentiating clinical computational capabilities.

Differences in the internal computational composition of a capability do not, by themselves, warrant distinct capability identities. However, differences in the kinds of information required as inputs or produced as results may warrant distinct capability identities, irrespective of whether those differences arise in the context of computational composition.

Together, these principles establish a foundation for revealing computational relationships without extending C3Atlas's responsibilities into computational implementation or orchestration.

## 4. Computational dependency and execution dependency

A fundamental distinction exists between computational dependency and execution dependency.

| Dependency | Definition |
|---|---|
| **Computational dependency** | A computational capability requires information that is itself the product of exercising another computational capability. |
| **Execution dependency** | Realizing a computational capability on a particular occasion requires another computational capability to be exercised on that occasion. |

For example, a clinical computational capability requiring estimated glomerular filtration rate (eGFR) as an input necessarily depends upon the prior or concurrent exercise of an eGFR estimation capability.

As illustrated in the C3Atlas computational capability identity position, multiple distinct clinical computational capabilities can produce estimates of GFR.

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | Body surface area-indexed eGFR | Capability A |
| Age, sex, and serum cystatin C | Body surface area-indexed eGFR | Capability B |
| Age, sex, and both serum creatinine and cystatin C | Body surface area-indexed eGFR | Capability C |

A downstream capability requiring eGFR may have potential computational connectivity with each of these three capabilities.

Whether the result of any particular eGFR estimation capability satisfies the input requirement of the downstream capability depends upon the precise semantics of that requirement and any applicable scientific and clinical constraints.

The three eGFR estimation capabilities should retain their distinct identities even when their results satisfy a common downstream input requirement.

The eGFR value may have been computed moments earlier or at a previous clinical encounter. It may have been computed manually or by machine, within the same organization or elsewhere. Retrieving a previously computed eGFR value eliminates the immediate need to compute it again but does not eliminate the underlying computational dependency.

Computational dependency does not necessarily imply dependence upon a particular computational capability, method, or implementation. Multiple distinct computational capabilities may produce results capable of satisfying a given input requirement.

Established biomedical terminology concepts and relationships may help reveal such alternative computational relationships through the identification of shared or related result semantics.

However, semantic commonality among computational results does not, by itself, establish their scientific or clinical interchangeability.

C3Atlas Graphs principally characterize computational dependencies rather than execution dependencies.

## 5. Computational Input and Result Specifications

Two complementary specifications within C3Atlas Capability Records provide the foundation for revealing computational dependencies and connectivity.

| Specification | Purpose |
|---|---|
| **Computational Input Specification (CIS)** | Describe the information required or accepted as inputs to a clinical computational capability. |
| **Computational Result Specification (CRS)** | Describe the nature, meaning, and representational characteristics of the information a clinical computational capability can produce. |

Wherever appropriate, these specifications should use common semantic references drawn from established healthcare terminologies and information standards.

Computational Input Specifications should distinguish inputs that are necessarily computational results from inputs that may originate through observation, measurement, reporting, or other means.

Where an input is necessarily a computational result, its specification can potentially reference one or more C3Atlas-identified capabilities capable of producing that result.

Computational Input and Result Specifications serve two complementary purposes:

- Describing individual clinical computational capabilities.
- Revealing computational relationships among independently identified capabilities.

The first purpose is foundational to C3Atlas irrespective of the extent to which computational connectivity is subsequently revealed. The second provides an additional opportunity for scientific investigation and operational application.

## 6. Graph emergence and representation

C3Atlas Graphs need not be constructed and maintained centrally as a separate body of terminology content. They can emerge from the structured descriptions and relationships contained within individual Capability Records.

In a basic C3Atlas Graph:

- Nodes represent clinical computational capabilities identified using C3Atlas identifiers.
- Directed edges represent relationships between computational results produced by one capability and computational inputs required or accepted by another.

Many nodes may have few or no edges. C3Atlas Graphs may consist of isolated capabilities, small groups of interconnected capabilities, and potentially larger networks. No particular graph structure or degree of connectivity is presumed.

Computational relationships may be represented implicitly or explicitly.

**Implicit relationships** are discoverable through comparisons of Computational Input and Result Specifications.

**Explicit relationships** are documented within or alongside Capability Records, potentially referencing scientific or technical sources establishing particular computational dependencies.

Implicit relationships provide a scalable foundation for discovering computational connectivity. Explicit relationships can supplement them where additional curatorial effort is warranted.

More elaborate graph representations may be developed as needed to account for multiple inputs and results, alternative dependencies, conditional relationships, and other characteristics of clinical computation.

C3Atlas Graphs do not necessarily represent executable computational graphs or prescribed sequences of computational activity.

## 7. Types of C3Atlas Graphs

Three kinds of C3Atlas Graphs are initially envisioned.

| Graph type | Description |
|---|---|
| **Potential Graph** | Represents computational connectivity suggested by relationships between computational input and result specifications. |
| **Established Graph** | Represents computational relationships supported by documented scientific or technical knowledge. |
| **Realized Graph** | Represents computational dependencies among capabilities actually exercised in producing particular computational results. |

Potential Graphs can support the discovery of previously unrecognized computational possibilities.

Established Graphs can make documented computational relationships more readily discoverable and understandable.

Realized Graphs can help reveal the computational dependencies underlying actual clinical work, including dependencies extending across different times, technologies, and organizations.

The development of Realized Graphs requires information beyond that contained in C3Atlas itself, including records of computational activity and associated provenance.

The extent to which potential computational relationships correspond to established or realized computational relationships is a matter for empirical investigation.

C3Atlas provides common capability identities and descriptions underlying all three graph types without assuming responsibility for constructing or maintaining every such graph.

## 8. Computational connectivity and scientific appropriateness

Semantic compatibility between computational results and computational inputs is important but does not, by itself, establish the scientific appropriateness of exercising connected capabilities in combination.

Several factors may affect the suitability of particular computational relationships:

- Differences in the precise meanings of computational inputs and results.
- Differences in units, data types, and representational characteristics.
- Differences in temporal requirements and applicable time horizons.
- Differences in applicable patient populations and clinical circumstances.
- Method-specific assumptions and limitations.
- Conditional and alternative input requirements.
- Scientific limitations associated with the combined application of otherwise valid computational methods.

Consequently, potential computational connectivity must remain distinguishable from scientifically established computational relationships.

Even documented relationships do not necessarily establish the appropriateness of exercising particular capabilities together in every clinical circumstance.

C3Atlas can make computational possibilities and established relationships visible without adjudicating the scientific merits or clinical appropriateness of every possible computational pathway.

## 9. Relationship to computational capability identity and inclusion

C3Atlas does not require a separate category of identifiers for computational capabilities realized through the composition of other capabilities.

The evaluative neutrality, granularity, method neutrality, semantic reuse, and inclusion principles established in the C3Atlas computational capability identity and inclusion positions apply equally to capabilities realized directly and capabilities realized through composition.

Capability identity is established according to the semantic characteristics of computational inputs and results, independently of the internal computational methods or compositions employed.

| Circumstance | Treatment within C3Atlas |
|---|---|
| A demonstrated computational composition produces a meaningfully distinct kind of clinically relevant information. | Eligible for inclusion as a distinct computational capability, subject to all inclusion criteria. |
| A demonstrated computational composition produces an existing kind of computational result from meaningfully different kinds of input information. | Eligible for inclusion as a distinct computational capability, subject to all inclusion criteria. |
| A computational composition operates upon semantically equivalent kinds of input information and produces semantically equivalent kinds of computational results as an existing capability. | No distinct capability identifier is warranted solely because of its compositional realization. |
| A proposed computational composition has not yet been realized. | Not eligible for formal inclusion until the realization criterion is satisfied. |
| A computational dependency exists between previously identified capabilities. | May be represented through input and result specifications or explicitly documented relationships. |

### Illustrative example

Consider two clinical computational capabilities that produce the same kind of GFR category classification.

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | GFR category classification | Capability D |
| Previously computed eGFR | GFR category classification | Capability E |

Capability D may be realized through the composition of creatinine-based eGFR estimation and GFR category classification.

Capability E requires an already-established eGFR result as its input.

Although both capabilities produce the same kind of computational result, they represent distinct informational transformations because their input requirements are meaningfully different.

Capability D could also be realized through an integrated computational method that does not separately expose an intermediate eGFR result.

The distinction between Capability D and Capability E is grounded in their computational input semantics, not in the internal structure of their implementations.

Whether a capability is realized through a single computational method or through multiple interconnected methods is not, by itself, constitutive of capability identity.

A capability realized compositionally today may subsequently be realized through a single integrated method without changing its C3Atlas identity, provided its identity-defining input and result semantics remain unchanged.

Similarly, a capability realized through a single integrated method today may subsequently be realized through the composition of other capabilities without changing its identity.

Computational relationships that depend upon particular methods or internal compositions should not be presumed to apply universally to every realization of a method-neutral C3Atlas capability.

Accordingly, a separate C3Atlas Composite construct is not presently warranted.

## 10. Relationship to other C3Atlas constructs

C3Atlas Graphs complement other C3Atlas organizing mechanisms.

| Construct | Primary organizing purpose |
|---|---|
| **Capability Records** | Identify and describe individual clinical computational capabilities. |
| **Typology** | Classify computational capabilities according to their characteristics. |
| **Profiles** | Characterize collections of computational capabilities associated with specified entities, contexts, or purposes. |
| **Panels** | Identify established collections of computational capabilities needed to accomplish recurring tasks. |
| **Graphs** | Reveal computational dependencies and connectivity among capabilities. |

Profiles principally concern membership in collections of capabilities. Graphs principally concern computational relationships among capabilities.

Panels identify established collections of computational capabilities whose results are collectively needed to accomplish tasks repeatedly undertaken in clinical practice or clinically oriented research.

The constituent capabilities of a Panel may have few or no computational dependencies upon one another. Their results may be integrated through professional judgment rather than further computation.

**Clinical integration of computational results is not necessarily computational integration of those results.**

Consequently, the prevalence of recurring clinical tasks requiring multiple computational results should not be interpreted as evidence of extensive computational connectivity.

Neither Profiles nor Panels are prerequisites for establishing C3Atlas Graphs.

## 11. Potential value to computational agents

C3Atlas Graphs could provide a resource for computational agents pursuing clinical computational goals, particularly in circumstances involving computational dependencies.

An agent seeking to produce a particular computational result may need to determine whether the information required to produce that result is already available or could be obtained by exercising other computational capabilities.

Where relevant computational dependencies exist, C3Atlas Graphs could assist computational agents in:

- Identifying upstream computational dependencies.
- Discovering capabilities that can produce required intermediate results.
- Identifying alternative computational pathways.
- Determining which computational dependencies can be satisfied within particular operational environments.
- Recognizing missing capabilities that limit the realization of computational goals.
- Accounting for computational dependencies underlying particular computational results.

C3Atlas Profiles and Graphs could be used together. An Availability Profile identifies computational capabilities available within an environment, whereas a Graph reveals potential or established relationships among capabilities.

The operational significance of using Profiles and Graphs together will depend upon the extent and nature of computational connectivity within particular clinical domains and environments.

This establishes a relationship between C3Atlas Graphs and prior work on Computable Knowledge Layers and Goal-Directed Intelligence Layers without presupposing that goal-directed clinical computation generally requires complex computational compositions.

C3Atlas itself does not select computational pathways, orchestrate computational implementations, or execute clinical computations.

## 12. Scientific significance

C3Atlas Graphs introduce opportunities for scientific investigation of the extent and nature of computational connectivity in healthcare.

An important initial objective is to determine whether clinical computational capabilities are predominantly independent, sparsely interconnected, or organized into more extensively interconnected networks within particular clinical domains.

Such investigations could address:

- The proportion of clinical computational capabilities with dependencies upon other clinical computational capabilities.
- The density, depth, and breadth of clinical computational networks.
- Variation in computational connectivity across clinical specialties and practice environments.
- The existence of computational capabilities upon which many other capabilities depend.
- Commonly required intermediate computational results.
- The existence and prevalence of alternative computational pathways.
- Computational bottlenecks and missing capabilities.
- The clinical significance of particular computational dependencies.
- Changes in computational connectivity over time.
- The extent to which agentic computing contributes to changes in computational connectivity.

Network sparsity and clinical significance are distinct characteristics. Even a highly sparse network may contain consequential computational dependencies.

Where such dependencies exist, the unavailability of a particular clinical computational capability may limit access not only to the information that capability produces but also to downstream computational results requiring that information.

C3Atlas Graphs may therefore support investigations of clinical computational adequacy and equity in circumstances where computational dependencies are consequential.

The scientific value of C3Atlas Graphs does not require a finding of extensive computational connectivity. Establishing that clinical computational capabilities are predominantly independent or only sparsely interconnected would itself be an informative scientific finding.

## 13. Curatorial implications

The development of C3Atlas Graphs should remain consistent with the Basic and Refined approach to Capability Record curation and the established principles of clinical computational capability identity.

**Basic Capability Records** must establish the essential semantic characteristics of computational inputs and results necessary to establish the distinct identity of each clinical computational capability.

These essential semantic specifications provide an initial foundation for discovering computational relationships among independently identified capabilities.

However, Basic Capability Records need not contain exhaustive input and result specifications, exhaustive external terminology bindings, or comprehensive documentation of computational dependencies.

**Refined Capability Records** provide opportunities to develop more detailed Computational Input and Result Specifications and to document scientifically established computational relationships.

Additional curatorial development may include:

- More precise specification of computational input and result semantics.
- More comprehensive reuse of established biomedical terminology identifiers and relationships.
- Identification of inputs that necessarily originate as computational results.
- Identification of alternative capabilities capable of producing required computational results.
- Documentation of conditional and method-specific computational relationships.
- Documentation of scientific and clinical constraints affecting computational connectivity.

Such refinement should elaborate the established identity of a capability without changing its identity-defining computational input or result semantics.

The extent to which computational connectivity can be revealed will depend in part upon the availability, precision, and completeness of these specifications.

An important distinction must therefore be maintained between:

- **Actual computational sparsity:** Relatively few computational dependencies exist among the capabilities under investigation.
- **Apparent computational sparsity:** Relatively few computational dependencies are discoverable because of incomplete terminology coverage, insufficiently detailed specifications, incomplete recognition of semantic commonalities, or limitations in the mechanisms used to identify relationships.

The absence of a discoverable relationship between two C3Atlas capabilities does not necessarily establish the absence of an actual or potential computational relationship.

Similarly, the discovery of shared or related terminology references does not necessarily establish a computational dependency or the scientific appropriateness of a potential computational relationship.

Investigations of computational connectivity should account for the extent of curatorial development of the underlying Capability Records.

Curatorial investment in input and result specifications may have value beyond improving individual records where those specifications contribute to revealing meaningful computational relationships.

However, C3Atlas should not impose a requirement to comprehensively identify and document all possible computational relationships as a condition of capability inclusion.

The semantic information required to establish distinct capability identity should remain distinguishable from the additional curatorial information that may be useful in revealing computational connectivity.

## 14. Distributed development and stewardship

C3Atlas provides the standardized capability identities and descriptive information underlying C3Atlas Graphs.

Graph development, analysis, publication, and stewardship can be undertaken independently by researchers, healthcare organizations, professional associations, technology developers, and computational agents.

Independently developed graphs may be identifiable, versioned, machine-processable information artifacts with explicit purposes, scope, provenance, and stewardship.

Such graphs do not necessarily require identifiers assigned by C3Atlas.

C3Atlas does not assume responsibility for the completeness, scientific validity, clinical appropriateness, or operational realization of independently developed graphs.

This distributed approach enables scientific investigation and operational experimentation without imposing centralized responsibility for enumerating all possible computational compositions.

## 15. Starting strategy

Initial work on C3Atlas Graphs should prioritize empirical investigation and representative demonstrations rather than anticipatory development of extensive computational networks.

The following activities are envisioned:

1. Develop complementary Computational Input and Result Specifications that support semantic comparison and linkage.
2. Identify documented examples of computational dependencies among clinical computational capabilities.
3. Demonstrate the emergence of C3Atlas Graphs from relationships between independently curated Capability Records.
4. Investigate the extent, distribution, and clinical significance of computational connectivity within selected clinical domains.
5. Develop approaches for distinguishing actual computational sparsity from apparent sparsity attributable to incomplete terminology coverage or curatorial development.
6. Investigate the representation of alternative, conditional, and method-specific computational dependencies.
7. Establish means of distinguishing potential, established, and realized computational relationships.
8. Investigate the combined use of C3Atlas Profiles, Panels, and Graphs where computational dependencies are relevant.
9. Investigate whether and how advances in agentic computing affect computational connectivity over time.

Further investment in graph-related curation, representation, exchange, and operational applications should be guided by empirical findings and demonstrated utility.

The development of C3Atlas Graphs should leverage established semantic and graph representation standards wherever appropriate.

No particular graph representation technology should be constitutive of computational capability identity.

C3Atlas should not develop or maintain executable computational graphs, computational workflows, or orchestration logic.

## 16. Foundational position

C3Atlas Graphs provide a means of revealing and investigating computational dependencies and connectivity among independently identified clinical computational capabilities.

Their emergence depends primarily upon the systematic identification and description of individual computational capabilities and their inputs and results, rather than upon the enumeration of computational compositions.

Clinical computational networks may prove to be highly sparse. The extent, distribution, clinical significance, and evolution of computational connectivity remain open scientific matters.

C3Atlas Graphs represent an additional scientific and operational opportunity enabled by C3Atlas rather than a foundational assumption upon which its justification depends.

**C3Atlas should enable the discovery of the structure of clinical computation, not presuppose what that structure will turn out to be.**