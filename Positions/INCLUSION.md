# C3Atlas: Starting Inclusion Policy

## Scope of inclusion

C3Atlas represents clinically relevant computational capabilities for which credible evidence of actual computational realization exists. It does not include capabilities that are merely theoretical, speculative, or proposed.

C3Atlas seeks to represent the breadth of realized clinical computational capabilities, including those currently available, those emerging from research and development, and those whose potential remains unrealized because of technological, institutional, or economic barriers to their sustained availability.

Consistent with *C3Atlas: Computational Capability Identity — Starting Position*, a clinical computational capability is the ability to computationally produce a specified kind or collection of kinds of clinically meaningful information from specified kinds of input information, irrespective of the computational method employed.

**C3Atlas identifies what can be computed from what, independently of how.**

## Foundational principles

The C3Atlas inclusion policy rests on four complementary principles governing the identification, differentiation, and semantic characterization of clinical computational capabilities.

**Significance principle.** The significance of a clinical computational capability derives from the potential informational value of its computational results in clinical work or clinically oriented research.

**Granularity principle.** The justification for distinguishing clinical computational capabilities derives from meaningful differences in the semantic characteristics of their computational inputs, their computational results, or both.

**Method neutrality principle.** The identity of a clinical computational capability is independent of the methods by which its specified computational inputs are transformed into its specified computational results.

**Semantic reuse principle.** C3Atlas should leverage established terminology identifiers and semantic relationships to characterize computational inputs and results, including establishing semantic commonalities among the inputs and results of distinct clinical computational capabilities.

Together, these principles establish an information-centered approach to capability inclusion and differentiation while maintaining a separation between terminology development and computational method evaluation.

## Inclusion criteria

To qualify for inclusion in C3Atlas, a clinical computational capability must satisfy the following five criteria:

1. **Realization.** Credible evidence establishes that the capability has been computationally realized, producing specified kinds of computational results from specified kinds of input information.

2. **Clinical relevance.** The capability has an identifiable purpose in clinical work or clinically oriented research.

3. **Definitional sufficiency.** Sufficient information exists to establish the essential semantic characteristics of the computational inputs and results and thereby establish the distinct identity of the capability.

4. **Significance.** The computational results the capability can produce have credible potential to meaningfully inform clinical work or clinically oriented research.

5. **Distinctness.** The capability is distinguishable from capabilities already represented in C3Atlas on the basis of meaningful semantic differences in its computational inputs, its computational results, or both.

All five criteria must be satisfied before a permanent C3Atlas capability identifier is assigned and a Basic Capability Record is published.

Documentation of the scientific, mathematical, logical, technical, or empirical knowledge basis for producing and interpreting computational results is not a prerequisite for inclusion.

Comprehensive technical specifications, exhaustive terminology bindings, and extensive documentation are not prerequisites for inclusion.

## Establishing significance

Computational results are information artifacts. Their potential value may arise from making clinically relevant information explicit, reducing uncertainty, improving understanding, supporting judgments and decisions, or otherwise contributing to clinical work or clinically oriented research.

To establish that the significance threshold has been met, curators should document:

- **Information content:** What information can the computational capability produce?
- **Potential informational value:** How could that information meaningfully inform clinical work or clinically oriented research?

These determinations draw on established concepts of information content, semantic relevance, information utility, and the value of information. Formal quantification of information value is not required.

Documentation of the knowledge basis may contribute to establishing significance but is not universally required to do so.

Significance is determined by the potential informational value of computational results rather than the technological sophistication, commercial success, or prevalence of use of particular computational implementations.

Distinct capabilities may derive their significance from producing the same kind of clinically meaningful information from different kinds of input information.

A capability need not produce a previously unrepresented kind of computational result to warrant inclusion.

## Establishing distinctness and granularity

C3Atlas distinguishes clinical computational capabilities according to the semantics of their inputs and results, independently of the computational methods employed.

Distinct C3Atlas identifiers are warranted when meaningful semantic differences in computational inputs, computational results, or both establish distinct informational transformations.

To determine whether the distinctness and granularity criteria have been satisfied, curators should consider:

- Whether the capabilities require meaningfully different kinds of input information.
- Whether the capabilities produce meaningfully different kinds of computational results.
- Whether one capability can produce a kind of clinically meaningful information from kinds of input information from which another capability cannot produce it.
- Whether differences in input or result requirements are consequential to understanding what information can be computed from available information.
- Whether apparent differences arise solely from computational methods, technical representations, software interfaces, or other implementation characteristics.

These determinations concern kinds of computational inputs and results rather than individual input or result values.

### Illustrative example

The estimation of glomerular filtration rate (eGFR) illustrates how distinct computational capabilities may produce the same general kind of computational result.

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | Body surface area-indexed eGFR | Capability A |
| Age, sex, and serum cystatin C | Body surface area-indexed eGFR | Capability B |
| Age, sex, and both serum creatinine and cystatin C | Body surface area-indexed eGFR | Capability C |

These capabilities are distinguishable because they enable the production of clinically meaningful information from meaningfully different kinds of input information.

Conversely, different equations that estimate GFR from semantically equivalent kinds of input information do not warrant distinct capability identifiers solely because their mathematical formulations differ.

### Semantic rather than technical differentiation

Differences in data serialization, programming languages, equivalent units of measure, software interfaces, and input ordering do not, by themselves, warrant distinct capability identifiers.

Similarly, differences in predictive accuracy, reliability, extent of scientific validation, or comparative performance do not, by themselves, warrant distinct capability identifiers.

The treatment of required, optional, conditional, alternative, and semantically derivable inputs remains an important subject for further investigation and curatorial guidance.

The C3Atlas typology facilitates the organization and discovery of large numbers of clinical computational capabilities. The granularity threshold is therefore not intended to restrict the number of capabilities represented, but to ensure that distinctions between them are meaningful.

## Semantic reuse and recognition of commonalities

The differentiation of clinical computational capabilities should be complemented by recognition of semantic commonalities among them.

Distinct capabilities may produce the same or closely related kinds of computational results, require common kinds of input information, or concern the same clinical entities or phenomena.

Where appropriate, curators should reuse established biomedical terminologies, including LOINC, SNOMED CT, RxNorm, and associated standards and semantic relationships, to characterize computational inputs and results.

External terminology references can support:

- Consistent specification of computational inputs and results.
- Identification of capabilities with common or related input requirements.
- Identification of capabilities producing common or related kinds of results.
- Assessment of semantic distinctness.
- Detection of potentially duplicate Capability Records.
- Capability discovery and comparison.

Different external terminology identifiers do not necessarily establish distinct C3Atlas capability identities. Conversely, shared external terminology identifiers do not necessarily establish identical capability identities.

Method-specific terminology codes may be applicable to particular realizations of a method-neutral C3Atlas capability without being applicable to all its realizations.

Curators should distinguish exact semantic correspondence from broader, narrower, and other forms of semantic relatedness when establishing external terminology bindings.

Semantic commonality among computational results does not establish their scientific or clinical interchangeability.

The availability of suitable external terminology identifiers is not a prerequisite for capability inclusion. Semantic characterization sufficient to establish capability identity is required, even when suitable external terminology identifiers are unavailable.

## Method neutrality and scientific evaluation

C3Atlas distinguishes the nature of an informational transformation from the quality of its computational realization.

Different computational methods may operate upon semantically equivalent kinds of input information and produce semantically equivalent kinds of computational results while differing substantially in their scientific foundations, mathematical formulations, validation histories, accuracy, reliability, and performance.

C3Atlas intentionally treats the computational method as a methodological black box for purposes of establishing capability identity.

| Aspect of clinical computation | Treatment in C3Atlas |
|---|---|
| Semantics of computational inputs | Constitutive of capability identity |
| Semantics of computational results | Constitutive of capability identity |
| Computational method | Not constitutive of capability identity |

Methods may be publicly described or proprietary.

C3Atlas may identify and reference known computational methods, their knowledge bases, and associated scientific evidence without adjudicating their relative merits.

Method neutrality does not imply scientific equivalence, clinical equivalence, or interchangeability among computational methods.

Comparative evaluation and selection of computational methods remain principally the responsibility of researchers, professional associations, regulatory bodies, healthcare organizations, practitioners, and others responsible for technology adoption and clinical use.

