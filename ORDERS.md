# C3Atlas: Orders of Clinical Computation — Starting Position

## 1. Foundational concept

Clinical computational capabilities produce many different kinds of clinically meaningful information. Among these are capabilities whose computational results concern other clinical computational capabilities, including their relevance, selection, prioritization, frequency of exercise, and adequacy.

The emergence of such capabilities suggests that clinical computational capabilities may be distinguishable not only according to the nature of the information they produce, but also according to the order of computation they represent.

C3Atlas should accommodate capabilities that produce information about clinical entities and phenomena alongside capabilities that produce information about clinical computation itself.

## 2. Orders of clinical computation

The order of a clinical computational capability is principally determined by the subject matter of its computational results, rather than the methods, complexity, or computational dependencies associated with its realization.

Three orders of clinical computation are initially distinguishable.

| Order | Principal subject matter of computational results |
|---|---|
| **First-order clinical computation** | Clinical entities, phenomena, circumstances, and activities. |
| **Second-order clinical computation** | First-order clinical computational capabilities and their exercise. |
| **Third-order clinical computation** | Second-order clinical computational capabilities and their exercise. |

Higher orders of clinical computation are conceivable. No fixed upper limit is presumed.

These distinctions constitute a proposed starting framework for investigating the nature and significance of different orders of clinical computation.

## 3. First-order clinical computational capabilities

First-order clinical computational capabilities produce information directly concerning patients, populations, diseases, therapies, healthcare processes, or other clinically relevant entities and phenomena.

Examples include capabilities for:

- Estimating a patient's risk of experiencing a clinical event.
- Classifying a patient's disease status.
- Predicting a patient's response to therapy.
- Recommending a medication regimen.
- Estimating the benefits and harms of alternative interventions.
- Measuring the quality of care provided to a patient population.

The defining characteristic of first-order clinical computation is that its results concern clinical subject matter rather than clinical computational capabilities themselves.

First-order capabilities are expected to constitute much of the initial content of C3Atlas, although their eventual proportion relative to higher-order capabilities remains an empirical matter.

## 4. Second-order clinical computational capabilities

Second-order clinical computational capabilities produce information concerning first-order clinical computational capabilities.

Their results may characterize the relevance, applicability, priority, selection, recommended frequency of exercise, or adequacy of first-order clinical computational capabilities within specified contexts.

Examples include capabilities for:

- Identifying computational capabilities relevant to an individual patient.
- Determining which computational capabilities should be exercised in support of a clinical task.
- Prioritizing clinical computational capabilities according to patient circumstances.
- Recommending when particular computational capabilities should be exercised.
- Assessing the adequacy of the clinical computational capabilities available within a practice environment.
- Identifying gaps in the computational support provided to particular patients or populations.

Second-order clinical computational capabilities can produce computational results that inform the subsequent exercise of first-order capabilities.

Their results need not contain the results of exercising those first-order capabilities. Instead, they may identify what should be computed, when, under what circumstances, and with what priority.

## 5. An illustrative second-order computational capability

Consider a computational capability that accepts the entirety of an individual patient's available electronic health record as a computational input and produces a prioritized list of clinical computational capabilities relevant to that patient.

C3Atlas provides the reference information space from which the computational capabilities represented in the result are selected.

| Capability characteristic | Illustrative specification |
|---|---|
| **Capability name** | Patient-specific clinical computational capability recommendation. |
| **Definition** | Identification and recommendation of clinical computational capabilities relevant to an individual patient, potentially including their relative priorities and recommended frequencies or conditions of exercise. |
| **Patient-specific input** | The available longitudinal electronic health record of an individual patient. |
| **Reference information space** | C3Atlas clinical computational capabilities. |
| **Additional knowledge basis** | Clinical knowledge concerning the relevance, applicability, and potential value of exercising clinical computational capabilities in particular patient circumstances. |
| **Computational result** | A structured collection of C3Atlas capability identifiers with associated patient-specific recommendations. |
| **Primary typological classification** | Recommendation. |
| **Order of clinical computation** | Second-order. |

The computational result might include the following information for each recommended capability:

