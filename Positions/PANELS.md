# C3Atlas Panels — Starting Position

## 1. Foundational concept

Clinical practice and clinically oriented research involve recurring tasks whose accomplishment requires multiple kinds of computationally produced information. Recognizing and identifying established collections of computational capabilities associated with these tasks extends the utility of C3Atlas beyond the identification of individual capabilities.

A **C3Atlas Panel** is a standardized, independently identified collection of clinical computational capabilities whose results are collectively needed to accomplish a task repeatedly undertaken in clinical practice or clinically oriented research.

C3Atlas Panels recognize established patterns of computational information needs arising from actual practice. They do not establish new task requirements or prescribe how clinical tasks should be accomplished.

## 2. Established precedent

C3Atlas Panels draw on the longstanding precedent of LOINC Panels, which provide standardized identities for established collections of laboratory tests, clinical observations, assessment items, and other clinically meaningful information.

LOINC establishes identities for both individual observations and recognized collections of observations. The identity of a Panel enables the collection to be requested, communicated, and referenced collectively without separately identifying each constituent on every occasion.

C3Atlas Panels extend this approach to established collections of clinical computational capabilities.

An important distinction is that C3Atlas Panels are organized around the computational information needs associated with recurring clinical and clinically oriented research tasks.

## 3. Foundational principles

The C3Atlas approach to Panels rests on five complementary principles.

**Task realization principle.** The task associated with a C3Atlas Panel must be an actual task repeatedly undertaken in clinical practice or clinically oriented research, rather than a proposed, hypothetical, or anticipated task.

**Task-centered membership principle.** Membership in a C3Atlas Panel derives from the computational information needed to accomplish the associated task as it is undertaken in practice.

**Panel significance principle.** The significance of a C3Atlas Panel derives from the collective contribution of its constituent computational results to the accomplishment of the associated task.

**Panel distinctness principle.** Distinct Panel identities are warranted when differences in constituent capabilities reflect meaningfully different computational information requirements for task accomplishment.

**Panel implementation neutrality principle.** Panel identity is independent of the particular methods, implementations, technologies, execution sequences, and organizational arrangements through which constituent computational results are produced.

Together, these principles establish a practice-grounded approach to identifying Panels while maintaining C3Atlas's descriptive, method-neutral, and implementation-independent character.

## 4. Inclusion criteria

To qualify for inclusion in C3Atlas, a Panel must satisfy the following criteria:

1. **Task realization and recurrence.** Credible evidence establishes that the associated task is actually and repeatedly undertaken in clinical practice or clinically oriented research.

2. **Task specification.** Sufficient information exists to identify and describe the task around which the Panel is organized.

3. **Established computational information needs.** Credible evidence establishes that the computational results of the constituent capabilities are collectively needed to accomplish the task as it is undertaken in practice.

4. **Definitional sufficiency.** The constituent computational capabilities and relevant membership requirements can be identified with sufficient precision.

5. **Distinctness.** The collection differs meaningfully from previously established C3Atlas Panels.

The existence of a proposed collection of computational capabilities, regardless of its apparent clinical relevance or potential utility, is insufficient to warrant Panel inclusion.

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

Recurrence does not necessarily imply widespread adoption. A specialized task repeatedly undertaken within a single clinical or research environment may warrant Panel recognition.

No prescribed number of institutions, publications, implementations, or independent investigations is universally required.

Professional recommendations, guidelines, and proposed clinical workflows may help characterize a Panel, but their existence alone does not establish that the associated task is repeatedly undertaken in practice.

## 6. Panel membership

The constituent capabilities of a C3Atlas Panel are identified using existing C3Atlas capability identifiers.

Membership reflects established computational information needs associated with accomplishment of the task. Mere relevance to the task or potential usefulness in accomplishing it is insufficient to establish membership.

Some computational results may be needed on every occasion the task is undertaken. Others may be needed only under specified circumstances.

Panel specifications should therefore distinguish between:

- **Required constituents:** Computational capabilities whose results are consistently needed for task accomplishment.
- **Conditionally required constituents:** Computational capabilities whose results are needed under specified circumstances.

The inclusion of merely optional or supplementary computational capabilities should not obscure the established computational information needs that define the Panel.

