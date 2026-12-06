# C3Atlas: Starting Inclusion Policy

## Scope of inclusion

C3Atlas represents clinically relevant computational capabilities for which credible evidence of actual computational realization exists. It does not include capabilities that are merely theoretical, speculative, or proposed.

C3Atlas seeks to represent the breadth of realized clinical computational capabilities, including those currently available, those emerging from research and development, and those whose potential remains unrealized because of technological, institutional, or economic barriers to their sustained availability.

## Foundational principles

The C3Atlas inclusion policy rests on three complementary principles grounded in established concepts concerning information content, meaning, and value.

**Significance principle.** The significance of a clinical computational capability derives from the potential informational value of its computational results in clinical work or clinically oriented research.

**Granularity principle.** The justification for distinguishing clinical computational capabilities derives primarily from meaningful differences in the semantic content or nature of the potential informational contribution of their computational results.

**Method neutrality principle.** The identity of a clinical computational capability is independent of the relative scientific merit, validation history, and performance of competing methods for realizing it, insofar as those methods produce the same kind of clinically meaningful information.

Together, these principles establish an information-centered approach to identifying and distinguishing clinical computational capabilities while maintaining a separation between terminology development and computational method evaluation.

## Inclusion criteria

To qualify for inclusion in C3Atlas, a clinical computational capability must satisfy the following criteria:

1. **Realization.** The capability has been computationally realized and demonstrated to produce computational results.

2. **Clinical relevance.** The capability has an identifiable purpose in clinical work or clinically oriented research.

3. **Knowledge basis.** There is an identifiable scientific, mathematical, logical, technical, or empirical basis for producing and interpreting its computational results.

4. **Definitional sufficiency.** Sufficient information exists to establish what is computed, the nature and meaning of computational results, and the distinct identity of the capability.

5. **Significance.** The computational results the capability can produce have credible potential to meaningfully inform clinical work or clinically oriented research.

6. **Distinctness.** The capability produces kinds of computational results that differ meaningfully in their semantic content or nature of their potential informational contribution from those of capabilities already represented in C3Atlas.

All six criteria must be satisfied before a C3Atlas code is assigned and a Basic Capability Record is published. More extensive specification and documentation are not prerequisites for inclusion.

## Establishing significance

Computational results are information artifacts. Their potential value may arise from making clinically relevant information explicit, reducing uncertainty, improving understanding, supporting judgments and decisions, or otherwise contributing to clinical work or clinically oriented research.

To establish that the significance threshold has been met, curators should document:

- **Information content:** What information can the computational capability produce?
- **Knowledge basis:** What provides a credible basis for producing and interpreting that information?
- **Potential informational value:** How could that information meaningfully inform clinical work or clinically oriented research?

These determinations draw on established concepts of information content, semantic relevance, epistemic justification, information utility, and the value of information. Formal quantification of information value is not required.

Significance is determined by the potential informational value of computational results rather than the technological sophistication, commercial success, or prevalence of use of particular computational implementations.

## Establishing distinctness and granularity

Distinct C3Atlas identifiers are warranted when the kinds of computational results produced by computational capabilities differ meaningfully in their semantic content or in the nature of their potential informational contribution to clinical work or clinically oriented research.

To establish that the granularity threshold has been met, curators should consider:

- Whether the computational results convey meaningfully different information.
- Whether one kind of result contains potentially valuable information absent from another.
- Whether the results serve meaningfully different informational purposes.
- Whether substituting one kind of result for another would entail a meaningful loss of information relevant to clinical work or clinically oriented research.

These determinations concern kinds of computational results rather than individual result values.

Differences in computational methods, implementations, predictive accuracy, reliability, extent of scientific validation, or comparative performance do not, by themselves, warrant distinct C3Atlas identifiers.

The C3Atlas typology facilitates the organization and discovery of large numbers of computational capabilities. The granularity threshold is therefore not intended to restrict the number of capabilities represented, but to ensure that distinctions between them are meaningful.

## Method neutrality and scientific evaluation

C3Atlas distinguishes the nature of an informational contribution from its quality. Different computational methods may produce the same kind of information while differing substantially in how accurately, reliably, or effectively they do so.

C3Atlas may identify and reference known computational methods, their knowledge bases, and associated scientific evidence without adjudicating their relative merits.

Comparative evaluation and selection of computational methods remain principally the responsibility of researchers, professional associations, regulatory bodies, healthcare organizations, practitioners, and others responsible for technology adoption and clinical use.

Maintaining this separation promotes stable capability identities, limits curatorial burden, and preserves the value of C3Atlas despite continuing changes in scientific evidence, computational methods, and professional preferences.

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

A single scientific publication or other source of documentation may provide sufficient evidence. Conversely, the existence of a publication, preprint, or working implementation does not by itself establish that all inclusion criteria have been satisfied.