- C3Atlas capability identifier.
- Patient-specific rationale for exercising the capability.
- Relative priority.
- Recommended frequency of exercise.
- Clinical circumstances or events warranting exercise.
- Temporal validity of the recommendation.

This example illustrates how C3Atlas identifiers can themselves become constituents of computational results.

C3Atlas provides the reference information space over which such computation can operate. Additional clinical knowledge and computational methods are necessary to generate scientifically and clinically appropriate recommendations.

## 6. Third-order clinical computational capabilities

Third-order clinical computational capabilities produce information concerning second-order clinical computational capabilities.

As multiple second-order capabilities emerge, there may be a corresponding need to determine which of those capabilities are relevant, appropriate, or useful within particular contexts.

Examples include capabilities for:

- Identifying second-order clinical computational capabilities relevant to particular patients or populations.
- Recommending which capabilities for generating patient-specific computational recommendations should be exercised.
- Assessing the adequacy of second-order computational capabilities.
- Prioritizing second-order capabilities according to the needs of particular clinical environments.
- Recommending when and under what circumstances second-order capabilities should be exercised.

For example, several independently developed second-order capabilities might generate different kinds of patient-specific computational recommendations.

A third-order capability could produce recommendations concerning which of these second-order capabilities should be exercised for a particular patient, population, or clinical practice environment.

Third-order capabilities may therefore contribute to the systematic selection, assessment, and governance of the capabilities that themselves guide clinical computation.

## 7. Higher orders of clinical computation

The distinction among orders of clinical computation is potentially recursive.

An nth-order clinical computational capability may produce information concerning clinical computational capabilities of the preceding order.

However, higher orders should not be introduced into C3Atlas merely because they are logically conceivable.

As with all clinical computational capabilities, their formal inclusion requires credible evidence of actual computational realization, identifiable clinical relevance, definitional sufficiency, and credible potential informational value.

The existence, prevalence, utility, and significance of higher-order clinical computational capabilities remain open scientific matters.

Furthermore, some computational capabilities may produce results concerning capabilities of multiple orders. Such capabilities may not be adequately characterized by assignment to a single order.

The initial framework should therefore remain sufficiently flexible to accommodate mixed-order computational results and capabilities whose order cannot yet be determined unambiguously.

## 8. Computational order and the C3Atlas typology

Computational order should initially be investigated as an additional classification dimension rather than as a replacement for the existing C3Atlas typology.

The existing typology characterizes the nature of computational results. Computational order characterizes the relationship of those results to clinical computation itself.

| Clinical computational capability | Illustrative primary type | Order |
|---|---|---|
| Estimation of five-year stroke risk | Estimation | First |
| Recommendation of a medication regimen | Recommendation | First |
| Recommendation of patient-relevant clinical computational capabilities | Recommendation | Second |
| Ranking of clinical computational capabilities according to patient relevance | Ranking | Second |
| Assessment of computational capability coverage within a clinical environment | Assessment | Second, when concerning first-order capabilities |
| Recommendation of capabilities for generating patient-specific computational recommendations | Recommendation | Third |

Capabilities belonging to different orders may therefore share the same primary typological classification.

Computational order should not be treated as a proxy for computational sophistication, scientific merit, clinical importance, or informational value.

A higher-order capability is not inherently more valuable or more difficult to realize than a first-order capability.

## 9. Computational order and computational dependency

Computational order is distinct from computational dependency, as developed in *C3Atlas Graphs — Starting Position*.

A first-order clinical computational capability may depend upon numerous other first-order capabilities without thereby becoming a higher-order capability.

Conversely, a second-order clinical computational capability may be realized directly without requiring the results of exercising the first-order capabilities it considers.

| Concept | Defining concern |
|---|---|
| **Computational order** | What the computational results are about. |
| **Computational dependency** | Which previously or concurrently produced computational results are required as inputs. |
| **Computational complexity** | The computational resources, methods, or operations involved in producing results. |

These are distinct characteristics and should remain distinguishable within C3Atlas.

The existence of higher-order clinical computational capabilities does not necessarily imply extensive computational connectivity among clinical computational capabilities.

