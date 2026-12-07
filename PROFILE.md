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

Computational agents could use C3Atlas Profiles to:

- Discover available clinical computational capabilities.
- Align computational goals with available capabilities.
- Identify environments, products, or services supporting particular computational goals.
- Recognize gaps in computational support.
- Compare available capabilities against established requirements.
- Account for the computational capabilities exercised in providing care.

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

Such comparisons provide a foundation for developing measures of computational capability coverage, growth, loss, variation, and, in conjunction with appropriate clinical evidence and contextual information, clinical computational adequacy.

They also enable systematic investigation of unwarranted variation in computational capability availability and utilization as potential contributors to healthcare disparities.

Profile comparisons must account for differences in scope, completeness, provenance, and context. The absence of a capability from a profile does not necessarily establish its actual absence from the environment being characterized. Similarly, nonutilization does not necessarily establish inappropriate underutilization.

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
