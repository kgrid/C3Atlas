# C3Atlas Panels — Starting Position

## 1. Foundational concept

Clinical practice and clinically oriented research involve recurring tasks whose accomplishment requires multiple kinds of computationally produced information. Recognizing and identifying established collections of computational capabilities associated with these tasks extends the utility of C3Atlas beyond the identification of individual capabilities.

A **C3Atlas Panel** is a standardized, independently identified collection of clinical computational capabilities whose results are collectively needed to accomplish a task repeatedly undertaken in clinical practice or clinically oriented research.

Each C3Atlas Panel has determinate membership. Those familiar with the associated task as it is undertaken in practice should be able to anticipate which computational capabilities are needed for its accomplishment.

C3Atlas Panels identify established collections of computational capabilities rather than abstract information requirements that may be satisfied through alternative capabilities.

Different established approaches to accomplishing the same task may warrant distinct Panels when they require meaningfully different collections of computational capabilities.

C3Atlas Panels recognize established patterns of computational activity arising from actual practice. They do not establish new task requirements or prescribe how clinical tasks should be accomplished.

## 2. Established precedent

C3Atlas Panels draw on the longstanding precedent of LOINC Panels, which provide standardized identities for established collections of laboratory tests, clinical observations, assessment items, and other clinically meaningful information.

LOINC establishes identities for both individual observations and recognized collections of observations. The identity of a Panel enables the collection to be requested, communicated, and referenced collectively without separately identifying each constituent on every occasion.

C3Atlas Panels extend this approach to established collections of clinical computational capabilities.

An important distinction is that C3Atlas Panels are organized around the computational capabilities needed to accomplish recurring clinical and clinically oriented research tasks.

## 3. Foundational principles

The C3Atlas approach to Panels rests on six complementary principles.

**Task realization principle.** The task associated with a C3Atlas Panel must be an actual task repeatedly undertaken in clinical practice or clinically oriented research, rather than a proposed, hypothetical, or anticipated task.

**Task-centered membership principle.** Membership in a C3Atlas Panel derives from the computational capabilities whose results are needed to accomplish the associated task as it is undertaken in practice.

**Determinate membership principle.** The constituent clinical computational capabilities of a C3Atlas Panel must be unambiguously specified and grounded in the recurring accomplishment of a clinical or clinically oriented research task. Panel membership does not depend upon the selection of alternative computational capabilities on individual occasions of task accomplishment.

**Panel significance principle.** The significance of a C3Atlas Panel derives from the collective contribution of its constituent computational results to the accomplishment of the associated task.

**Panel distinctness principle.** Distinct Panel identities are warranted when meaningfully different collections of computational capabilities are needed to accomplish recurring tasks, including different established approaches to accomplishing the same task.

**Panel implementation neutrality principle.** Panel identity is independent of the particular methods, implementations, technologies, execution sequences, and organizational arrangements through which constituent computational results are produced, provided the identities of the constituent capabilities remain unchanged.

Together, these principles establish a practice-grounded approach to identifying Panels while maintaining C3Atlas's descriptive, method-neutral, and implementation-independent character.

## 4. Inclusion criteria

To qualify for inclusion in C3Atlas, a Panel must satisfy the following criteria:

1. **Task realization and recurrence.** Credible evidence establishes that the associated task is actually and repeatedly undertaken in clinical practice or clinically oriented research.

2. **Task specification.** Sufficient information exists to identify and describe the task and, where necessary, the established approach to its accomplishment around which the Panel is organized.

3. **Established computational capability needs.** Credible evidence establishes that the results of the specified constituent computational capabilities are collectively needed to accomplish the task as it is undertaken in practice.

4. **Definitional sufficiency.** The constituent computational capabilities can be unambiguously identified using existing C3Atlas identifiers, and the membership of the Panel is determinate.

5. **Distinctness.** The Panel is meaningfully distinguishable from previously established C3Atlas Panels according to its associated task, its constituent computational capabilities, or both.

The existence of a proposed collection of computational capabilities, regardless of its apparent clinical relevance or potential utility, is insufficient to warrant Panel inclusion.

