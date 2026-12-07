# C3Atlas: Computational Capability Profiles — Starting Position

## 1. Foundational concept

Beyond identifying individual clinical computational capabilities, C3Atlas provides a common reference terminology for establishing, communicating, comparing, and assessing collections of computational capabilities associated with specified entities, contexts, and purposes.

A **C3Atlas Profile** is an identifiable collection of clinical computational capabilities, expressed using C3Atlas identifiers, that characterizes the capabilities associated with a specified entity, context, or purpose.

C3Atlas identifies what is known to be computable in healthcare. C3Atlas Profiles provide a means of specifying what can be computed, is available to be computed, is expected to be computable, or has actually been computed within particular contexts.

## 2. Established precedents

C3Atlas Profiles draw on two complementary precedents in established healthcare informatics standards.

**LOINC and laboratory test compendia.** The established practice of laboratories maintaining their own test compendia and mapping locally identified laboratory services to LOINC demonstrates how a universal reference terminology can support independently maintained descriptions of capabilities provided by particular organizations. LOINC Groups, panels, and terminology-based value sets provide additional precedents for establishing purpose-specific collections of standardized concepts.

**HL7 FHIR CapabilityStatement.** The longstanding FHIR CapabilityStatement standard establishes an important precedent for distinguishing capabilities supported by technology products, capabilities available within actual implementations, and capabilities required of prospective implementations. It also establishes precedents for using capability declarations in procurement, capability discovery, and conformance assessment.

These precedents are complementary. LOINC provides the model for establishing standardized identities and purpose-specific collections of concepts, while CapabilityStatement provides the model for distinguishing different kinds of capability declarations.

C3Atlas Profiles apply these established concepts to clinically meaningful computational capabilities.

## 3. Types of C3Atlas Profiles

Four types of C3Atlas Profiles are envisioned:

| Profile type | Description | Illustrative application |
|---|---|---|
| **Product Profile** | Computational capabilities supported by a technology product or service. | A vendor's declaration of the clinical computational capabilities its product provides. |
| **Availability Profile** | Computational capabilities available within an actual clinical or computational environment. | An inventory of computational capabilities available to practitioners in a hospital. |
| **Requirements Profile** | Computational capabilities recommended, desired, or required within a specified context. | A professional association's minimum computational capability requirements for a clinical specialty. |
| **Utilization Profile** | Computational capabilities actually exercised within a specified context and period. | A record of the kinds of computational capabilities exercised in caring for a defined patient population. |

The first three parallel established distinctions in healthcare interoperability standards. Utilization Profiles extend these distinctions to the empirical study and documentation of clinical computational activity.

These profile types distinguish what a product supports, what is available in practice, what should be available, and what is actually utilized. These are separate determinations and should remain distinguishable.

## 4. Value to computational agents

As computational agents assume greater responsibilities in healthcare, they will need to establish what clinically meaningful computations are possible within their operational environments.

Knowing that a system can execute computable biomedical knowledge is not equivalent to knowing what that system can compute clinically.

C3Atlas Profiles can help make the clinical computational capabilities accessible to computational agents explicit.

Consistent with the C3Atlas computational capability identity position, clinical computational capabilities are distinguished according to the semantics of their inputs and results, independently of the computational methods employed.

Computational agents can therefore use C3Atlas Profiles in conjunction with Computational Input Specifications and Computational Result Specifications to investigate both what capabilities are available and what capabilities can be exercised given the kinds of information available to them.

These are distinct determinations.

A clinical computational capability may be available within an operational environment but cannot be exercised in a particular circumstance because required input information is unavailable.

Conversely, all the information required to exercise a clinical computational capability may be available even though no implementation of that capability is accessible to the agent.

For example, an environment may support creatinine-based, cystatin C-based, and combined creatinine and cystatin C-based estimation of glomerular filtration rate (eGFR). However, the information available to a computational agent concerning an individual patient may permit only creatinine-based eGFR estimation.

The Availability Profile establishes the capabilities available within the environment. The Computational Input Specifications of those capabilities provide a basis for determining which can be exercised using available information.

The ability to exercise a computational capability does not establish the clinical appropriateness of exercising it.

Computational agents could use C3Atlas Profiles and associated Capability Records to:

- Discover available clinical computational capabilities.
- Align computational goals with available capabilities.
- Identify available capabilities that can be exercised given the kinds of input information already available.
- Identify additional kinds of information needed to exercise particular capabilities.
- Discover distinct capabilities that produce the same or closely related kinds of computational results.
- Identify environments, products, or services supporting particular computational goals.
- Distinguish gaps in computational capability availability from gaps in required input information.
- Compare available capabilities against established requirements.
- Account for the computational capabilities exercised in providing care.

Where computational dependencies exist, C3Atlas Graphs may provide additional information about capabilities that can produce required computational inputs.