Maintaining this separation promotes stable capability identities, limits curatorial burden, protects proprietary computational methods, and preserves the value of C3Atlas despite continuing changes in scientific evidence, computational methods, and professional preferences.

## Evidence supporting inclusion

Evidence supporting inclusion may arise from:

- Current or historical clinical deployment.
- Commercial products, medical devices, or computational services.
- Scientific publications and documented research findings.
- Independent investigation, validation, or replication.
- Clinical evaluation and demonstration projects.
- Professional guidelines, recommendations, and standards.
- Historical documentation of clinical computational innovation.

The sufficiency of evidence is determined by its ability to substantiate the inclusion criteria rather than by prescribed numbers of publications, implementations, or independent investigations.

Evidence of actual computational realization must establish that the specified kinds of computational results can be produced from the specified kinds of input information.

The existence of a computational result, without sufficient information concerning the kinds of inputs from which it was produced, may be insufficient to establish a distinct capability identity.

Establishing actual computational realization does not necessarily require access to executable source code, proprietary algorithms, model parameters, or internal methodological specifications.

Credible documentation or demonstration of the specified informational transformation may establish realization, subject to the other inclusion criteria.

A single scientific publication or other source of documentation may provide sufficient evidence. Conversely, the existence of a publication, preprint, product description, or working implementation does not by itself establish that all inclusion criteria have been satisfied.

Neither current clinical use, commercial availability, widespread adoption, independent replication, multiple peer-reviewed publications, nor demonstrated clinical effectiveness is universally required for inclusion.

## Two levels of curatorial development

**C3Atlas pursues breadth of coverage through Basic Capability Records and selective depth of coverage through Refined Capability Records.**

The two levels reflect the extent of curatorial development, not different standards for inclusion.

Both Basic and Refined Capability Records represent clinical computational capabilities with established identities grounded in the semantics of their computational inputs and results.

### Stage 1: Basic Capability Record

A Basic Capability Record is a public C3Atlas record containing the minimum curated information necessary to establish the existence, significance, and distinct identity of a clinical computational capability.

Minimum information should include:

| Record element | Required information |
|---|---|
| Capability name | A sufficiently specific name identifying the clinical computational capability. |
| Capability definition | A concise description of the informational transformation the capability makes possible. |
| Computational inputs | A description of the kinds of input information sufficient to establish the distinct identity of the capability. |
| Computational results | A description of the nature and meaning of the kinds of information produced, sufficient to establish the distinct identity of the capability. |
| Evidence of realization | One or more credible sources documenting actual computational realization of the specified informational transformation. |
| Potential informational value | A brief account of how the information produced could meaningfully inform clinical work or clinically oriented research. |
| Typological classification | Assignment to one or more applicable C3Atlas categories. |
| Capability identifier | A unique C3Atlas code assigned upon satisfaction of all inclusion criteria. |
| Curatorial level | Designation as Basic. |

Basic curation includes assessing the inclusion criteria and checking for duplicate or semantically equivalent Capability Records.

The essential semantic characteristics of computational inputs and results must be established at the Basic level.

Established biomedical terminology identifiers should be incorporated where readily identifiable and appropriate.

**Documentation of the knowledge basis of a clinical computational capability is optional for Basic Capability Records.** When available, such documentation may be included and subsequently elaborated through record refinement. Its absence does not preclude inclusion in C3Atlas.

Basic curation does not require comprehensive literature review, exhaustive identification of clinical purposes, detailed technical specifications of inputs and results, exhaustive terminology bindings, enumeration of competing methods, or comparative scientific evaluation.

Basic Capability Records are independently useful terminology records. They are not provisional records awaiting mandatory further curation.

### Stage 2: Refined Capability Record

A Refined Capability Record is a public C3Atlas record that has undergone additional, focused curation to more comprehensively characterize a clinical computational capability.

Refinement may include:

| Curatorial area | Additional information |
|---|---|
| Capability definition | Greater precision and clarity concerning the specified informational transformation. |
| Purposes | Identification and characterization of clinical and research purposes. |
| Knowledge basis | Initial or more extensive documentation of underlying scientific knowledge, evidence, mathematical relationships, guidelines, and standards. |
| Computational inputs | More detailed specification of input semantics, requirements, constraints, representational characteristics, and relationships. |
| Computational results | More detailed structured specification of result semantics, form, characteristics, and possible values. |
| Applicability | Relevant populations, circumstances, assumptions, and limitations. |
| Terminology bindings | More comprehensive references to applicable terminology concepts, semantic relationships, and representation standards. |
| Capability relationships | Identification of semantically related, constituent, dependent, or complementary computational capabilities. |
| Known computational methods | References to methods and associated scientific evidence, without comparative evaluation. |