Evidence that a task is repeatedly undertaken is necessary but not sufficient. Evidence must also establish that the specified collection of computational capabilities is associated with its recurring accomplishment.

Where different collections of computational capabilities are associated with different established approaches to accomplishing the same task, each proposed Panel must independently satisfy the inclusion criteria.

Actual, recurring practice is a necessary condition for inclusion.

## 5. Evidence supporting inclusion

Evidence supporting Panel inclusion may arise from:

- Documentation of established clinical workflows and recurring clinical tasks.
- Published descriptions of clinical practice.
- Documented clinical protocols and procedures in actual use.
- Clinical service descriptions.
- Documentation of recurring computational activities in clinical systems.
- Established clinically oriented research procedures.
- Historical documentation of recurring clinical computational activity.

The sufficiency of evidence is determined by its ability to substantiate the Panel inclusion criteria.

Evidence must establish not only the recurrence of the associated task but also the identities of the computational capabilities whose results are collectively needed for its accomplishment.

Documentation of general computational information needs, without sufficient information to identify the corresponding computational capabilities, is insufficient to establish Panel membership.

Recurrence does not necessarily imply widespread adoption. A specialized task repeatedly undertaken within a single clinical or research environment may warrant Panel recognition.

No prescribed number of institutions, publications, implementations, or independent investigations is universally required.

Professional recommendations, guidelines, and proposed clinical workflows may help characterize a Panel, but their existence alone does not establish that the associated task is repeatedly undertaken in practice.

## 6. Panel membership

The constituent capabilities of a C3Atlas Panel are identified using existing C3Atlas capability identifiers.

Membership reflects established computational capability needs associated with accomplishment of the task. Mere relevance to the task or potential usefulness in accomplishing it is insufficient to establish membership.

All constituent capabilities of a Panel must be needed for accomplishment of the associated task as specified.

Panel membership is determinate rather than optional, conditional, or alternative.

A C3Atlas Panel does not specify a general information requirement that may be satisfied by the results of any one of several distinct computational capabilities.

Where different clinical circumstances or established approaches to accomplishing a task result in different collections of needed computational capabilities, those circumstances or approaches may provide the basis for distinct Panels, provided the inclusion criteria are independently satisfied.

The circumstances under which a particular Panel is applicable may be specified. These circumstances characterize the associated task or approach to its accomplishment rather than establish variable membership within the Panel.

Consequently, determining which Panel is applicable in a particular circumstance is distinguishable from determining which computational capabilities constitute that Panel. The latter must be unambiguous.

A clinical computational capability is identified according to the semantic characteristics of its computational inputs and results, independently of the computational methods employed. Panel membership must respect these established capability identities.

Semantically equivalent or closely related computational results produced by distinct capabilities do not justify treating those capabilities as interchangeable Panel constituents.

Panels may contain computational capabilities that are computationally independent, computationally dependent, or a mixture of both.

The computational results represented by a Panel need not constitute all the information required to accomplish the associated task. Noncomputational information, professional judgment, patient preferences, and other considerations may also be necessary.

## 7. Panel identity and granularity

The identity of a C3Atlas Panel derives principally from two characteristics:

- The recurring task, including any relevant established approach to its accomplishment.
- The determinate collection of clinical computational capabilities whose results are collectively needed for task accomplishment.

Meaningfully different collections of computational capabilities used to accomplish recurring tasks warrant distinct Panel identities, subject to the Panel inclusion criteria.

This applies even when distinct constituent capabilities produce the same or closely related kinds of computational results.

### Illustrative example: eGFR estimation

The C3Atlas computational capability identity position distinguishes three clinical computational capabilities for estimating glomerular filtration rate (eGFR).

| Computational inputs | Computational result | Capability identity |
|---|---|---|
| Age, sex, and serum creatinine | Body surface area-indexed eGFR | Capability A |
| Age, sex, and serum cystatin C | Body surface area-indexed eGFR | Capability B |
| Age, sex, and both serum creatinine and cystatin C | Body surface area-indexed eGFR | Capability C |