Established biomedical terminology identifiers and semantic relationships may support comparisons between available information and computational input requirements, as well as discovery of capabilities producing semantically related computational results.

Such semantic comparisons do not, by themselves, establish the scientific suitability of available information for a particular computation or the clinical interchangeability of results produced by distinct capabilities.

This establishes a direct relationship between C3Atlas Profiles and prior work on Computable Knowledge Layers and Goal-Directed Intelligence Layers.

## 5. Professional and institutional applications

C3Atlas Profiles provide a foundation for recurring professional, organizational, and commercial activities.

- **Healthcare delivery organizations** can characterize their computational resources, identify gaps and redundancies, coordinate investments, specify procurement requirements, and monitor changes in computational support.
- **Professional associations** can establish recommended or minimum computational capability requirements for defined clinical practice environments.
- **Accreditation and quality assurance organizations** can develop methodologies for assessing whether specified computational capabilities are available and appropriately utilized.
- **Technology developers and vendors** can communicate product capabilities using common, vendor-independent identifiers and respond to standardized procurement requirements.
- **Practitioners** can better understand the computational support available to them and advocate for capabilities missing from their practice environments.
- **Patients and families** can better understand the computational support available in particular care environments and the kinds of computation informing their care.
- **Researchers and policymakers** can investigate variation in computational capability availability and utilization across organizations, populations, geographic regions, and time periods.

## 6. Profile comparison and scientific investigation

Common capability identifiers make C3Atlas Profiles amenable to systematic comparison and analysis.

| Profiles compared | Potential purpose |
|---|---|
| Requirements and Product | Support technology procurement and assessment of product functionality. |
| Product and Availability | Identify differences between supported and deployed capabilities. |
| Requirements and Availability | Identify gaps in computational support. |
| Availability and Utilization | Identify potentially underutilized capabilities. |
| Requirements and Utilization | Investigate whether recommended or required computational capabilities are exercised when appropriate. |
| Availability across environments | Investigate variation in computational support across practice environments. |
| Utilization across populations | Investigate variation in clinical computational activity across patient populations. |
| Profiles across time | Investigate computational capability growth, loss, displacement, and convergence. |

### Capability-level and semantic comparisons

The C3Atlas computational capability identity position establishes that distinct capabilities may produce the same or closely related kinds of computational results from meaningfully different kinds of input information.

Consequently, Profile comparisons can extend beyond comparisons of constituent capability identifiers to comparisons of the semantic characteristics of the computational inputs and results associated with those capabilities.

Three complementary forms of Profile comparison are envisioned.

| Form of comparison | Principal concern |
|---|---|
| **Capability-level comparison** | The extent to which Profiles contain the same clinical computational capabilities. |
| **Input-semantic comparison** | The extent to which capabilities in different Profiles require the same or closely related kinds of input information. |
| **Result-semantic comparison** | The extent to which capabilities in different Profiles can produce the same or closely related kinds of clinically meaningful information. |

Capability-level comparisons can be undertaken directly using C3Atlas identifiers.

Input-semantic and result-semantic comparisons require consideration of the Computational Input Specifications and Computational Result Specifications associated with those identifiers.

Established biomedical terminology identifiers and semantic relationships can support these additional forms of comparison.

### Illustrative example: eGFR estimation

Consider three hypothetical Product Profiles, each containing a different capability for estimating glomerular filtration rate.

| Product Profile | Computational inputs | Computational result |
|---|---|---|
| Product A | Age, sex, and serum creatinine | Body surface area-indexed eGFR |
| Product B | Age, sex, and serum cystatin C | Body surface area-indexed eGFR |
| Product C | Age, sex, and both serum creatinine and cystatin C | Body surface area-indexed eGFR |

The three products support distinct clinical computational capabilities.

A capability-level comparison would correctly establish that the three Profiles have no constituent capabilities in common in this example.

A result-semantic comparison would establish that all three products support the production of the same general kind of clinically meaningful information.

An input-semantic comparison would reveal both commonalities and meaningful differences in the information required to produce that information.

These comparisons provide complementary insights into the computational support offered by the three products.

Neither the commonality of computational result semantics nor the overlap in computational input requirements establishes clinical equivalence or interchangeability among the capabilities.

### Computational capability requirements and information requirements

An important distinction exists between requiring a particular clinical computational capability and requiring the availability of a particular kind of computationally produced information.

For example, a requirement for creatinine-based eGFR estimation specifies a particular clinical computational capability.

A requirement for the availability of an eGFR result specifies a kind of clinical information that may potentially be produced by several distinct computational capabilities.

C3Atlas Requirements Profiles specify collections of clinical computational capabilities using C3Atlas identifiers.

An information requirement is not itself a computational capability and should not be represented as though it were one.

However, the semantic characterization of computational results can support investigations of the extent to which capabilities represented in a Profile address specified clinical information requirements.