C3Atlas Graphs may remain highly sparse even if higher-order clinical computational capabilities become increasingly prevalent.

## 10. Computational order and implementation independence

The distinction between computational capabilities and computational implementations remains fundamental at all orders of clinical computation.

A capability that recommends which clinical computational capabilities should be exercised is distinct from one that recommends which particular implementations should be used to realize them.

Similarly, assessment of the adequacy of a collection of computational capabilities is distinct from assessment of the scientific validity, reliability, or performance of the implementations through which those capabilities are realized.

C3Atlas identifiers may be useful inputs to computational capabilities concerned with implementation selection or assessment. However, C3Atlas does not thereby assume responsibility for evaluating, selecting, recommending, maintaining, or operating those implementations.

Higher-order clinical computational capabilities remain subject to the same method neutrality and implementation independence principles as first-order capabilities.

## 11. Computational order and C3Atlas Profiles

Higher-order clinical computational capabilities introduce the possibility of computationally generated C3Atlas Profiles.

A second-order capability could produce a patient-specific Requirements Profile identifying computational capabilities recommended for exercise in relation to an individual patient.

Such a profile could change over time as the patient's circumstances, available clinical knowledge, and computational information needs change.

Other second-order capabilities could generate or assess Profiles concerning:

- Particular patient populations.
- Clinical specialties.
- Healthcare delivery organizations.
- Clinical practice environments.
- Technology products.
- Computational agents.

Higher-order capabilities could subsequently produce information concerning the selection, adequacy, comparison, or improvement of the capabilities used to generate such Profiles.

The emergence of computationally generated Profiles does not require the introduction of additional fundamental Profile types. Existing Profile types may accommodate such results, subject to appropriate specification of their purpose, provenance, temporal validity, and means of generation.

C3Atlas does not assume responsibility for the content, scientific validity, or clinical appropriateness of independently generated Profiles.

## 12. Computational order and C3Atlas Panels

C3Atlas Panels identify established collections of computational capabilities whose results are collectively needed to accomplish recurring tasks.

Higher-order capabilities could potentially produce information concerning:

- Which established Panels are relevant to particular patients or clinical tasks.
- Which Panels should be considered in particular clinical circumstances.
- Which computational results associated with a Panel remain unavailable.
- The adequacy of computational support for recurring tasks represented by Panels.

However, a computationally generated collection of capabilities does not automatically constitute a C3Atlas Panel.

Panel inclusion continues to require evidence that the associated task is actually and repeatedly undertaken in practice and that the constituent computational results are collectively needed for its accomplishment.

Higher-order computation may assist in identifying candidate Panels, but it does not eliminate the established requirements for Panel inclusion.

## 13. C3Atlas as a reference information space for computation

Higher-order clinical computational capabilities introduce an additional perspective on the role of C3Atlas.

C3Atlas can serve both as:

- A reference terminology identifying clinical computational capabilities.
- A reference information space over which clinical computational capabilities can operate.

In the first role, C3Atlas provides standardized identities for what can be computed.

In the second role, C3Atlas provides a structured body of reference information from which computational results concerning clinical computational capabilities can be generated.

The latter role may become increasingly significant as computational agents assume responsibilities for identifying, selecting, prioritizing, and scheduling clinical computational activities.

Higher-order capabilities may themselves be represented within C3Atlas, making them available for discovery and consideration by other higher-order capabilities.

This introduces the possibility of recursive uses of C3Atlas without requiring C3Atlas itself to perform any of the associated computations.

The completeness, precision, and curatorial quality of C3Atlas content may influence the results produced by capabilities that operate over it. Such capabilities should account for incomplete terminology coverage and differences in the extent of curatorial development of individual Capability Records.

## 14. Clinical significance and computational adequacy

The existence of higher-order clinical computational capabilities could broaden the study of clinical computational adequacy.

Computational adequacy may involve more than the availability of first-order capabilities. It may also involve the availability of suitable capabilities for determining which clinical computations are warranted, when they should be performed, and how their relative importance should be assessed.

For example, a healthcare environment might provide numerous first-order clinical computational capabilities without having effective means of identifying which of them are relevant to particular patients.