Consider a hypothetical recurring clinical task whose accomplishment requires an eGFR result together with other computational results.

Suppose credible evidence establishes three different approaches to accomplishing this task in recurring practice, each relying upon a different eGFR estimation capability.

| Panel | Constituent eGFR capability | Other constituent capabilities |
|---|---|---|
| Panel A | Creatinine-based eGFR estimation | Established collection of other needed capabilities |
| Panel B | Cystatin C-based eGFR estimation | Same collection of other needed capabilities |
| Panel C | Combined creatinine and cystatin C-based eGFR estimation | Same collection of other needed capabilities |

These would constitute distinct Panels if each independently satisfied the inclusion criteria.

A single Panel specifying that any of the three eGFR estimation capabilities could satisfy an eGFR information requirement would not be consistent with the C3Atlas determinate membership principle.

The semantic commonality of their computational results may help reveal relationships among the three Panels. It does not establish identical Panel identities.

Nor does the recognition of such relationships establish that the Panels are clinically interchangeable.

### Panel implementation neutrality

Differences in the following characteristics do not, by themselves, warrant distinct Panel identifiers:

- Computational methods or implementations realizing the same constituent capabilities.
- Technology products or vendors.
- Execution sequences.
- Organizational environments.
- Result storage or retrieval arrangements.
- Supplementary information not needed for task accomplishment.

Different computational methods may realize the same constituent capability without affecting Panel identity.

Conversely, replacing a constituent capability with a distinct clinical computational capability changes the collection of capabilities represented by the Panel.

If the resulting collection is supported by evidence of recurring task accomplishment and independently satisfies the inclusion criteria, it warrants recognition as a distinct Panel.

C3Atlas should avoid the proliferation of Panel identifiers representing arbitrary or inconsequential variations unrelated to established computational capability needs.

Collections associated with the same task should not receive distinct Panel identifiers merely because they are described using different local names or terminology.

## 8. Panels and computational execution

A C3Atlas Panel identifies a determinate collection of computational capabilities whose results are needed for a recurring task. It does not necessarily require those capabilities to be exercised together, simultaneously, or within the same computational environment.

Some constituent computational results may already exist when a task is undertaken. Others may need to be newly computed.

Previously produced results retain their computational origins regardless of their subsequent storage, transmission, retrieval, or reuse.

The use of previously computed results in satisfying Panel information requirements is consistent with the distinction between computational dependency and execution dependency established in the C3Atlas Graphs framework.

Determinate membership does not imply that every constituent capability must be newly exercised on every occasion of task accomplishment.

It does imply that the computational results used for task accomplishment originate from the specified constituent capabilities.

Differences in when, where, or through which implementations these results are produced do not alter Panel membership.

Panels do not specify executable workflows, computational orchestration, or sequences of computational activity.

## 9. Relationship to other C3Atlas constructs

C3Atlas Panels complement other C3Atlas organizing mechanisms.

| Construct | Primary organizing purpose |
|---|---|
| **Capability Records** | Identify and describe individual clinical computational capabilities. |
| **Typology** | Classify computational capabilities according to their characteristics. |
| **Profiles** | Characterize collections of computational capabilities associated with specified entities, contexts, or purposes. |
| **Graphs** | Reveal computational dependencies and connectivity among capabilities. |
| **Panels** | Identify determinate collections of computational capabilities needed to accomplish recurring tasks. |

Profiles may describe capabilities available, supported, recommended, or utilized within particular contexts. Such collections need not correspond to the computational capability requirements of any individual recurring task.

Graphs reveal computational relationships among capabilities independently of whether those capabilities belong to a Panel.

Panels identify determinate collections organized around recurring task accomplishment. Computational dependencies among their constituents can be represented through C3Atlas Graphs without duplicating those relationships within Panel specifications.

Graphs may reveal alternative computational pathways through which particular kinds of information can be produced. Such alternatives do not establish alternative membership within a C3Atlas Panel.

Similarly, the semantic relationships among computational results described in Capability Records may reveal commonalities among distinct Panels without establishing equivalent Panel identities.