Panels may contain computational capabilities that are computationally independent, computationally dependent, or a mixture of both.

The computational results represented by a Panel need not constitute all the information required to accomplish the associated task. Noncomputational information, professional judgment, patient preferences, and other considerations may also be necessary.

## 7. Panel identity and granularity

The identity of a C3Atlas Panel derives principally from its constituent computational capabilities, the conditions governing their membership, and the recurring task with which they are associated.

Distinct Panel identifiers are warranted when differences in computational information requirements produce meaningfully different collections of computational results for task accomplishment.

Differences in the following characteristics do not, by themselves, warrant distinct Panel identifiers:

- Computational methods or implementations.
- Technology products or vendors.
- Execution sequences.
- Organizational environments.
- Result storage or retrieval arrangements.
- Supplementary information not needed for task accomplishment.

Different approaches to accomplishing the same task may warrant distinct Panels when they involve meaningfully different computational information requirements and independently satisfy the Panel inclusion criteria.

Conversely, similar collections should not receive distinct Panel identifiers merely because they are described using different local names or terminology.

C3Atlas should avoid the proliferation of Panel identifiers representing arbitrary or inconsequential variations in capability membership.

## 8. Panels and computational execution

A C3Atlas Panel identifies a collection of computational capabilities whose results are needed for a recurring task. It does not necessarily require those capabilities to be exercised together, simultaneously, or within the same computational environment.

Some constituent computational results may already exist when a task is undertaken. Others may need to be newly computed.

Previously produced results retain their computational origins regardless of their subsequent storage, transmission, retrieval, or reuse.

The use of previously computed results in satisfying Panel information requirements is consistent with the distinction between computational dependency and execution dependency established in the C3Atlas Graphs framework.

Panels do not specify executable workflows, computational orchestration, or sequences of computational activity.

## 9. Relationship to other C3Atlas constructs

C3Atlas Panels complement other C3Atlas organizing mechanisms.

| Construct | Primary organizing purpose |
|---|---|
| **Capability Records** | Identify and describe individual clinical computational capabilities. |
| **Typology** | Classify computational capabilities according to their characteristics. |
| **Profiles** | Characterize collections of computational capabilities associated with specified entities, contexts, or purposes. |
| **Graphs** | Reveal computational dependencies and connectivity among capabilities. |
| **Panels** | Identify established collections of computational capabilities needed to accomplish recurring tasks. |

Profiles may describe capabilities available, supported, recommended, or utilized within particular contexts. Such collections need not correspond to the information requirements of any individual recurring task.

Graphs reveal computational relationships among capabilities independently of whether those capabilities belong to a Panel.

Panels identify collections organized around recurring task accomplishment. Computational dependencies among their constituents can be represented through C3Atlas Graphs without duplicating those relationships within Panel specifications.

Panels do not require the introduction of a separate C3Atlas Composite construct.

## 10. Panel records and curation

C3Atlas Panels warrant independently identifiable records distinct from individual Capability Records.

A starting Panel Record may include:

| Record element | Purpose |
|---|---|
| Panel identifier | Persistent identity of the Panel. |
| Panel name | Human-readable designation. |
| Panel definition | Description of the identified collection and its associated task. |
| Task description | Characterization of the recurring task around which the Panel is organized. |
| Evidence of recurring practice | Documentation establishing that the task is actually and repeatedly undertaken. |
| Constituent capabilities | References to existing C3Atlas capability identifiers. |
| Membership requirements | Identification of required and conditionally required constituents. |
| Knowledge basis | Documentation supporting the established computational information needs. |
| Curatorial level | Designation as Basic or Refined. |

Panel curation should follow the Basic and Refined approach established for C3Atlas Capability Records.

**Basic Panel Records** contain the minimum curated information necessary to establish recurring task realization, constituent membership, and distinct Panel identity.

**Refined Panel Records** contain additional curated information concerning the task, its contexts of accomplishment, membership conditions, knowledge basis, and associated computational information needs.

Many Panel Records may remain Basic indefinitely.

The extent of curatorial development does not imply the relative clinical importance, scientific validity, or appropriateness of the associated task.

## 11. Value to computational agents