Refinement elaborates the established identity of a clinical computational capability rather than establishing that identity for the first time.

Refinement enriches the existing record while retaining its C3Atlas identifier, provided the identity-defining semantics of the computational inputs and results remain unchanged.

Refined records remain subject to versioning and subsequent curatorial development.

If further curation reveals that an existing Capability Record conflates distinct informational transformations, or that its identity-defining input or result semantics require substantive correction, the matter should be addressed through an explicit editorial determination rather than through routine refinement.

Procedures for concept correction, differentiation, deprecation, and replacement require separate editorial maintenance policies.

### Selective curatorial investment

Not every Basic Capability Record is expected to become a Refined Capability Record. Many records may remain Basic indefinitely.

Priorities for refinement may reflect clinical importance, extent of use, demand from computational agents and other C3Atlas users, professional and institutional needs, patient safety, healthcare equity, and opportunities for renewed clinical computational innovation.

The designation of a record as Basic or Refined reflects the extent of its curatorial development. It does not indicate the clinical importance, scientific validity, or utility of the capability represented.

Both curatorial levels may benefit from AI-assisted discovery, information extraction, semantic comparison, terminology binding, and record development, with appropriate human oversight of inclusion and identity determinations.

## Candidate computational capabilities

Computational capabilities for which supporting evidence is insufficient to establish inclusion may be maintained in a C3Atlas Candidate Register pending further investigation.

Candidate status may arise from uncertainty concerning:

- Actual computational realization.
- Clinical relevance or potential informational value.
- The essential semantic characteristics of computational inputs or results.
- Distinctness from previously identified capabilities.

Absence of knowledge-basis documentation does not, by itself, warrant Candidate status.

Candidate records must be clearly distinguishable from published Basic and Refined Capability Records.

A permanent C3Atlas capability identifier is not assigned until all inclusion criteria have been satisfied.

| Record category | Inclusion established | C3Atlas capability code |
|---|---|---|
| Candidate | No | Not assigned |
| Basic | Yes | Assigned |
| Refined | Yes | Retained |

Candidate status concerns eligibility for inclusion, whereas Basic and Refined concern the extent of curatorial development following inclusion.

## Meaning and limitations of inclusion

Inclusion in C3Atlas establishes the documented existence, distinct identity, and credible potential informational value of a clinical computational capability.

The identity of an included capability is grounded in the semantics of its computational inputs and results, independently of the computational methods through which it is realized.

Neither inclusion nor refinement constitutes an endorsement of the scientific validity, clinical effectiveness, safety, or appropriateness of particular computational methods or implementations. Nor does either establish that a computational implementation is currently available.

Available evidence, implementation availability, methodological characteristics, and curatorial level may be separately documented without making these characteristics constitutive of capability identity.

The identification of semantic commonalities among distinct capabilities does not establish that their computational results are interchangeable in clinical practice.

These distinctions are particularly important for computational agents using C3Atlas.

Inclusion must not be interpreted as authorization or a recommendation to exercise a computational capability in clinical practice.

C3Atlas remains neutral regarding the extent, timing, frequency, and circumstances of clinical computational activity.

## Foundational inclusion position

C3Atlas is an atlas of realized clinical computational possibilities with credible potential informational value.

C3Atlas distinguishes clinical computational capabilities according to meaningful semantic differences in their inputs, their results, or both, independently of the computational methods employed.

Established biomedical terminologies should be reused wherever appropriate to support capability differentiation and recognition of semantic commonalities.

The inclusion policy establishes eligibility for representation in C3Atlas without requiring exhaustive characterization or comparative evaluation of computational methods.

**The extent to which a clinical computational capability warrants representation in C3Atlas is independent of the extent to which resources are available to comprehensively describe it.**

**C3Atlas identifies what can be computed from what, independently of how.**