Panels do not require the introduction of a separate C3Atlas Composite construct.

## 10. Panel records and curation

C3Atlas Panels warrant independently identifiable records distinct from individual Capability Records.

A starting Panel Record may include:

| Record element | Purpose |
|---|---|
| Panel identifier | Persistent identity of the Panel. |
| Panel name | Human-readable designation. |
| Panel definition | Description of the determinate collection and its associated task. |
| Task description | Characterization of the recurring task and, where relevant, the established approach to its accomplishment. |
| Evidence of recurring practice | Documentation establishing that the task is actually and repeatedly undertaken using the specified collection of computational capabilities. |
| Constituent capabilities | Complete, unambiguous identification of the constituent computational capabilities using existing C3Atlas identifiers. |
| Applicability | Characterization of circumstances in which the specified task or approach to its accomplishment is undertaken. |
| Knowledge basis | Documentation supporting the established need for the constituent computational results. |
| Curatorial level | Designation as Basic or Refined. |

Panel curation should follow the Basic and Refined approach established for C3Atlas Capability Records.

**Basic Panel Records** contain the minimum curated information necessary to establish recurring task realization, determinate constituent membership, and distinct Panel identity.

All constituent computational capabilities must be identified at the Basic level.

**Refined Panel Records** contain additional curated information concerning the task, its contexts of accomplishment, applicability, knowledge basis, the need for constituent computational results, and relationships to other Panels.

Refinement elaborates the established identity of a Panel rather than establishing its constituent membership for the first time.

Refinement must not silently change the identity-defining collection of computational capabilities.

Where further investigation establishes that a different collection of computational capabilities is needed and used in recurring practice, that collection should be considered for recognition as a distinct Panel, subject to the inclusion criteria.

Correction of erroneous Panel membership is a separate editorial maintenance matter.

Many Panel Records may remain Basic indefinitely.

The extent of curatorial development does not imply the relative clinical importance, scientific validity, or appropriateness of the associated task.

## 11. Value to computational agents

C3Atlas Panels could assist computational agents in identifying established collections of clinical computational capabilities associated with recurring clinical tasks.

Rather than independently determining which computational capabilities are needed for an established approach to accomplishing a familiar task, an agent could reference an established Panel.

The Panel provides an unambiguous specification of the constituent computational capabilities.

Panels could assist computational agents in:

- Identifying the specific computational capabilities needed for recurring tasks.
- Determining which required computational results already exist.
- Identifying constituent capabilities that may need to be newly exercised.
- Recognizing missing computational results or unavailable constituent capabilities.
- Communicating requests for established collections of computational results.
- Accounting for computational information obtained in support of task accomplishment.
- Distinguishing different established approaches to accomplishing the same task.

Panels, Profiles, and Graphs could be used together.

A Panel identifies a determinate collection of computational capabilities needed for a task. An Availability Profile characterizes the computational capabilities available within an environment. A Graph reveals computational dependencies and potential pathways for producing needed results.

These constructs could assist an agent in determining whether the computational capabilities associated with a particular Panel are available and whether their results can be obtained.

The unavailability of a constituent capability does not authorize its replacement with a different capability within the same Panel.

Where multiple Panels are associated with different established approaches to accomplishing a task, determining which Panel is applicable remains a separate matter from interpreting the constituent membership of any particular Panel.

Together, these constructs could support goal-directed clinical computation without C3Atlas itself prescribing tasks, selecting Panels or implementations, or orchestrating computational activity.

## 12. Professional, institutional, and scientific applications

C3Atlas Panels could support systematic investigation and assessment of computational support for recurring clinical tasks.

Healthcare organizations could use Panels to assess whether their clinical practice environments provide the specific computational capabilities needed to support particular tasks.

Professional associations could use Panels to examine established patterns of computational information use and investigate variation across practice environments.

Technology developers could use Panels to communicate the extent to which their products support recurring clinical tasks.

Accreditation and quality assurance organizations could investigate the adequacy of computational support for task accomplishment.

