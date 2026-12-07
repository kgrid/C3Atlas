# C3Atlas: Computational Capability Identity — Starting Position

## 1. Foundational position

**C3Atlas identifies what can be computed from what, independently of how.**

C3Atlas distinguishes clinical computational capabilities according to the semantics of their inputs and results, independently of the computational methods employed.

This foundational architectural decision governs the identification, definition, differentiation, and curation of clinical computational capabilities.

C3Atlas identifies neither computational results in isolation nor the particular computational methods through which those results are produced. Rather, it identifies capabilities to computationally transform specified kinds of information into other specified kinds of information.

## 2. Definition of clinical computational capability

A **clinical computational capability** is the ability to computationally produce a specified kind or collection of kinds of clinically meaningful information from specified kinds of input information, irrespective of the computational method employed.

The semantic characteristics of both computational inputs and computational results are constitutive of capability identity.

Meaningful semantic differences in computational inputs, computational results, or both provide the basis for distinguishing clinical computational capabilities.

Consequently, distinct clinical computational capabilities may produce the same kind of computational result from meaningfully different kinds of input information.

## 3. Foundational principles

Four complementary principles govern the identification, differentiation, and semantic characterization of clinical computational capabilities.

**Significance principle.** The significance of a clinical computational capability derives from the potential informational value of its computational results in clinical work or clinically oriented research.

**Granularity principle.** The justification for distinguishing clinical computational capabilities derives from meaningful differences in the semantic characteristics of their computational inputs, their computational results, or both.

**Method neutrality principle.** The identity of a clinical computational capability is independent of the methods by which its specified computational inputs are transformed into its specified computational results.

**Semantic reuse principle.** C3Atlas should leverage established terminology identifiers and semantic relationships to characterize computational inputs and results, including establishing semantic commonalities among the inputs and results of distinct clinical computational capabilities.

The significance principle establishes the basis for considering a capability worthy of identification. The granularity and method neutrality principles establish the basis for distinguishing one capability from another. The semantic reuse principle supports the consistent characterization and comparison of capabilities.

## 4. The methodological black box

C3Atlas intentionally treats the computational method through which a capability is realized as a methodological black box for purposes of establishing capability identity.

Three aspects of clinical computation are thereby distinguished:

| Aspect | Treatment in C3Atlas |
|---|---|
| WHAT information goes in | Constitutive of capability identity. |
| WHAT information comes out | Constitutive of capability identity. |
| HOW inputs are converted into results | Not constitutive of capability identity. |

Multiple computational methods may realize the same clinical computational capability. These methods may differ substantially in their mathematical formulations, scientific foundations, validation histories, performance characteristics, and technical implementations.

Methods may be publicly described or proprietary.

C3Atlas need not distinguish among these methods when they operate upon semantically equivalent kinds of input information and produce semantically equivalent kinds of computational results.

Method neutrality does not imply scientific equivalence, clinical equivalence, or interchangeability among computational methods.

## 5. Illustrative example: estimated glomerular filtration rate

The estimation of glomerular filtration rate (eGFR) illustrates the implications of the input–result-centered conception of capability identity.

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | Body surface area-indexed eGFR | Capability A |
| Age, sex, and serum cystatin C | Body surface area-indexed eGFR | Capability B |
| Age, sex, and serum creatinine and cystatin C | Body surface area-indexed eGFR | Capability C |

Although these three capabilities produce the same general kind of computational result, they are distinguishable by the kinds of information from which that result can be produced.

A healthcare technology product may realize one of these capabilities without realizing the others.

A healthcare organization may possess the information and computational resources necessary to exercise one capability but not the others.

These are meaningful differences in computational capability that C3Atlas should be able to represent through distinct identifiers.

Conversely, different equations that estimate eGFR from semantically equivalent kinds of input information would not warrant distinct capability identifiers solely because their computational methods differ.

The three distinct capability identities do not preclude recognition of the substantial semantic commonality among their computational results.

## 6. Semantic commonality across distinct capabilities

Distinguishing clinical computational capabilities according to their input and result semantics creates a corresponding need to recognize semantic commonalities across distinct capabilities.

Two or more distinct computational capabilities may:

- Produce the same kind of computational result from different kinds of input information.
- Produce closely related kinds of computational results.
- Require some or all of the same kinds of input information.
- Concern the same clinical entities or phenomena.

C3Atlas should make such commonalities discoverable without conflating distinct capability identities.

The existence of semantic commonality among computational results does not, by itself, establish that those results are scientifically or clinically interchangeable.

For example, creatinine-based and cystatin C-based estimates of GFR concern the same underlying physiological quantity. Nevertheless, their numerical values, scientific properties, and clinical applicability may differ.

The identification of shared result semantics and the determination of clinical substitutability are separate matters.