Neither current clinical use, commercial availability, widespread adoption, independent replication, multiple peer-reviewed publications, nor demonstrated clinical effectiveness is universally required for inclusion.

## Two levels of curatorial development

**C3Atlas pursues breadth of coverage through Basic Capability Records and selective depth of coverage through Refined Capability Records.**

The two levels reflect the extent of curatorial development, not different standards for inclusion.

### Stage 1: Basic Capability Record

A Basic Capability Record is a public C3Atlas record containing the minimum curated information necessary to establish the existence, significance, and distinct identity of a clinical computational capability.

Minimum information should include:

| Record element | Required information |
|---|---|
| Capability name | A sufficiently specific name identifying what can be computed. |
| Capability definition | A concise description of what is computed. |
| Computational result | A description of the nature and meaning of the information produced. |
| Evidence of realization | One or more credible sources documenting actual computational realization. |
| Knowledge basis | An initial identification of the underlying scientific or technical knowledge. |
| Potential informational value | A brief account of how the information produced could meaningfully inform clinical work or clinically oriented research. |
| Typological classification | Assignment to one or more applicable C3Atlas categories. |
| Capability identifier | A unique C3Atlas code assigned upon satisfaction of the inclusion criteria. |
| Curatorial level | Designation as Basic. |

Basic curation includes assessing the inclusion criteria and checking for duplicate or semantically equivalent capability records.

It does not require comprehensive literature review, exhaustive identification of clinical purposes, detailed specification of inputs and results, enumeration of competing methods, or comparative scientific evaluation.

Basic Capability Records are independently useful terminology records. They are not provisional records awaiting mandatory further curation.

### Stage 2: Refined Capability Record

A Refined Capability Record is a public C3Atlas record that has undergone additional, focused curation to more comprehensively characterize a clinical computational capability.

Refinement may include:

| Curatorial area | Additional information |
|---|---|
| Capability definition | Greater precision and clarity concerning what is computed. |
| Purposes | Identification and characterization of clinical and research purposes. |
| Knowledge basis | More extensive documentation of underlying scientific knowledge, evidence, mathematical relationships, guidelines, and standards. |
| Computational inputs | Specification of required inputs, their semantics, and relevant constraints. |
| Computational results | Structured specification of the meaning, form, and characteristics of possible results. |
| Applicability | Relevant populations, circumstances, assumptions, and limitations. |
| Terminology bindings | References to applicable terminology and representation standards. |
| Capability relationships | Identification of related, constituent, dependent, or complementary computational capabilities. |
| Known computational methods | References to methods and associated scientific evidence, without comparative evaluation. |

Refinement enriches the existing record while retaining its C3Atlas identifier. Refined records remain subject to versioning and subsequent curatorial development.

### Selective curatorial investment

Not every Basic Capability Record is expected to become a Refined Capability Record. Many records may remain Basic indefinitely.

Priorities for refinement may reflect clinical importance, extent of use, demand from computational agents and other C3Atlas users, professional and institutional needs, patient safety, healthcare equity, and opportunities for renewed clinical computational innovation.

The designation of a record as Basic or Refined reflects the extent of its curatorial development. It does not indicate the clinical importance, scientific validity, or utility of the capability represented.

Both curatorial levels may benefit from AI-assisted discovery, information extraction, semantic comparison, and record development, with appropriate human oversight of inclusion and identity determinations.

## Candidate computational capabilities

Computational capabilities for which supporting evidence is insufficient to establish inclusion may be maintained in a C3Atlas Candidate Register pending further investigation.

Candidate records must be clearly distinguishable from published Basic and Refined Capability Records. A permanent C3Atlas capability identifier is not assigned until the inclusion criteria have been satisfied.

| Record category | Inclusion established | C3Atlas capability code |
|---|---|---|
| Candidate | No | Not assigned |
| Basic | Yes | Assigned |
| Refined | Yes | Retained |

Candidate status concerns eligibility for inclusion, whereas Basic and Refined concern the extent of curatorial development following inclusion.

## Meaning and limitations of inclusion

Inclusion in C3Atlas establishes the documented existence, distinct identity, and credible potential informational value of a clinical computational capability.

Neither inclusion nor refinement constitutes an endorsement of the scientific validity, clinical effectiveness, safety, or appropriateness of particular computational methods or implementations. Nor does either establish that a computational implementation is currently available.

Available evidence, implementation availability, and curatorial level may be separately documented without making these characteristics constitutive of capability identity.

This distinction is particularly important for computational agents using C3Atlas. Inclusion must not be interpreted as authorization or a recommendation to exercise a computational capability in clinical practice.

## Foundational inclusion position

**C3Atlas is an atlas of realized clinical computational possibilities with credible potential informational value. It identifies and distinguishes computational capabilities primarily on the basis of the information they can produce, independently of the relative merits of competing methods and implementations.**

**The extent to which a clinical computational capability warrants representation in C3Atlas is independent of the extent to which resources are available to comprehensively describe it.**