Whether particular computational capabilities adequately address those requirements remains a scientific and clinical determination.

Semantic commonality among computational results must not be interpreted as automatically establishing that one capability satisfies a requirement for another.

### Scientific investigation

Profile comparisons provide a foundation for developing measures of computational capability coverage, growth, loss, variation, and, in conjunction with appropriate clinical evidence and contextual information, clinical computational adequacy.

The additional ability to compare Profiles according to the semantic characteristics of their constituent capabilities' inputs and results creates opportunities to investigate:

- Variation in the kinds of clinical information that can be computationally produced across healthcare environments.
- Variation in the computational input information required to produce particular kinds of clinical information.
- The availability of multiple distinct capabilities producing the same or closely related kinds of computational results.
- The extent to which available computational capabilities can be exercised given the information routinely available within particular healthcare environments.
- Gaps in computational support attributable to unavailable capabilities, unavailable input information, or both.
- Differences between coverage of specified computational capability requirements and coverage of clinical information requirements.

These investigations may help distinguish differences in computational capability coverage from differences in the kinds of clinical information that can be computationally produced.

They also enable systematic investigation of unwarranted variation in computational capability availability and utilization as potential contributors to healthcare disparities.

Profile comparisons must account for differences in scope, completeness, provenance, and context. The absence of a capability from a profile does not necessarily establish its actual absence from the environment being characterized. Similarly, nonutilization does not necessarily establish inappropriate underutilization.

Semantic comparisons must additionally account for the precision and completeness of the underlying Computational Input Specifications, Computational Result Specifications, and associated terminology bindings.

Differences in the extent of curatorial development of Capability Records may affect the ability to discover semantic commonalities and differences.

Computational capability coverage, semantic coverage, the ability to exercise available capabilities, and clinical computational adequacy are related but distinct matters of investigation.

## 7. Profiles as information artifacts

C3Atlas Profiles should be independently identifiable, versioned, machine-processable information artifacts.

Their metadata should specify their purpose, subject, scope, provenance, stewardship, and extent of completeness. Profile membership should express the nature of the relationship between constituent computational capabilities and the entity or context being characterized.

Profiles reference existing C3Atlas capability identifiers rather than establishing new identities for their constituent capabilities.

A profile does not necessarily specify how its constituent capabilities should be combined or exercised. Computational workflows, orchestration, and functional composition remain distinct concerns.

C3Atlas Profiles are also distinct from the C3Atlas typology. The typology organizes computational capabilities according to their characteristics, whereas profiles characterize collections of capabilities associated with particular entities, contexts, or purposes.

Profile identity and meaning should remain independent of the particular technologies and standards used for their representation and exchange.

## 8. Distributed development and stewardship

C3Atlas provides the common reference terminology underlying profiles. Profile development, publication, maintenance, and stewardship can be undertaken independently by the organizations and communities that create and use them.

Healthcare organizations, professional associations, technology vendors, researchers, accreditation bodies, and developers of computational agents may establish profiles suited to their respective purposes.

C3Atlas need not assume responsibility for the content, authority, completeness, or continuing maintenance of independently developed profiles.

In particular, C3Atlas does not determine which computational capabilities professional associations should recommend, which capabilities healthcare organizations should provide, or which capabilities should be exercised in particular clinical circumstances.

This distributed approach also creates opportunities for stakeholders to contribute newly identified computational capabilities to C3Atlas as they develop their profiles.

## 9. Starting strategy

C3Atlas should initially prioritize demonstrating the utility of computational capability profiles using established terminology and interoperability mechanisms.

The history of efforts to standardize the electronic exchange of laboratory test compendia demonstrates that an established need for capability catalogs does not necessarily create sufficient demand for standardized exchange of those catalogs.

Additional specifications for profile representation, electronic exchange, automated comparison, and runtime discovery should therefore be guided by demonstrated operational demand, particularly in emerging clinical agentic computing environments.

The initial development of C3Atlas Profiles should not require the introduction of new representation or exchange standards. Existing mechanisms should be leveraged wherever appropriate.

Technical approaches to representing and exchanging C3Atlas Profiles using established interoperability standards are addressed separately in *C3Atlas and HL7 FHIR: Starting Architectural Position*.

## 10. Overall significance

C3Atlas standardizes the identities of individual clinical computational capabilities. C3Atlas Profiles enable collections of those capabilities to be systematically described, declared, compared, and assessed.

Profiles extend the utility of C3Atlas from identifying individual computational capabilities to characterizing the computational capacity and activity of healthcare environments.

Together, C3Atlas and C3Atlas Profiles provide a foundation for advancing clinical computational transparency, adequacy, equity, and innovation, while supporting the systematic discovery and utilization of clinical computational capabilities by computational agents, organizations, and people.

**C3Atlas makes what can be computed in healthcare systematically identifiable. C3Atlas Profiles make what particular environments support, require, and utilize systematically accountable.**