C3Atlas principally addresses the former.

## 7. Reuse of established biomedical terminologies

C3Atlas should leverage established biomedical terminologies to characterize the semantics of computational inputs and results wherever suitable terminology concepts exist.

Potentially relevant terminology resources include:

| Terminology or resource | Potential contribution |
|---|---|
| LOINC | Identification of clinical observations and other kinds of clinical information. |
| LOINC Groups | Recognition of semantic commonalities among related observation concepts. |
| LOINC Parts | Identification of shared semantic characteristics of clinical information. |
| SNOMED CT | Identification of clinical entities, observable entities, findings, and semantic relationships. |
| RxNorm | Identification of medications represented in computational inputs and results. |
| UCUM | Standardized representation of units of measure. |

The appropriate use of these resources depends upon the nature of the computational inputs and results being characterized.

### The eGFR example

Existing LOINC codes distinguish eGFR observations produced using different estimating methods.

| C3Atlas capability | Example of an applicable LOINC result code |
|---|---|
| Creatinine-based eGFR estimation | 98979-8 |
| Cystatin C-based eGFR estimation | 50210-4 |
| Combined creatinine and cystatin C-based eGFR estimation | 98980-6 |

These LOINC codes are illustrative result representations associated with particular methods. They are not necessarily applicable to every realization of their corresponding method-neutral C3Atlas capabilities.

Existing LOINC Groups and Parts can also help characterize the semantic commonalities among these computational results.

For example, LOINC Group LG50986-5 brings together multiple observations concerning body surface area-indexed GFR, while LOINC Component Part LP69203-5 identifies glomerular filtration rate as their common clinical quantity of interest.

Such terminology relationships provide a means of recognizing shared result semantics across distinct C3Atlas capabilities.

However, a shared LOINC Part, Group membership, or common higher-level terminology concept does not necessarily establish complete semantic equivalence or clinical interchangeability.

C3Atlas should distinguish exact semantic correspondence from broader, narrower, and other forms of semantic relatedness when establishing external terminology bindings.

C3Atlas should not establish a separate terminology of computational result types where existing biomedical terminologies adequately serve the relevant identification and semantic characterization needs.

## 8. Semantic rather than technical differentiation

Differences in computational inputs and results should be evaluated principally according to their semantic characteristics rather than their technical representations.

Differences in data serialization, programming languages, software interfaces, input ordering, or equivalent units of measure do not, by themselves, warrant distinct capability identities.

The relevant consideration is whether differences in inputs or results constitute meaningfully different informational transformations.

External terminology identifiers can assist in establishing semantic similarities and differences. However, the existence of different external terminology codes does not necessarily establish the existence of distinct C3Atlas capabilities.

For example, method-specific LOINC codes may distinguish observations produced by different estimating equations. Such distinctions do not automatically warrant separate C3Atlas identifiers when the underlying computational inputs and results are semantically equivalent.

Conversely, the use of a common external terminology code to characterize the results of multiple capabilities does not establish that those capabilities are identical.

The appropriate granularity of computational input and result specifications remains an important subject for investigation and curatorial guidance.

## 9. Computational Input and Result Specifications

Computational Input Specifications and Computational Result Specifications are complementary foundations of C3Atlas capability identity.

| Specification | Foundational purpose |
|---|---|
| **Computational Input Specification (CIS)** | Establish the kinds of information from which a capability can produce its computational results. |
| **Computational Result Specification (CRS)** | Establish the kinds of information that a capability can computationally produce. |

Both specifications contribute to the identification and differentiation of clinical computational capabilities.

Where appropriate, both should incorporate references to established biomedical terminology concepts and relationships.

Such references can support:

- Consistent semantic characterization of inputs and results.
- Identification of capabilities with common or related input requirements.
- Identification of capabilities producing common or related kinds of results.
- Discovery of potential computational dependencies.
- Comparison of clinical computational capabilities.

Sufficient information about computational inputs and results must be established before a permanent C3Atlas capability identifier is assigned.

This requirement has direct implications for the Basic and Refined curatorial model.

**Basic Capability Records** must establish the essential semantic characteristics of computational inputs and results necessary to distinguish the capability.

**Refined Capability Records** may provide more detailed specifications of computational inputs and results, including their representational characteristics, constraints, applicability, terminology bindings, semantic relationships, and associated knowledge bases.

Comprehensive technical specifications and exhaustive external terminology bindings are not required for initial capability inclusion. Semantic specifications sufficient to establish distinct capability identity are required.

## 10. Evidence of computational realization

The methodological black box does not eliminate the requirement for credible evidence of actual computational realization.

C3Atlas identifies capabilities that have been computationally realized, rather than merely conceivable informational transformations.