The existence of substantial computational capacity does not necessarily establish that the capacity is being appropriately utilized.

Second-order and potentially higher-order capabilities could contribute to addressing this distinction.

Their actual contribution to clinical computational adequacy, transparency, equity, and innovation remains to be established through scientific investigation.

## 15. Implications for computational agents

As computational agents become more capable of undertaking clinical and clinically oriented research activities, they may increasingly need to produce and consume information concerning clinical computation itself.

Higher-order clinical computational capabilities could assist agents in:

- Establishing what should be computed.
- Identifying patient-relevant computational capabilities.
- Prioritizing computational activities.
- Determining when computational results should be produced or updated.
- Assessing the adequacy of available computational support.
- Selecting capabilities that guide other computational activities.
- Accounting for computational activities undertaken in support of clinical work.

These possibilities establish a relationship between orders of clinical computation and prior work on goal-directed knowledge application and Goal-Directed Intelligence Layers.

Higher-order capabilities could contribute to identifying computational goals as well as supporting decisions about how those goals should be pursued.

C3Atlas supplies common identities and descriptions that can support these activities without itself undertaking computational planning, orchestration, execution, or clinical decision making.

## 16. Scientific significance

The recognition of different orders of clinical computation introduces several areas for scientific investigation.

These include:

- Establishing the existence and prevalence of second-order and higher-order clinical computational capabilities.
- Investigating the distribution of computational capabilities across different orders.
- Determining whether computational order provides a useful and reliable classification dimension.
- Investigating mixed-order computational capabilities.
- Assessing the extent to which higher-order capabilities can operate effectively over C3Atlas.
- Investigating the contribution of higher-order computation to clinical computational adequacy.
- Investigating whether agentic computing leads to increased development and utilization of higher-order capabilities.
- Examining the consequences of relying upon computationally generated recommendations concerning what should be computed.

The existence of useful higher-order clinical computational capabilities should not be presumed merely because such capabilities are conceivable.

Their scientific validity, operational feasibility, clinical utility, and potential consequences require empirical investigation.

## 17. Inclusion and curatorial implications

Higher-order clinical computational capabilities should be subject to the same foundational inclusion principles as other C3Atlas capabilities.

In particular:

- Actual computational realization must be documented.
- The capability must have an identifiable clinical or clinically oriented research purpose.
- Its computational results must have credible potential informational value.
- Its identity must be meaningfully distinct from those of previously included capabilities.
- Its identity must remain independent of particular computational implementations.

Where appropriate, computational order may be recorded as an additional characteristic of a Capability Record.

The initial classification framework should not impose substantial additional curatorial requirements before the utility of distinguishing computational orders has been demonstrated.

C3Atlas should not attempt to enumerate hypothetical higher-order capabilities or recursively generate terminology content in anticipation of capabilities that may eventually be realized.

## 18. Starting strategy

Initial work on orders of clinical computation should prioritize the following:

1. Identify documented examples of second-order clinical computational capabilities.
2. Investigate whether third-order and higher-order capabilities have already been computationally realized.
3. Develop representative Capability Records describing their inputs, results, purposes, and knowledge bases.
4. Assess the usefulness of computational order as an additional typological dimension.
5. Investigate the representation of mixed-order computational results.
6. Demonstrate how C3Atlas identifiers and collections of identifiers can serve as constituents of computational results.
7. Investigate the generation and use of patient-specific C3Atlas Profiles.
8. Study the relationship between higher-order clinical computation, agentic computing, and clinical computational adequacy.

Further conceptual and curatorial development should be guided by documented computational realization and demonstrated scientific or operational utility.

## 19. Foundational position

C3Atlas accommodates clinical computational capabilities that produce information about clinical entities and phenomena as well as capabilities that produce information about clinical computation itself.

The distinction among orders of clinical computation provides a potential means of characterizing this expanding landscape without conflating computational order with computational dependency, complexity, or implementation.

Higher-order clinical computational capabilities introduce the possibility that C3Atlas can serve not only as a reference terminology for identifying what can be computed, but also as a reference information space over which clinical computation can operate.

**C3Atlas identifies what can be computed in healthcare, including what can be computed about clinical computation itself.**