The determinate membership of Panels provides a consistent basis for comparing the computational capabilities needed for recurring tasks with the capabilities available or utilized in particular clinical environments.

Where distinct Panels are associated with the same task, comparisons may reveal differences in established approaches to task accomplishment.

Researchers could investigate:

- Patterns of computational capability needs across recurring clinical tasks.
- Variation in the computational capabilities used to accomplish similar tasks.
- Computational capabilities needed across multiple tasks.
- Changes in established collections of needed computational capabilities over time.
- The prevalence and characteristics of distinct Panels associated with the same task.
- The consequences of unavailable constituent capabilities for task accomplishment.
- Differences in computational support for recurring tasks across healthcare environments and patient populations.

The semantic commonalities among the computational results of distinct capabilities may provide an additional basis for comparing Panels.

Such comparisons should remain distinguishable from assessments of whether Panels contain identical computational capabilities or are clinically interchangeable.

Panels may therefore provide an additional foundation for investigating clinical computational adequacy and equity at the level of recurring tasks rather than solely at the level of individual computational capabilities.

## 13. Descriptive rather than prescriptive responsibility

C3Atlas documents established collections of clinical computational capabilities needed to accomplish recurring tasks. It does not independently establish those requirements.

Panel inclusion does not constitute an endorsement of:

- The associated clinical or research task.
- The prevailing approach to task accomplishment.
- The scientific merits of particular computational methods.
- The clinical effectiveness of using the constituent computational results.
- The appropriateness of undertaking the task in particular circumstances.
- The clinical superiority or interchangeability of distinct Panels associated with the same task.

Curators are responsible for establishing the existence and recurrence of the task, its documented computational capability needs, its determinate constituent membership, and the distinct identity of the Panel.

They are not responsible for determining whether the task should be undertaken or whether existing approaches to its accomplishment are scientifically or clinically optimal.

The specification of determinate Panel membership is a terminological responsibility rather than a clinical prescription.

Such clinical determinations remain the responsibility of researchers, professional associations, healthcare organizations, practitioners, regulatory bodies, and other appropriate stakeholders.

C3Atlas does not prescribe which Panel should be used when multiple Panels are associated with different established approaches to accomplishing the same task.

## 14. Starting strategy

Initial work on C3Atlas Panels should prioritize:

1. Identifying actual, recurring clinical and clinically oriented research tasks involving multiple computational capabilities.
2. Establishing the specific collections of computational capabilities needed to accomplish those tasks.
3. Developing representative Basic Panel Records with determinate constituent membership.
4. Investigating Panel identity and granularity using real-world examples, including different established approaches to accomplishing the same task.
5. Evaluating the utility of standardized Panel identities for computational agents, healthcare organizations, practitioners, and researchers.
6. Investigating the combined use of Panels, Profiles, and Graphs.
7. Leveraging established terminology and interoperability mechanisms for Panel representation.

The development of Panels should proceed incrementally from documented practice rather than from anticipatory efforts to enumerate potentially useful collections of computational capabilities.

Particular attention should be given to establishing that the constituent capabilities of proposed Panels are identifiable and predictable features of recurring task accomplishment.

The development of Panels should not proceed by identifying abstract computational information requirements and enumerating alternative capabilities that might satisfy them.

Additional technical specifications should be guided by demonstrated needs and established standards precedents.

## 15. Foundational position

C3Atlas Panels extend the reference terminology from identifying individual clinical computational capabilities to identifying determinate collections of capabilities needed for recurring task accomplishment.

Their justification rests upon evidence of actual, repeated practice rather than upon theoretical utility, anticipated information needs, or proposed clinical workflows.

Panel membership is unambiguous. Meaningfully different collections of computational capabilities needed and used in recurring practice warrant distinct Panels, even when associated with the same task or producing semantically common computational results.

C3Atlas Panels recognize established patterns of clinical computational activity without prescribing how clinical tasks should be accomplished or how constituent computational capabilities should be realized.

**C3Atlas Panels identify established, determinate collections of clinical computational capabilities needed to accomplish recurring tasks.**