However, establishing actual computational realization does not necessarily require access to executable source code, proprietary algorithms, model parameters, or internal methodological specifications.

Credible documentation or demonstration that specified kinds of computational results can be produced from specified kinds of input information may be sufficient to establish realization, subject to the other C3Atlas inclusion criteria.

C3Atlas may document known computational methods and reference relevant scientific or technical knowledge without making those methods constitutive of capability identity.

Inclusion in C3Atlas does not constitute validation or endorsement of any particular method.

## 11. Implications for identification and labeling

The input–result-centered conception of capability identity provides a foundation for identifying and labeling computational capabilities within existing healthcare technology products, services, and computable knowledge artifacts.

Technology developers can associate C3Atlas identifiers with supported clinical computational capabilities without necessarily disclosing proprietary computational methods.

This establishes an important distinction between computational capability transparency and methodological transparency.

**Computational capability transparency** concerns what information a product can compute from what other information.

**Methodological transparency** concerns how the product performs those computations.

C3Atlas is principally concerned with computational capability transparency.

This position is particularly important to the cultivation of purchaser demand for C3Atlas-coded computational capabilities in healthcare technology RFI and RFP activities.

Standardized capability disclosure should be achievable without requiring vendors to surrender proprietary intellectual property.

## 12. Implications for capability discovery and utilization

The identification of capabilities according to both their computational inputs and results enables several complementary forms of capability discovery.

People and computational agents may seek to:

- Identify capabilities that produce a specified kind of clinical information, irrespective of their input requirements.
- Identify capabilities that produce a specified kind of clinical information from particular kinds of input information.
- Identify capabilities that can produce clinically meaningful information from kinds of information already available.
- Identify capabilities that produce semantically related kinds of clinical information.
- Identify capabilities with common or related computational input requirements.

The reuse of established biomedical terminology concepts and relationships can substantially support these forms of discovery.

For example, an agent seeking capabilities that produce estimates of GFR could discover multiple distinct C3Atlas capabilities through their shared result semantics and subsequently distinguish among them according to their computational input requirements.

This is particularly important for computational agents and higher-order clinical computational capabilities.

C3Atlas can provide a reference information space for investigating the kinds of clinical information that are computable from the information available in a particular context.

Such discovery does not establish the clinical appropriateness of exercising a capability, the clinical interchangeability of results, or the scientific suitability of any particular implementation.

These determinations remain outside the authority of C3Atlas.

## 13. Matters requiring further investigation

The foundational decision concerning capability identity does not resolve all questions of terminology granularity and semantic specification.

Important matters for further investigation include:

- What constitutes a meaningfully different kind of computational input or result.
- The treatment of required, optional, conditional, and alternative computational inputs.
- The distinction between semantically equivalent inputs and distinct inputs from which equivalent information can be derived.
- The treatment of additional inputs that supplement or refine an existing informational transformation.
- The identification of capabilities accepting highly variable or open-ended collections of input information.
- The treatment of capabilities that produce multiple kinds of computational results.
- The organization of related capabilities that produce the same or closely related kinds of results from different kinds of inputs.
- The suitability and sufficiency of existing biomedical terminologies for specifying computational inputs and results.
- The representation of exact, broader, narrower, and other semantic relationships between computational inputs and results and established terminology concepts.
- The use of external terminology relationships to support capability discovery and comparison.

These are subordinate design and curatorial matters to be addressed within the established input–result-centered conception of capability identity.

Their resolution does not require reconsideration of the foundational decision.

## 14. Implications for existing C3Atlas positions

This foundational decision should inform revisions and further development of existing C3Atlas Starting Position documents, particularly those concerning:

- Capability inclusion and granularity.
- Computational Input Specifications.
- Computational Result Specifications.
- Basic and Refined curation.
- Computational capability identification and labeling.
- Profiles and Panels.
- Computational dependencies and C3Atlas Graphs.
- APIs and HL7 FHIR representations.
- Orders of clinical computation.
- The C3Atlas value proposition.

The semantic characteristics of computational inputs and results should be treated consistently as constitutive of capability identity across all C3Atlas information constructs and representations.

Established biomedical terminologies should be reused wherever appropriate to support the semantic characterization of capabilities and recognition of relationships among them.

## 15. Foundational position reaffirmed

C3Atlas is a universal reference terminology of clinical computational capabilities distinguished according to the informational transformations they make possible.

C3Atlas distinguishes clinical computational capabilities based on meaningful semantic differences in their inputs, their results, or both, independently of the computational methods employed.

Established biomedical terminologies can provide common semantic references for the computational inputs and results of distinct capabilities without conflating their capability identities.

This approach supports precise capability identification, independent utilization, computational capability transparency, protection of proprietary methods, and the discovery of computational possibilities.

**C3Atlas identifies what can be computed from what, independently of how.**