C3Atlas Panels could assist computational agents in identifying established computational information needs associated with recurring clinical tasks.

Rather than independently determining all the kinds of computational information needed for a familiar task, an agent could reference an established Panel.

Panels could assist computational agents in:

- Identifying computational results needed for recurring tasks.
- Determining which required computational results already exist.
- Identifying computational capabilities that may need to be exercised.
- Recognizing missing computational information.
- Communicating requests for established collections of computational results.
- Accounting for computational information obtained in support of task accomplishment.

Panels, Profiles, and Graphs could be used together.

A Panel identifies the computational information needed for a task. An Availability Profile characterizes the computational capabilities available within an environment. A Graph reveals computational dependencies and potential pathways for producing needed results.

Together, these constructs could support goal-directed clinical computation without C3Atlas itself prescribing tasks, selecting implementations, or orchestrating computational activity.

## 12. Professional, institutional, and scientific applications

C3Atlas Panels could support systematic investigation and assessment of computational support for recurring clinical tasks.

Healthcare organizations could use Panels to assess whether their clinical practice environments provide the computational capabilities needed to support particular tasks.

Professional associations could use Panels to examine established patterns of computational information use and investigate variation across practice environments.

Technology developers could use Panels to communicate the extent to which their products support recurring clinical tasks.

Accreditation and quality assurance organizations could investigate the adequacy of computational support for task accomplishment.

Researchers could investigate:

- Patterns of computational information needs across recurring clinical tasks.
- Variation in the computational information used to accomplish similar tasks.
- Computational capabilities needed across multiple tasks.
- Changes in established computational information requirements over time.
- The consequences of unavailable computational capabilities for task accomplishment.
- Differences in computational support for recurring tasks across healthcare environments and patient populations.

Panels may therefore provide an additional foundation for investigating clinical computational adequacy and equity at the level of recurring tasks rather than solely at the level of individual computational capabilities.

## 13. Descriptive rather than prescriptive responsibility

C3Atlas documents established computational information requirements associated with recurring tasks. It does not independently establish those requirements.

Panel inclusion does not constitute an endorsement of:

- The associated clinical or research task.
- The prevailing approach to task accomplishment.
- The scientific merits of particular computational methods.
- The clinical effectiveness of using the constituent computational results.
- The appropriateness of undertaking the task in particular circumstances.

Curators are responsible for establishing the existence and recurrence of the task, its documented computational information needs, and the distinct identity of the Panel.

They are not responsible for determining whether the task should be undertaken or whether existing approaches to its accomplishment are scientifically or clinically optimal.

Such determinations remain the responsibility of researchers, professional associations, healthcare organizations, practitioners, regulatory bodies, and other appropriate stakeholders.

## 14. Starting strategy

Initial work on C3Atlas Panels should prioritize:

1. Identifying actual, recurring clinical and clinically oriented research tasks involving multiple computational capabilities.
2. Establishing the computational information needs associated with those tasks.
3. Developing representative Basic Panel Records.
4. Investigating Panel identity, membership, conditionality, and granularity using real-world examples.
5. Evaluating the utility of standardized Panel identities for computational agents, healthcare organizations, practitioners, and researchers.
6. Investigating the combined use of Panels, Profiles, and Graphs.
7. Leveraging established terminology and interoperability mechanisms for Panel representation.

The development of Panels should proceed incrementally from documented practice rather than from anticipatory efforts to enumerate potentially useful collections of computational capabilities.

Additional technical specifications should be guided by demonstrated needs and established standards precedents.

## 15. Foundational position

C3Atlas Panels extend the reference terminology from identifying individual clinical computational capabilities to identifying established collections of capabilities needed for recurring task accomplishment.

Their justification rests upon evidence of actual, repeated practice rather than upon theoretical utility, anticipated information needs, or proposed clinical workflows.

C3Atlas Panels recognize existing patterns of computational information needs without prescribing how clinical tasks should be accomplished or how constituent computational capabilities should be realized.

**C3Atlas identifies what can be computed. C3Atlas Profiles characterize collections of what can be computed. C3Atlas Graphs reveal how what can be computed is computationally interconnected. C3Atlas Panels identify collections of what can be computed that are needed to accomplish recurring tasks.**