# C3Atlas Computational Capability Typology

Conceptual Foundations, Scholarly Investigations, Emerging Design Principles, and Research Agenda

**Research Consolidation Report 0.1 · 20 December 2026**

Through the reflections on Part 12C.1b. Research baseline. No classification release.

[Report PDF](C3Atlas-Typology-Consolidation-v0.1.pdf) · [Source documents and CSV files](sources/)

## Contents

- [I · Executive findings](#i--executive-findings)
- [II · C3Atlas positions](#ii--c3atlas-positions)
- [III · Foundations](#iii--foundations)
- [IV · Scope and granularity](#iv--scope-and-granularity)
- [V · Classification theory](#v--classification-theory)
- [VI · Investigations synthesized](#vi--investigations-synthesized)
- [VII · Design principles](#vii--design-principles)
- [VIII · Characteristics of division](#viii--characteristics-of-division)
- [IX · The four-facet experiment](#ix--the-four-facet-experiment)
- [X · Result terminology](#x--result-terminology)
- [XI · Qualification and formal foundations](#xi--qualification-and-formal-foundations)
- [XII · Composition and order](#xii--composition-and-order)
- [XIII · Findings from tests](#xiii--findings-from-tests)
- [XIV · Basic and Refined records](#xiv--basic-and-refined-records)
- [XV · Research hypotheses](#xv--research-hypotheses)
- [XVI · Development roadmap](#xvi--development-roadmap)
- [XVII · Conclusions](#xvii--conclusions)
- [A · Investigation register](#a--investigation-register)
- [B · Working definitions](#b--working-definitions)
- [C · Commitments and open decisions](#c--commitments-and-open-decisions)
- [D · Candidate result inventory](#d--candidate-result-inventory)
- [E · Cases and prototype review](#e--cases-and-prototype-review)
- [F · Open questions](#f--open-questions)
- [G · Project sources and scholarly guide](#g--project-sources-and-scholarly-guide)
- [H · Continuation brief](#h--continuation-brief)

# I · Executive findings

## What the investigation has secured

> A clinical computational capability can be identified before its place in a typology is settled. That separation makes it possible to preserve the present gains and continue acquiring Basic records while the classification evolves.

The hardest case is already in the prototype. One entry describes a probability of healing at sixteen weeks and a prognostic group. A clinician might see one finding. An agent might need only the probability. A curator needs to know whether group membership follows from a threshold on that probability, comes from a separate calculation, or simply expresses the same information in another form. A common screen and a common software invocation resolve none of these questions.

The investigation has progressed from naming activities to specifying what a result explicitly says, about which entity, in relation to what, and with what limits on interpretation. The distinction between a number, its assigned category, and advice based on it is the clearest practical gain. The same approach now extends to relations, identifiers, explanations, uncertainty, formal knowledge and computations about computation.

### Three decisions for anyone resuming the work

Retain the input and result specifications as the basis of identity. Keep the General Computational Result Type (GCRT) as a proposed characteristic of division. Prefer qualified expressions naming results. Allow terminology to change without renumbering capabilities.

Preserve the four-facet experiment through Part 12C.1c. The hardest unresolved problem is whether a result such as an estimated change needs independent descriptions of the change and its epistemic characterization. No assignment in an experimental table has been adopted.

Resume with probability, likelihood, uncertainty, statistical significance and effect magnitude. Investigate logical and mathematical foundations immediately afterwards. Reconsider the architecture before proceeding to decision-related types.

### How to use this volume

Read Parts I–V for the governing positions, VI–XIII for reasoning and counterexamples, and XIV–XVII for application and next steps. Appendices A–H provide the working registers, prototype review, references and a portable continuation brief. S-numbers refer to Appendix G. R-numbers identify project sources there.

## Authority, coverage and limits

This is Research Consolidation Report 0.1, dated 20 December 2026. Its boundary is the reflection following 12C.1b. It does not issue an experimental Typology 0.1 or a project Starting Position. No repository change follows from publication of this research record.

### Evidence used

The project baseline is the checked Git revision in Appendix G. The original project brief dated 18 December supplies the sequence of work. The discussion supplies judgments, examples, proposals, agreements and objections. Earlier assistant investigations are partly available in condensed form. The text reconstructs reasoning in fresh language. It does not claim a transcript, an exact reconstruction of every table or a complete audit of every citation ever mentioned.

References in Appendix G were located afresh for this report. They support relevant distinctions and provide a route back to the literature. A cited author's position, a C3Atlas design decision and a new illustration have different evidentiary status. A paper about forecasting, for example, cannot settle what C3Atlas ought to call its result types.

### Reading the status labels

Project positions have the authority stated in their source documents, including their status as starting positions. Working agreements record conclusions accepted in the investigation. Proposals require review. Candidate terms name possibilities. Tests record findings only. Hypotheses require evidence. Superseded ideas retain historical value. Deferred issues have an intentional delay. Open issues lack a resolution. Appendix C records these distinctions explicitly.

### Preservation limits

The precise wording and row assignments in Supplement §14 and 12C.1b §18 remain unrecovered. Their status and central findings survive. The new applications in this volume are marked separately. The earlier numerical suggestion of 90–95% recoverability had no measured denominator. This report makes no percentage claim. Its preservation test is whether a new investigator can reconstruct the reasons for a choice and identify what evidence could change it.


# II · C3Atlas positions

## The unit of identification

> C3Atlas identifies what can be computed from what, independently of how.

R1 gives the current mission in terms of identifying and discovering accumulated accomplishments in practice and clinically oriented research. The earlier aspiration for a universally understood vocabulary also foregrounded communication and accounting. Both matter. The repository wording governs quotations of the mission.

R2 §2 defines a clinical computational capability as “the ability to produce a specified kind or collection of kinds of clinically meaningful information from specified kinds of input information, irrespective of the computational method employed.”

### Five objects to keep separate

| Object | Example | What changes it |
|---|---|---|
| Capability | Estimate GFR from specified clinical inputs | A meaningful change in required information or result |
| Exercise | One computation for one case | A different run, time or patient |
| Result instance | A particular eGFR value | The information produced on that occasion |
| Implementation | A service exposing the computation | Software, deployment or version changes |
| General type | Quantity estimate | Revision of the classification or its application |

The Computational Input Specification (CIS) and Computational Result Specification (CRS) identify the information on the two sides. The typology adds general distinctions across many such pairs. A type cannot identify a capability uniquely. An estimate based on age, sex and creatinine, one based on age, sex and cystatin C, and one requiring both markers can share a result type while remaining distinct.

### What independence of method permits

A proprietary algorithm can qualify when the meanings on both sides are intelligible. A file name alone will seldom establish what the computation consumes. A declared named score may define a particular result, even when a formula is associated with that name. Establish whether a changed formula changes the intended referent, scale or interpretation. A version change alone supplies insufficient grounds for another identity.

## Realization, inclusion and curation

R3 establishes four tests. They should be applied before a disagreement about type labels delays inclusion.

| Test | Evidence to seek | Failure to avoid |
|---|---|---|
| Realization | Credible evidence that the specified result has been computed from these kinds of inputs | Inferring realization from mathematical possibility |
| Clinical relevance | An identifiable purpose in practice or clinically oriented research | Grading merit as a condition of registration |
| Definitional sufficiency | Intelligible essential meanings for inputs and results | Accepting opaque files or unqualified labels as sufficient |
| Distinctness | A meaningful difference from represented capabilities | Counting vendors or algorithms as new capabilities |

Historical realizations and documented working prototypes can matter. Merely imagining a capability supports investigation or a suggestion. It cannot substitute for evidence of realization. Current availability in a particular institution is another question. Clinical practice and clinical research overlap, often within one learning process. Forcing a mutually exclusive domain choice would discard that overlap.

### Four authoring obligations

Under R4 the substantive mandatory contributions are the capability name, CIS, CRS and evidence of realization. Definition, knowledge basis and typological classification are optional. C3Atlas assigns the identifier, curatorial level and record status. The system records creation and modification times. The checked template has twelve elements.

A Suggested capability precedes inclusion. Basic and Refined describe curatorial development. Current and Archived concern record status. A record becomes Refined when one Basic element meets its Refined specification or one exclusively Refined element is populated to specification. All Basic requirements continue. Refinement can remain selective throughout the life of the record.

> C3Atlas can aspire to comprehensive coverage of clinical computational capabilities without aspiring to exhaustive and always up to date records about each capability.

That working limitation recognizes finite curatorial resources. It also guards against a common error in classification design. Requiring a deep epistemic or methodological description for every record could undermine coverage of the very long tail the project seeks to preserve.


# III · Foundations

## Information, computation and knowledge

### Information

The working definition is “Information is that which has the potential to modulate uncertainty.” The word potential accommodates repetition, redundancy and circumstances in which a recipient already knows the answer. Modulation accommodates a newly discovered option that enlarges a decision maker’s perceived alternatives. An agent receiving a result already cached may change nothing.

Shannon's theory supplies an intellectual point of departure [S05]. For a fixed probability model, average conditional entropy cannot exceed the original entropy for discrete variables with finite entropy. A particular observation can leave a more diffuse distribution. Revising the alternatives in a decision model can change the space itself. These are separate reasons why a pragmatic account need not require an observed reduction on every occasion.

### Computation

The discussion used “Computation is the processing of representations of information according to specified operations to produce a result.” In this investigation the results under consideration are informational. This formulation accommodates symbols, numerical representations, signals and structured objects. Calculation is a mathematical or statistical form of computation that can yield a fitted equation, distribution or function as readily as a number.

### Knowledge

The working proposal is information adequately accounted for through a network of relationships. Floridi’s network theory of account motivates the emphasis on accountable relations [S04]. C3Atlas allows the best supported scientific account at a given time to be revised. This is an adaptation of the philosophical source. Fallibilism permits error and correction while retaining commitments to evidence, truth and the possibility of generalization [S46, S47].

A graph of links alone supplies no warrant for a claim. A link can record a supporting study, an assumption, a contradiction, a derivation or an obsolete version. Those relations must remain distinguishable. The optional status of knowledge basis allows the compendium to represent a capability even when the account available to its curator is incomplete.

## The relational view in practice

A person may start with a clinical question and search for an answer. An agent may start with a set of available observations and ask what results are realizable. The second question reverses the usual direction of inquiry and reveals a practical role for the typology.

### A small worked example

Suppose the available input kinds are age, sex and creatinine. A catalog contains three GFR estimation capabilities requiring the sets described in Part II. Initially the creatinine-based capability is a candidate. Adding cystatin C makes two further candidates conceivable. The meaning of age, specimen, unit, collection time and population may still disqualify an apparent match.

An output may then satisfy an input requirement elsewhere. If a category requires a qualifying estimate, it becomes a further candidate after that estimate becomes available. A retrieval system must preserve which inputs are required jointly and which combinations represent alternatives. Counting matches without preserving these relations can suggest impossible chains.

### Four progressively stronger claims

| Claim | Additional support needed |
|---|---|
| The capability has been realized | Evidence associated with its record |
| The information appears sufficient | Semantic compatibility and completeness of its required inputs |
| It can be exercised here | Accessible implementation, authorization and operational readiness |
| It should be exercised now | A separate judgment concerning relevance, timing and value |

At Basic level, intelligible free text can support human review without making formal compatibility decidable. A proposed agent service should distinguish verified matches, plausible candidates and unknowns. The existence of a path provides no assurance of clinical appropriateness. A computation selecting which paths to use or which final results to present is itself a potential subject of registration.

This reasoning links the work on knowledge, independent utilization, computational order, profiles and graphs [R5–R8, R12]. It also explains why the compendium can support scientific inquiry into missing capabilities even though a search returning nothing never demonstrates that no such capability exists.


# IV · Scope and granularity

## Where informational computation ends

Parasuraman, Sheridan and Wickens distinguish acquisition, analysis, decision and action selection, and action implementation [S03]. The working boundary includes informational products of the first three. It excludes implementation of actions, whether physical or digital. The degree to which each function is automated is a separate property.

| In-scope candidate | Related implementation outside the working scope |
|---|---|
| A computed dose specification | Driving an infusion pump |
| A proposed or selected order | Committing an order transaction |
| A computed message payload with clinical meaning | Delivering the message |
| A next-step finding in a procedure | Performing that step |
| A query definition for a cohort | Saving a query file as an incidental side effect |

The pure-function analogy was useful because it surfaced software side effects. It does not impose a purity requirement. A stateful service can produce an independently meaningful informational result. Hardware and memory changes inherent in computation fall below the level of description of interest.

### A difficult case

An identifier service can compute a candidate value, authoritatively associate it with an entity and return confirmation. Those outputs say different things. A transaction may be necessary for an assignment to become authoritative. The database write remains an implementation activity. The returned designation or confirmation may merit a record when separately meaningful and realized in clinical work.

An implementation log that reports a successful write needs an independent clinical or research purpose to qualify. Routine internal operations do not acquire a clinical purpose solely because a hospital operates the computer.

### Operational proxies

A record showing a current opioid prescription and a report of actual ingestion concern different phenomena. C3Atlas may register the former even if the latter motivated its use. Describe the explicit result faithfully. Where justified, refinement can state what further inference a consumer would have to make.

## When to separate results

> As a general rule, computational results having distinct informational meanings and capable of separate computational realization warrant consideration as distinct clinical computational capabilities, even when routinely computed, presented, or interpreted together.

This working rule operationalizes R2 and R3. It preserves the repository's allowance for a specified collection. It offers grounds for investigation rather than an automatic one-field-per-record rule.

### A curator’s sequence

1. Write an answer sentence for each apparent output. Identify its subject, target, time and reference. State what a consumer would learn directly.
2. Ask whether one answer can vary while another is fixed. A risk category can remain fixed across many probability values. The person can receive different recommendations at the same probability under different policies.
3. Ask whether the outputs have distinct, meaningful uses or separate realizations. Look for evidence. Additional computational work is a clue. It does not by itself establish another capability.
4. Check whether the apparent components jointly constitute one result. The two bounds of an interval usually serve one interval meaning. A coordinate pair may identify one location.
5. Preserve dependencies, recurring collections and integrated interpretations through appropriate relations. Verify each proposed identity independently.

### The decisive example

An event probability, a categorical interpretation of it and a recommendation for prevention express three kinds of information. One software item can exhibit all three capabilities. A combined interpretation can itself warrant a further record if it conveys a separately computable conclusion.

A point estimate and a confidence interval similarly deserve separate consideration. They can be produced independently and answer different questions. A recurring need to view both could support a fixed Panel. Neither their shared display nor the use of specialized statistics establishes that every interval is a rider. The target of the interval matters.

This rule prevents two opposite failures. Taking a software product as the unit hides meaningful computations. Chasing every arithmetic intermediate obscures the clinical result and makes opaque systems impossible to register.


# V · Classification theory

## What makes categorization possible

The investigation uses two terms with different jobs. A **meta-characteristic** disciplines the selection of properties for the classification as a whole. A **characteristic of division** is a property used to divide the objects under study into categories. Nickerson, Varshney and Muntermann inform the first concept. Facet analysis informs the second [S00, S65].

The proposed meta-characteristic is “Fundamental differences in what information can be computed from what information.” The object classified is the individual clinical computational capability. General Computational Result Type is a characteristic of division. A value such as category assignment is a candidate category under it.

### The shift in the governing question

“Nature of the computational result” and “kind of information” identified a direction but supplied little operational guidance. The question became which fundamentally different types of information the specified results represent. The answer should support many capabilities and add something beyond their clinical subjects.

General Computational Purpose raised two problems. Purposes can be contested by different stakeholders. Also a decision can be the result of a formal decision model, whereas decision support can describe a use of almost any result. A single division mixing these levels loses the distinction.

### Experimental discipline

For a trial, seek one coordinate category at a given level within each facet. Ancestors may be inherited. Classification across independent facets is expected. A missing optional assignment is different from an object with no adequate category. A conflict between two plausible assignments is informative even if a forced precedence rule could hide it.

If both estimated and observed values occur for changes, distances and quantities, the rows and columns may describe different properties. This is evidence for testing an additional characteristic of division. It is insufficient by itself to justify a new mandatory field. Definitions, observed frequency, utility and author burden must also be considered.

## Discovery, meaning and external influences

Clinical domain terminologies already support subject searching. The proposed typology should help someone distinguish a forecast from an observation, a finding from a recommendation, or an estimate from a criterion determination across domains. Reuse domain semantics where available. An inseparable clinical meaning can still constrain the CRS.

### Communication and use

A spouse's statement about a petrol discount can prompt a purchase, a conditional reminder or regret about yesterday's purchase. The reported price difference remains its direct content. Likewise a high risk estimate can function as advice without explicitly recommending anything. Classify the content actually represented. An explicit recommendation deserves its own analysis.

A “Can a …?” formulation works well for capability discovery. “Can a model of this relationship be constructed from these observations?” asks about realizability. “What model describes the relationship?” asks for the substantive result. “Has such a model been constructed before?” asks for evidence of realization. A negative catalog search is weaker still. Competency questions should test all three [S01].

### EDAM and LOINC

EDAM's distinction among operations, data, formats and topics is an acknowledged design influence [S02]. Its organization supplies a way to ask which dimension a proposed term belongs to. A crosswalk is a separate undertaking. LOINC offers a precedent for reusable observation identities and semantic distinctions [S68]. A clinical input or output code often provides only one side of a C3Atlas identity.

The repository's initial LOINC 2.83 study [R10] reports 10,516 refined candidates, with 9,288 retained, 1,168 set aside and 60 excluded. These are screening outcomes under study rules. They do not establish a count of distinct clinical capabilities or a gold standard for the typology. The earlier exploration of EDAM operations likewise needs a pinned release and reproducible counting rules before quantitative reuse.


# VI · Investigations synthesized

## Facts, lookup and inference

A date of birth, once correctly recorded under a given calendar, refers to a fixed event. A primary residence can change repeatedly. Either record can be corrected. Separate the period during which a circumstance holds from the date it was recorded, the date it was retrieved and the time for which a user wants an answer.

### A clinically consequential sequence

A database query retrieves the last recorded address. A system returns it with a date. Another system presents the same string as the person's current address by assuming continuity. A third reports whether that address has been verified recently. The returned characters can coincide while the result claims differ.

This is why “fact” lost support as a GCRT. Truth, recording, successful retrieval and current applicability answer different questions. A stored result can itself be a prior prediction, rule-derived classification or recommendation. If the interesting capability is the production of the prediction, cataloging only the lookup loses the scientific contribution. Independent retrieval remains valuable where locating or selecting the recorded information is itself the task.

### What derivation by definition meant

If a local indicator is defined as the number of recorded qualifying encounters divided by the number of eligible individuals, applying that definition supplies the indicator. No hypothesis about an unrecorded event is needed to compute the ratio. A further claim that the ratio accurately reflects unmet clinical need introduces assumptions beyond the definition.

Deductions can make implicit consequences usable even when the premises already entail them. Under time constraints a person may never carry out a formally available inference. Simon's work helps explain the practical importance of this difference [S07]. Novelty to a recipient and formal novelty are separable.

An inferred state can later be confirmed. A previously confirmed state can cease to hold. A prescriptive inference may draw on explicit guidance or an opaque model. Each provides a reason to keep input-result relations, result meaning, evidence and temporal validity distinguishable.

## Measurement, numbers and unknowns

The metrological account of measurement and broader accounts of assigning numerals under rules give competing answers about nominal classifications [S10, S11]. C3Atlas should state which use it intends. The working proposal reserves measured quantity for a value attributed through measurement and tests the measurement relationship in Facet C. A measurement result can also be an estimate.

| Result | What the number means |
|---|---|
| 12 recorded administrations | A count within a defined record universe |
| 12 administrations inferred from supply | An estimate about exposure under assumptions |
| 12 points | A score on a specified scale |
| 12 units planned | A specification of an intended amount |
| 12 as a local patient code | A designation with no implied magnitude |

Quantification is a broad organizing idea. An estimate targets an unknown. Precision of display cannot establish whether a number is an estimate. An agreed repayment of $100 in twenty minutes is exact as an obligation. Whether the person will actually repay it on time is uncertain. Rounding the amount for a display would change its expression. It would not create uncertainty about the amount agreed.

### When a result changes identity

A measured concentration and a model-based estimate may refer to related targets. Identify the specimen, interval, reference conditions and quantity. Determine whether the claimed meaning includes observation, reconstruction or projection. If a difference survives the removal of method names, it may belong in the CIS or CRS.

An estimate of a population mean, a prediction for an individual and a measure of uncertainty about a fitted mean may all use the same units. A declared target matters more than the number of decimal places. A numeric result is too broad a type to preserve these differences.

## Prediction has more than one clock

Cox's distinction between estimating a parameter and predicting an unobserved random variable helps explain the overloaded vocabulary [S55]. Imagine measurements for many people with similar characteristics. The mean in that population is an unknown feature of a model or population. A particular person's unobserved measurement can differ from that mean even if the mean is known exactly. Uncertainty about the latter includes variation among people.

Clinical prediction literature accommodates both diagnostic and prognostic settings [S09]. Forecasting emphasizes outcomes beyond a forecast origin [S45]. Preserve both uses. A prediction can concern a state that already exists. The future event in that case may be its ascertainment.

| Clock | Question to record |
|---|---|
| Information cutoff | What information was eligible for use? |
| Reference or forecast origin | Relative to what point is the target past, present or future? |
| Target time or interval | When does the circumstance hold or the event occur? |
| Ascertainment | When does information about the target become available? |
| Computation | When was this result actually produced? |

Retrospectively rerunning a model with only the information available at its original forecast origin can still yield a forecast relative to that origin. Whether the evaluation avoided later information is a separate scientific question.

### Terminological consequence

Forecast prediction remains a useful deliberately qualified candidate. Present-state prediction and retrospective prediction preserve other scientific uses. “Present-state estimate” can fit when the target is an unknown quantity now. Predicting the result of tomorrow’s assay can differ from estimating today’s underlying state. The proposed distinction follows the target, even where the evidence and numerical answers coincide.

## Diagnosis, recognition and matching

Recognition names a family of activities. A note-processing pipeline may locate a phrase, assign a semantic category, normalize it to a concept, establish negation and link it to an individual. A mention of a disease in a relative is different from an assertion about the patient. The text span, normalized code and assertion may have separate consumers.

### Three referents in record linkage

An identifier may designate a record. The record describes a person. Two records may describe the same person even when their identifiers differ. A linkage computation may establish only a candidate correspondence or weight of evidence. It need not reveal who the individual is [S49].

Identification therefore needs qualification. Entity identity assertion, same-person finding, correspondence, match score and assigned identifier each represent a different answer. A matching algorithm used to assemble paired study groups may establish a new pairing without asserting shared identity.

### Detection and diagnosis

A detection finding concerns a specified observation process. Presence concerns the phenomenon. Fidelity requires a reference and a performance question. A differential diagnosis can be an unordered candidate collection, a ranked collection or a collection with individual probabilities. Preserve what the returned result states without silently adding ranking, exhaustiveness or calibrated probabilities.

Diagnosis is appropriate when the result carries that clinical meaning. Determining the cause of an equipment malfunction may share formal features but does not require extending a clinical term to every causal inquiry.

### Criteria and categories

A threshold creates regions below, at and above a boundary, or a binary partition when equality belongs to one side. A satisfaction finding concerns the predicate. A category assignment concerns membership in a classification scheme. They can coincide for a binary scheme. An automatic second record for a paraphrase would violate the distinctness test. Retain that overlap for empirical study.

## Comparators and reference populations

Many comparisons remain unintelligible until the comparator and its role are named. The alternatives include a prior observation, target, reference distribution, counterfactual, external standard and another observer. A mathematical difference can represent any one of these relations.

### Distance to a trial

Laffin, Besser and Alenghat’s SPRINT work provides a particularly useful precedent [S13]. Consider a participant profile in a multidimensional space, its distance to a reference profile, the percentile of that distance among trial participants and membership in a region of that distribution. These are distinguishable answers. Passing trial eligibility criteria cannot by itself establish representativeness or likely benefit.

The Stanford Green Button work supplies a complementary direction [S61]. A computation might locate a cohort resembling a patient and then summarize the cohort’s outcomes. The selected set, patient-to-cohort comparison and outcome summary answer distinct questions. Relevant dimensions, scaling and the reference population can change interpretation.

### Association and agreement

A pair of instruments can be perfectly correlated while one consistently reads ten units higher. Pairwise difference, mean bias, limits of agreement, correlation and a finding that a prespecified tolerance is met all deserve separate consideration [S12, S67]. The expression statistical association is preferable to association alone.

A coefficient matrix identifies a structure. Its entries may be associations, model coefficients or mappings. A correspondence between image landmarks answers which points align. A distance reports how far apart they are. A constructed matching can select one among many admissible correspondences. Retain the role of the reference and the question answered, even when all outputs share the same dimensions.

## Change, response, effect and attribution

The following arithmetic is illustrative. Assume a baseline LDL concentration of 160 mg/dL, a later observed value of 100, a prior point forecast of 95 under treatment and an estimated untreated value of 150 at the same later time.

| Answer | Computation | Interpretation |
|---|---|---|
| −60 mg/dL | 100 − 160 | Observed within-person change |
| −37.5% | 100 × (100 − 160) / 160 | Relative change from baseline |
| +5 mg/dL | 100 − 95 | Observed minus forecast value |
| −50 mg/dL | 100 − 150 | Illustrative contrast using a modeled untreated outcome |

The last row requires an account of the missing alternative outcome and the assumptions supporting the contrast. It is not an observed individual causal effect. A forecast of the treated course alone provides no untreated comparator. An average conditional effect, a forecast under a regimen and attribution of a particular event to a particular exposure are distinct targets [S15, S16, S51].

### Treatment space

For a drug product, dose, persistence pattern and horizons of 3, 6, 9 and 12 months, a vector may represent a projected course. One separately realized capability might instead identify a time to a threshold. A further result might compare alternative courses or recommend a regimen. Any assumed exposure pattern should remain visible. Whether the time horizon is a parameter or a defining constant depends on the realized capability.

### Categorized response

A change in a sum of diameters from 89 to 45 mm yields about a 49.4% decrease. A protocol-level response assignment may require additional observations [S14]. A numerical change alone does not settle every condition of that assignment. Likewise an adverse reaction score and its verbal causality category should be distinguished from an identified causal effect or a calibrated probability [S17].

## Uncertainty about what?

The central working distinction is between a result’s potential to modulate uncertainty and its explicit characterization of uncertainty. Most information may have the first property. Only some results directly express the second.

### Three different questions

A point estimate of mean change answers how much change is estimated. A distribution of future changes expresses uncertainty and variability in outcomes. An estimated standard error for the mean-change estimator describes variability in repeated estimation under a sampling model. It can accompany a particular estimate while referring to the estimator and design.

This third example exposes a subtlety in rider status. A confidence interval often targets a population parameter. A prediction interval targets an outcome. A model-specific uncertainty assessment may refer exclusively to the reliability of one previous output. All may be presented alongside a point result. Their respective referents differ [S21, S52].

### What 15% can mean

For a binary future event under a specified horizon and conditioning information, a probability of 0.15 also determines the complementary probability of 0.85. That single number can represent an entire predictive distribution. Earlier work favored probability estimate, consistent with R5's stroke example. The supplement recognized that probabilistic forecast may be equally warranted. This is a live classification conflict.

An event occurring does not alone refute a 15% forecast. A proper scoring rule can score a forecast and outcome pair. Calibration concerns agreement between probabilities and outcome frequencies over appropriate sets of forecasts [S22]. A thresholded category and a recommended action involve yet other meanings.

### Terms to safeguard

Ordinary likelihood can communicate how likely an event is. Statistical likelihood describes support across parameter values for given data under a model. A p-value, a threshold-based significance finding, an effect size and a judgment of practical importance are separate answers [S20, S21]. These are antecedents to 12C.1c. That investigation remains open.

## Decisions, advice and economics

Flynn’s theory treats advice as an information object targeted at an unmade decision [S06]. An estimate can function as advice when intentionally directed at that decision. A recommendation explicitly favors a course. A formally selected course can constitute a decision within a model even if execution or authorization remains elsewhere.

| Information conveyed | Candidate result |
|---|---|
| Courses available | Alternative set |
| Courses satisfying constraints | Feasible set |
| Comparative ordering | Ranking |
| Relative urgency or claim on attention | Priority assignment |
| Favored course | Recommendation |
| Course selected under decision authority or rule | Decision or selection |
| Best admissible solution for a specified objective | Optimal solution |

Consider the difference between a computer presenting alternatives, narrowing the list, suggesting one and making a selection. The automation framework distinguishes these arrangements [S03]. A person can retain a veto. Subsequent physical or software action remains outside the agreed boundary.

### Economic analysis

Expected cost under each option, incremental cost, expected utility, net benefit and the best choice given an objective can be separately useful. Value of information concerns expected improvement in decision value from resolving uncertainty under a specified decision model [S31, S64]. Information that greatly improves predictive precision might never change the preferred option. A small gain near a consequential boundary may matter substantially.

The broader advice literature includes behavioral advice taking, expert judgment and learning from experts [S30, S66]. A formal expert in a learning algorithm may be a prediction rule. A clinician's elicited judgment may supply a prior. The prior, posterior and action selected with a loss function deserve distinct descriptions. The earlier multidisciplinary advice review still merits bibliographic recovery beyond the anchors in this volume.

## Logic, procedural knowledge and modality

A reasoner can return an entailment finding, a set of inferred memberships, a consistency finding, a witness, a counterexample or a proof. The truth of a proposition in a world, derivability in a formal system and availability of evidence in a record have different conditions.

### Missing and conflicting evidence

Under an open-world interpretation, failure to entail P leaves open whether its negation follows [S42]. In a consistent theory, one can ask whether P follows, its negation follows, or neither follows. When sources conflict, retain both supports if that is what the computation reports. Classical entailment over inconsistent premises requires separate treatment. A four-state evidence record is not automatically an implementation of a particular paraconsistent logic.

Fuzzy membership of 0.7 indicates a degree of membership under a specified function. A 0.7 probability of membership concerns uncertainty about membership. A possibility measure has its own semantics. Common range does not license substitution [S26].

### Procedures

A checklist can yield steps completed, omitted, pending, overdue, permitted next or required next. A formal pathway and an execution trace support further results such as deviation, elapsed time and conformance. BPMN, CMMN and DMN supply complementary representations of process, case and decision knowledge [S43, S57, S58]. A computed next step is informational. Carrying it out lies beyond the boundary.

### Modality

A result about what occurred differs from one about what is possible, necessary, permitted, prohibited, obligatory or intended [S60]. State the governing constraints, rules, actor and time. Absence of permission in documentation may be insufficient to establish prohibition. A predicted course may be neither desired nor intended. A recommended action may remain optional. Preserve these distinctions in the CRS until the independent value of a modality facet has been tested.

## Retrieval, synthesis and generated objects

Information retrieval supplies several different computational products [S32]. A user’s need, its formulation as a query, the documents returned and the assessed relevance of each document can all differ. In clinical research, a computable cohort definition, an executable query, a patient set and a ranked list of candidate patients have different prospective consumers.

### A sequence worth decomposing

A search extracts medication mentions. A normalization process identifies ingredients. A rule combines overlapping intervals. Another computation counts days covered. An interpretation evaluates adherence against a stated rule. A narrative summarizes the findings. A user may view the sequence as a single report. A researcher may reuse only the period construction or the count.

Extraction can preserve assertions already present while changing accessibility. Transformation may preserve meaning across representations or can discard information. Aggregation reduces a collection according to a specified operation. A summary selects and compresses. An integrated interpretation can add a conclusion that no individual constituent expressed. Merely including several variables is insufficient to establish synthesis as a distinct result type.

### Models and queries

A fitted line can be the computational result sought. Its coefficients, a representation of the function, a prediction using the function and an assessment of fit can be different results. A newly constructed model can establish the means for subsequent capabilities. Evidence of building a model alone does not demonstrate every possible subsequent clinical use.

A generated query raises the same issue. The resulting specification can make another computation possible without having performed it. C3Atlas can register meaningful abilities to produce specifications without hosting executable software. Provenance may relate the resulting objects to their creation process and later use [S28, S56].

## Reliability, time and explanation

### Reliability and validity

Ask what varies, what remains fixed, and what reference is used. Repeated assessments under the same conditions, assessments across sites, agreement between raters, closeness to a reference and stability under perturbation answer different questions. Construct validity can draw on predicted patterns of relationships across measures [S48, S67]. That pattern of evidence does not substitute for the identifying assumptions of a causal contrast.

Computing a performance measure is within scope when realized and clinically relevant. Assigning a quality grade to every capability is outside the project’s evaluatively neutral role. Name whether the result concerns an implementation, an instance, a dataset or a family of exercises.

### Computing when to compute

A result can be current for a time, due for reassessment or superseded. A recommended next computation time, a recurring interval, a trigger condition, an observed drift statistic and a decision to recalibrate are different products. Davis and colleagues provide an empirical example of work on calibration drift to inform model updating [S19]. Detecting drift, refitting parameters and deploying a model are distinguishable.

### Explanation

An instance-specific explanation can tell a consumer how this result arose. Feature attribution identifies contributions under a defined attribution scheme. A justification supplies reasons to accept a conclusion. Evidence provides relevant observations or studies. Provenance records lineage. None by itself establishes the truth of every other account [S33, S56].

An implementation can be inscrutable to a user, undocumented to a curator, or incapable of supplying a faithful explanation of the requested kind. These statements differ. Absence of accessible explanation is insufficient grounds for concluding that explanation is impossible. Register the realized explanatory output if it exists. Do not require universal explainability as a gate to inclusion.

## Mathematical form, units and generality

Specify the estimand, the quantity or contrast of interest, separately from the estimator, the rule used to estimate it, and the estimate obtained. A method describes an approach. An algorithm supplies steps. An implementation realizes those steps. Where a formal definition constitutes the intended result, preserve it even when the mechanics remain opaque [S34, S55].

### Units and transformations

Converting 1.25 g to 1,250 mg changes representation of the same mass. Reporting 1.3 g after rounding loses the ability to recover the initial value. Converting mass concentration to amount concentration requires the identity and relevant molar mass of the substance. An affine temperature conversion treats an absolute reading differently from a temperature difference. Calendar months are not fixed durations in days.

A probability, odds, count, standardized score and volume fraction may lack an ordinary physical unit. Their interpretation remains essential. A fraction of 0.15 and a percentage of 15 can be equivalent. Odds of 0.15 describe something else. Unit syntax helps with representation [S54]. It cannot determine which quantity was intended.

### Structure and generality

A curve is a function over an index. A trajectory may be a finite sequence of time-value pairs. A distribution represented by a matrix can contain dependence that a set of marginals loses. A graph may represent clinical relations or computational dependencies. A system of equations may specify a model without supplying a unique solution.

Treat a horizon supplied as a variable input differently from a capability realized for one fixed forecast window. Avoid manufacturing a separate record for every conceivable parameter value. Subsumption is a relation between more and less specific descriptions. It does not guarantee that two implementations are interchangeable. Test whether a restriction changes clinical meaning, available inputs, evidence of realization or only an invocation value.


# VII · Design principles

## Rules that protect the work

These operational formulations consolidate the investigation. Their authority varies as recorded in Appendix C.

### Preserve the object

Describe what can be produced from what information. Record a result’s essential semantic commitments before attempting broad classification. Keep realization, clinical relevance and distinctness visible. The inability to classify an otherwise adequate record is a research finding.

### Add information economically

A proposed distinction should help users answer a question that existing fields, external domain terminologies and simple representations answer poorly. Test the benefit across many capabilities. A rare distinction can still matter if confusion would be consequential. A distinction important to a single subject often belongs in the CRS.

### Make disagreements explicit

When rival traditions use the same word differently, state the alternatives, the selected meaning, the reason and what remains excluded. Preserve alternative labels for search. Avoid disguising an unresolved conceptual dispute as a settled synonym relationship.

### Preserve direct meaning

Record the referent, comparator, time, modality and scope when they change what is said. Distinguish what the result indicates from what a consumer may infer, decide or do. Treat clinical use as evidence about intended meaning without imposing the curator’s judgment on that use.

### Permit development

Test candidate categories against difficult cases, including apparently routine ones. Record ambiguous cases and missing information. Revise type assignments independently of identity. If investigation uncovers a mistaken identity, repair the CIS or CRS under the applicable curatorial process. Preserve the reason for any split or consolidation.

### Avoid speculative inflation

Do not multiply entries by vendor, formula, patient, parameter value, execution, display field or graph path. Likewise do not collapse separable clinical meanings merely because the underlying operation is simple or commonly bundled. Registration concerns the accomplishments actually realized.


# VIII · Characteristics of division

## Why the four facets were selected

The experimental selection balances differences useful to human readers with descriptions that can support automated comparison. The original letters remain stable to keep the investigation traceable.

| Facet | Governing question | Example of a difference |
|---|---|---|
| A · General Computational Result Type | What general type of information does the CRS represent? | A forecast, a recommendation or a category assignment |
| C · Input-Result Relationship | How is the stated result related to the supplied information? | Extracted assertion, comparison or consequence of rules |
| D · Computational Order | What is the principal subject matter of the result relative to computation? | Patient treatment or selection of a computation |
| G · Computational Result Structure | What abstract organization of values expresses it? | Scalar, tuple, sequence or graph |

Facet C is particularly vulnerable to becoming a disguised description of method. A curator can see that two specified observations are compared without knowing how a service implements that comparison. A proprietary result may support no further characterization. Do not infer a hidden method from a name.

### Other properties retained for investigation

B concerns epistemic characterization. E concerns temporal orientation. F concerns modality. H concerns the referent. I concerns rider relationships. J concerns decision role. K concerns consumers. L concerns domain. These are working descriptions of alternatives carried forward from 12B, without approved definitions.

Each may ultimately belong in a definition, an input or result specification, a graph relation, a usage profile or refinement. The burden of proof is a recurring information need and an intelligible, reproducible assignment rule. The absence of a dedicated facet need not erase a distinction.


# IX · The four-facet experiment

## Where independence succeeds or fails

**Test with findings only. No assignments adopted.** The following is a new reconstruction for analysis. It is not a transcription of an earlier table.

| Example | A candidate | C candidate | D | G candidate |
|---|---|---|---|---|
| Recorded encounter count | Count | Enumeration | First | Integer |
| Change in measured level | Change | Temporal comparison | First | Signed quantity |
| Estimated future change | Forecast or change | Comparison to baseline | First | Signed quantity |
| Preferred regimen | Recommendation | Evaluation of options if stated | First | Structured object |
| Preferred risk calculator | Recommendation | Selection among capabilities | Second | Reference |
| Preferred selector of risk calculators | Recommendation | Selection among selectors | Third | Reference |

### Findings

The last three rows show why order adds information. Their general result can remain a recommendation while the subject changes. The first two expose possible duplication. If enumeration follows necessarily from count, recording both may add little. If an estimated count and a counted collection need discrimination, C may contribute something after all.

The third row exposes a conflict inside A. The result can be a change and a forecast. A scalar structure resolves neither meaning. A forced choice might suppress the answer needed by someone seeking all forecasts or by someone seeking all changes.

### How to test the conflict

Create matched sets holding the target fixed while changing its epistemic characterization. Then hold the characterization fixed and change the target. Ask two curators to describe the result before naming a category. If disagreement arises because they infer different targets, repair the examples first. If they agree on the target and consistently need both descriptions, a separate property deserves a trial.

Do not treat the presence of repeated text values in the current template as proof that the conceptual problem has been solved. A set can store two labels without expressing why those labels coexist.

## The unresolved role of Facet B

**Cross-classification test with findings only.** Each cell is a conceivable answer to a research question. Evidence of actual realization is required separately.

| Target | Based on observed records | Estimated for an unknown | Forecast for a later period |
|---|---|---|---|
| Count | Recorded events last year | Unrecorded events last year | Events expected next year |
| Change | Difference between two readings | Change in underlying state | Expected change by six months |
| Association | Sample association | Population association estimate | Forecast of association in a future cohort |
| Agreement | Observed concordance | Estimated population agreement | Expected agreement after a change |

These columns overlap. A forecast may itself be estimated. Observed sample association may serve as an estimator. The trial supports differentiation of target and characterization while exposing the weakness of a simple observed/estimated/forecast partition.

### Alternatives to compare after 12C.1c

1. Keep qualified types in A. This supports familiar labels but creates repeated combinations and difficult precedence questions.
2. Separate target and epistemic characterization. This permits recombination but requires a defensible characterization scheme.
3. Preserve target in A and use CRS qualifications for reference time, information basis and uncertainty. This minimizes mandatory structure but may weaken discovery.
4. Permit multiple explicitly related descriptions. This may represent reality well but requires rules governing how consumers interpret the combination.

Compare these designs against identical cases, information requests and curatorial conditions. Count unresolved collisions, unsupported assumptions, equivalent labels and lost queries. Consider the cost of missing information. Keep the original four-facet version as the comparison condition until a decision has been made.


# X · Result terminology

## Candidate families and boundary questions

These are research groupings for reading the vocabulary register. They have no standing as top-level classes.

| Family under review | Main question | Boundary needing protection |
|---|---|---|
| Quantities and estimates | How much or how many? | Counted universe versus underlying unknown |
| Predictions | What unobserved outcome is characterized? | Target time versus time of discovery |
| Identity and designation | Which entity or which assigned designation? | Entity, representation, identifier and linkage |
| Findings and categories | Does a condition hold or which class applies? | Phenomenon versus observation process |
| Relations and comparisons | How do the objects relate? | Direction, comparator, time and scale |
| Uncertainty and evidence | What is uncertain or supported? | Target uncertainty versus appraisal of another result |
| Decisions and procedures | What may, should or will be selected? | Permission, recommendation, decision and implementation |
| Constructed results | What specification, set or model has been created? | Informational product versus side effect |
| Evaluation and explanation | What does the appraisal or account concern? | Performance, explanation, provenance and justification |

### A proposed concept description

For each candidate, supply a preferred name, aliases, a definition in ordinary language, a generalized information request, the direct answer, the relevant formal foundation, inclusion and exclusion examples, neighboring terms and a scholarly rationale. Record the precise competing conceptualization where appropriate.

This information can live once in a typology concept definition. Millions of Basic records could refer to it. Per-record facts, such as the population actually targeted or the exact cutoff used by one institution, remain in the record or its linked specifications. The proposed concept description is a research instrument and carries no template requirement.

## Identifier minting deserves its own case

The question “What will this entity’s identifier be within the scope of this minting capability?” is unusual. It can be answered by conferring a designation. A person may have several local identifiers. A newly assigned identifier can designate the person, a specimen, a record, a study, a model, a version of a model or one exercise of it. The entity type and scope matter as much as the value.

### A possible separation

| Information returned | What a consumer can conclude |
|---|---|
| Candidate identifier | A proposed value exists |
| Assigned identifier | A value designates the entity under a stated authority |
| Assignment confirmation | An assignment event succeeded under stated conditions |
| Previously assigned identifier | An existing designation has been obtained |
| Correspondence | Two designations have a stated mapping |
| Validity finding | An identifier meets specified criteria |

FHIR distinguishes namespace and value. DICOM provides a scope for assigning unique suffixes. Persistent identification scholarship also directs attention to management across time [S27, S38, S39]. A syntactically valid value need not already be assigned. Local uniqueness does not imply global uniqueness.

### Why refinement may pay off

Seek the identified object, authority, namespace, lifetime, version specificity, reuse and reassignment policies. Ask what happens if the same input is submitted twice. Determine which properties are constitutive of the assignment, which are promised by a service and which concern implementation. A generator may depend on allocation state even when that state is invisible to its caller.

The proposal to call some outputs constitutive computational results remains exploratory. An assignment may help create the relationship it represents. Similar issues arise in study allocation and new model specifications. The critical business need is relevant to inclusion, even where no person formulated an explicit information request.


# XI · Qualification and formal foundations

## Names should carry the necessary distinctions

Prefer expressions naming the information obtained. Permit three or more words when the added words establish the referent, claim or interpretation. The user’s example “entity identity assertion” prevents conflation with the entity and its identifier. Appending assertion to every name would dilute its usefulness.

| Earlier expression | Preferred direction for testing | Why |
|---|---|---|
| Informational accomplishment | Computational result | Consistency with project vocabulary |
| General computational purpose | General Computational Result Type | Separates represented information from its use |
| Prediction | Forecast prediction, where appropriate | Makes the future target explicit |
| Determination | Criterion satisfaction finding or another qualified result | States what was established |
| Detection status | Detection finding | Separates process outcome from completion and fidelity |
| Association | Statistical association | Excludes unrelated uses of association |
| Identification | Entity identity assertion or assigned identifier | Preserves different claims |
| Classification | Category assignment | Names the resulting membership |

### A test of conceptual commitment

For a result named likelihood, ask whether it expresses event probability, relative support under a statistical model, or an ordinal verbal assessment. For a result named risk, ask about endpoint, time horizon, conditioning and scale. For a result named score, ask what the score represents, what values are permissible and whether a category or action is embedded in its definition.

Names are aids to communication. A readable label cannot substitute for a definition where established disciplines disagree. Preserve a qualified scientific meaning alongside familiar search terms. Avoid language that leads an agent to treat an informal expression as a mathematically constrained quantity.

## The logical basis of findings

A phenomenon may admit two mutually exclusive states while a computation can return affirmative, negative or indeterminate findings. An explicit indeterminate finding can be useful evidence that an assessment occurred. It need not imply that the phenomenon occupies a third state.

| Support for P | Support for its negation | Evidence configuration |
|---|---|---|
| Yes | No | Affirmative only |
| No | Yes | Negative only |
| No | No | Neither |
| Yes | Yes | Conflicting |

The table is a test of distinctions only. The four configurations are motivated by Belnap–Dunn work [S25, S53]. A three-valued answer may collapse the last two rows. A clinical record with contradictory allergy assertions and a chart containing no allergy statements illustrate the cost of that collapse.

### Three separations

An enumeration of three answers supplies a value space. A logic must also determine behavior under operations such as conjunction and negation. Clinical Quality Language provides a relevant precedent for three-valued operations [S40]. Its null semantics should not be equated automatically with an explicit indeterminate observation.

A failed computation, unavailable input, inapplicability, absent value and completed indeterminate finding require separate treatment [S41, S44]. A system may successfully compute a report that another process failed.

A procedure may have many states including planned, active, suspended and complete. Membership in any one of them can support a separate yes/no/indeterminate finding. The word status cannot mandate one universal number of values.

### Direction for the supplement

Test predicate satisfaction, set membership, equivalence, order, distance, cardinality, probability, optimization and logical consequence as possible foundations of type definitions. Specify when formal properties actually hold. A similarity score called a distance may violate symmetry or the triangle inequality. An ordered list need not express preference.

## Facet G and programming-language types

Programming-language theory offers elementary values, constructed types and constraints [S29]. Clinical languages supply examples such as quantities, intervals, lists and tuples [S40]. A useful structural vocabulary could allow a small number of constructors to express many combinations.

| Abstract expression | Possible clinical content | What remains unspecified |
|---|---|---|
| Integer | Count or assigned code | Whether arithmetic is meaningful |
| Real in [0, 1] | Probability, fraction or membership grade | Governing semantics |
| Set of identifiers | Selected cohort | Selection condition and authority |
| Sequence of pairs of time and quantity | Trajectory | Observed, reconstructed or forecast |
| Matrix of real values | Pairwise associations | Relation, reference and ordering |
| Record with value and unit | Quantity | Which quantity was measured |
| Alternative of finding or failure | Typed service response | Clinical content of successful branch |

### Three levels

General result semantics answer what the information means. Abstract structure describes the organization of values. An implementation representation such as a floating-point format or JSON string determines how they are encoded. A mathematical real need not be exactly representable as a machine value.

A distribution can be represented by parameters, samples, a density function or a table of probabilities. A vector can be serialized as an array. A scalar can specify a full Bernoulli distribution. These examples challenge the assumption that every structural expression should be a coordinate category.

### Research implication

Try a compositional grammar in a separate exercise. Permit constrained values, optional fields, collections and nested structures. Test preservation of ordering, ties, multiplicity, dependence and missingness. A flag that a count permits a negative value could reveal an error in a description or a mislabeled net change. Such a check concerns descriptive consistency. It cannot establish scientific validity.


# XII · Composition and order

## Graphs, Panels, riders and computational orders

The following distinctions prevent several superficially similar relationships from being treated as one.

| Relationship | Governing question |
|---|---|
| Information dependency | Can this result supply information required by another capability? |
| Execution dependency | Must this specific implementation run before another? |
| Panel membership | Are these particular capabilities jointly needed for a recurring task? |
| Rider relationship | Does the additional result concern only another result? |
| Computational order | What is the computation principally about? |
| Profile | What capabilities are associated with an actor or environment? |

A Graph can describe potential information flow without mandating execution in a fixed sequence [R6]. A Panel has determinate membership. An “any one of three eGFR calculations” condition expresses alternatives, unsuitable for a single Panel. Different established collections can support the same task [R7].

### Correcting an earlier shortcut

R5 uses the subject matter of the result. A patient treatment recommendation remains first-order even if it consumes ten previous results. A recommendation identifying which first-order calculations to run, in what priority and how often, is second-order. A recommendation selecting among the selectors is third-order. An entire EHR as input does not raise the order by itself.

This correction supersedes an earlier shorthand that placed a menu of patient-specific computations at third order merely because it followed several computations. Order is also independent of algorithmic complexity, human oversight and the number of nodes in a graph.

### A consequence for users

A single information system can offer several first-order results, second-order advice concerning which ones matter and a display policy choosing what to show. A profile describes support for those capabilities [R8]. It cannot establish that all were exercised for a given patient.

## Riders and the limits of decomposition

The user's proposed rider gives additional information exclusively about a previously computed result. A broader proposal allows one or more other results, including concurrent production. Retain both wordings until the temporal and plurality questions are decided.

### Test the referent

An identifier minted exclusively for a particular forecast is a strong rider candidate. An identifier for the patient described by that forecast has a different referent. An explanation of a particular result can qualify. A population-level performance study of its model may instead concern the model across exercises.

A confidence interval may be a reusable companion to an estimate while targeting a parameter. An estimated standard error may describe a sampling distribution. An assessment of the integrity of one reported result has a different target again. Preserve separate capability candidates while recording the exact claim before applying rider status. Exclusivity concerns what is conveyed. Additional inputs may be required.

### Four sources of apparent unity

Presentation unity means several results appear in one view. Structural unity means they share a data object. Computational unity means they come from one invocation. Semantic unity means a result conveys an integrated meaning. Only the last directly addresses whether a distinct integrated result exists.

A multistage computation can deliver one scalar. A single retrieval can deliver a compound object. A recommendation may follow parallel benefit and harm forecasts, an eligibility finding and a comparison. A separate combined interpretation may be valuable. No rule requires a record for every arithmetic step, nor must internal stages be visible to establish the final capability.

A practical question is whether a general capability can serve as a rider only in some arrangements. If so, a qualified relation between records or exercises is preferable to a permanent class membership. This remains open.


# XIII · Findings from tests

## What the earlier experiments established

**All classifications on this page and in the two earlier tables are tests with findings only. Nothing in them was adopted as a typological assignment.**

### Part 12C.1a Supplement, section 14

The experiment tested qualified result names and the four facets. The recoverable finding of greatest consequence is the single probability that can represent both an estimated quantity and a complete binary forecast. A label forced into one of those meanings can lose another legitimate interpretation. Terms such as forecast prediction preserve a temporal commitment, yet they do not resolve whether probability is itself a separate type.

### Part 12C.1b, section 18

The experiment extended the difficulty to relations. A change, location, association or agreement can be observed in data, estimated for a target or projected into the future. The distinction between a comparison and the reference used for it matters. Relationship categories can duplicate what C records. D appeared comparatively independent. G was mixing semantic spaces and constructed structures.

### Later reflections

Tripartite findings, conflicting evidence, identifier assignment and multistage composition exposed new boundary cases. The preferred direction is qualified result names. The emerging proposals concerning formal foundations and a compositional G have not yet received an architectural decision.

### What is missing

Exact cell contents, omitted examples and original row order are unavailable in the recovered record. They have deliberately not been recreated as history. Appendix E creates a fresh regression set. If the original tables become available, preserve them in a dated supplement, align their cases with this set, and retain any disagreements. The original history must remain distinguishable from later reinterpretation.


# XIV · Basic and Refined records

## Implementing restraint

R4 and R11 define typological classification as optional, repeated intelligible text with cardinality 0..* and JSON-LD set semantics. An author or curator can revise it after inclusion. No new required element, sequence convention or technical schema is needed for the current investigation.

### Worked authoring example

Consider a hypothetical report of estimated change in a concentration six months after a specified regimen begins. A plausible capability name mentions the clinical target and horizon. The CIS identifies baseline information, regimen and other information actually required. The CRS states the target quantity, baseline reference, sign convention, time and exposure assumption. The evidence field must point to a real demonstration before inclusion.

If a curator cannot decide between forecast and change, retain the CRS and record the classification issue in research notes. If treatment comparison is absent, avoid calling the result a causal effect. If a separately documented category is returned, examine its threshold and independent meaning. This example is intentionally incomplete as an inclusion record.

### Refinement opportunities

A proposed interpretation element could state what follows from the result, what remains unestablished, intended comparator, uncertainty semantics, reference population and circumstances under which a direct interpretation changes. It should avoid general quality judgments. High-use identifier assignment, uncertainty, model construction and recurrent selection capabilities offer promising test cases.

The vocabulary could eventually use identifiers for qualified concepts, versioned definitions, broader relations and scope notes. A machine-readable scheme must be tested for independent utilization, compatibility with JSON-LD and preservation of relations. No commitment to a particular ontology language follows from this report. The Basic authoring process can continue in parallel.


# XV · Research hypotheses

## Scale, attention and the clinical role

The project lead estimates that roughly ten million records might be useful today, with at most about 5% receiving extensive refinement. Five percent at that scale would mean 500,000 extensively refined records. These are planning conjectures. They do not estimate how many records meet the much lower formal threshold for Refined status.

### How to test scale

Expect multiplicity from treatment products, combinations, doses, comparators, treatment histories, outcomes and horizons. Sample realized capabilities across domains, then adjudicate semantic duplication and parameterization. A Cartesian product of possible values would overstate the count. Estimate the long tail from independent datasets containing both frequently exercised and rare historical capabilities. Keep frequency of use distinct from frequency of curation.

### Human and machine consumers

Meehl, Dawes and colleagues, Bishop and Trout, Simon and Coiera motivate investigation of limits on human prediction and attention [S50, S23, S24, S07, S35]. Formal prediction can exploit restricted information systematically. The evidence does not establish that every automated clinical judgment will outperform every expert or that ultimate authority must shift.

The project lead anticipates many interconnected computations feeding a small number of human-facing results. “Human at the action-behavior boundary” was proposed to avoid confusion with edge computing. The phrase remains open. Decisions about what to display and what to automate may themselves require computation [S36].

Possible consequences include greater patient self-management, narrower domains of human advice, less human ability to reconstruct reasoning, and renewed attraction to unscientific accounts. These are hypotheses to investigate independently, including counterexamples involving trust, expertise and access. The project lead requested that early LLM advice comparisons play no central role in the argument. Attribution of motives to study authors is outside the evidence base here.


# XVI · Development roadmap

## What should happen next

### 1 · Complete Part 12C.1c

Work through event probability, statistical likelihood, probability distributions, distinctions among kinds of uncertainty, significance findings and effect magnitude. Require a direct answer sentence and a stated target for each example. Include diagnostic probability, forecast risk, population risk estimates, distributions over parameters and uncertainty about another computational result.

### 2 · Complete the proposed supplement

Investigate logical and mathematical foundations. Compare a finding’s possible values with the logic governing their combination. Include open and closed worlds, inconsistent sources, predicates, equivalence, ordering and formal constraints. Treat the supplement as a proposal from the latest reflection, pending subsequent direction.

### 3 · Decide the next architecture experiment

Review A/C overlap, the case for B, the relative independence of D and the possibility of a type grammar for G. Use the same cases in every design. Record which questions become easier, which distinctions disappear and what evidence a curator needs.

### 4 · Finish the coverage work

12C.1d addresses selection, ranking, prioritization, recommendation, decision, optimization, permission and obligation. 12C.1e addresses retrieval, extraction, transformation, aggregation, synthesis, generation, interpretation, explanation and evaluation. Then assemble the candidate vocabulary in 12C.2 and simplify it in 12C.3.

### 5 · Move to empirical evaluation

Part 12D tests prototype records, new Basic records and deliberately difficult examples. Part 12E addresses application in Basic and Refined records. Before issuing a formal experimental release, revisit the original brief’s requirement for a proposed and agreed Starting Position. Scope any repository and tooling changes separately.

Consolidate again after 12C and after empirical testing. Preserve superseded concepts and the reasons for revisions.

## A practical evaluation protocol

This is proposed research design. It was not executed as part of consolidation.

### Build comparison sets

Use the complete prototype as one convenience set. Add independently documented Basic candidates spanning practice, research, statistics, workflow and operations. Add deliberately matched pairs differing in one property. Keep constructed boundary examples separate from realized cases. Use an unseen set for the last evaluation round.

### Separate two tasks

First ask curators to identify the result units, meaningful inputs, target and comparator without labels. Compare their proposed splits and groupings. Next give them agreed units and have them independently assign each facet, with a reason and option to abstain. This reveals whether disagreement concerns granularity, insufficient information or terminology.

| Measure | Useful denominator or safeguard |
|---|---|
| Coverage | Eligible units with enough evidence, alongside all units |
| Collision | Units fitting multiple coordinate categories under the trial rules |
| Abstention | Record missing evidence separately from absence of a category |
| Agreement | Report raw agreement, category frequencies and suitable chance correction |
| Information gain | Competency questions newly answerable beyond the CIS and CRS |
| Burden | Time, source lookups and disputed assumptions per record |
| Stability | Assignments retained after paraphrase or a change of implementation |

### Protect the result

Cluster related outputs from the same software family when assessing generalization. Review disagreement before revising definitions. Maintain a dated record of exact definitions and decisions, then retest. Set adoption thresholds prospectively once pilot distributions and intended use are understood. A high agreement rate for one overbroad category would be of little use.


# XVII · Conclusions

## A baseline for continuation

The most stable gain is the separation of capability identity from the evolving account of its type. Clinical subject matter, software boundaries, mathematical form, downstream use and computational method all provide clues. Each can also obscure the meaning that a person or agent actually needs.

The current baseline supports Basic record development. It gives investigators a language for documenting disagreements without forcing premature resolutions. It preserves the core scientific challenge of developing a vocabulary general enough for reuse and precise enough to expose meaningful differences.

### What can already be done

Curators can state the direct result, distinguish it from its consequences, specify important comparators and times, identify separable outputs, and record uncertainty about classification. They can keep domain labels and software identifiers from substituting for semantic identity. They can investigate dependencies, rider candidates and recurring Panels.

### What cannot yet be claimed

There is no final hierarchy, complete coverage estimate, empirically validated classification protocol, fixed number of facets or approved mapping from old prototype labels. Publication of this report does not change the project vocabulary. The classification work remains open to correction by real records.

### A test of preservation

Give the next investigator the example of a 15% forecast, its categorical interpretation, an interval, an identifier and an advisory conclusion. Ask what each describes, which inputs matter, which components merit independent investigation, what belongs in a Panel and what additional facts would establish rider status. A productive answer will distinguish settled principles from the questions that require further evidence.

The remaining appendices are working instruments. Their identifiers belong to this report only. They can be used for issues and revisions without creating new C3Atlas codes.


# A · Investigation register

## Parts 1–8A · From identity to advice

The register identifies research topics by their recoverable content. Titles are condensed locators. “Investigated” means discussed, with conclusions subject to the status register.

| Part | Investigated question | Gain or unresolved issue |
|---|---|---|
| 1 | Capability granularity | Probability, category and recommendation may require three records. Preserve panels. |
| 2 | Classification theory and general result types | Distinguish meta-characteristic, characteristic of division and category. |
| 3 | Facts, lookup, calculation and inference | Separate what was recorded, what holds now and what is inferred. |
| 4 | Measurement, quantification, calculation, estimation, prediction | Identify the target and the relevant time. Calculation includes mathematical objects. |
| 5 | Classification, recognition, diagnosis and detection | Distinguish entities, identifiers, candidate sets and observation findings. |
| 6 | Comparison, matching, change, association and effects | Record comparator roles. Subtracting baseline does not isolate treatment effect. |
| 6A | Information, knowledge and relations | Preserve fallibilism and investigate input-first discovery. |
| 7 | Probability, uncertainty, significance and magnitude | Identify uncertainty’s referent and separate statistical evidence from importance. |
| 8 | Recommendation, selection, decisions and value of information | Decision as a computed result differs from downstream usefulness. |
| 8A | Advice across disciplines | Targeting an unmade decision can confer an advisory role on diverse information. |

### Connection to the original brief

The brief calls for a principled investigation before any extensive classification. The sequence above expanded the scientific foundations. The original ten matters are not reconstructed verbatim. Part numbers identify the actual investigative sequence available for resumption.

## Parts 8B–11H · Extending the scope

| Part | Investigated question | Gain or unresolved issue |
|---|---|---|
| 8B | Health economics | Cost, value, utility and chosen action warrant separate scrutiny. |
| 8C | Expert judgment and Bayesian reasoning | Separate elicited prior, posterior, judgement and decision. Revisit Downs [S62]. |
| 8D | Fuzzy logic and related formalisms | Degree of membership differs from probability and possibility. |
| 8E | Entailment and automated reasoning | Differentiate consequence, satisfiability, proof and explanation. |
| 8F | Procedural knowledge | Distinguish permissible, completed and required steps. Procedural discussion recovered. |
| 8G | Modality | Record actual, possible, necessary, intended and normative meaning. |
| 9 | Queries and information retrieval | Distinguish query, result set, relevance and ranking. |
| 10 | Extraction through generation | Separate transformations, summaries, integrated interpretations and generated models. |
| 11A | Reliability and performance | Specify target, fixed conditions, variation and reference. |
| 11B | Reassessment, drift and recalibration | Timing recommendations and drift findings are computable products. |
| 11C | Explanation and evidence | Attribution, reason, evidence and lineage can diverge. |
| 11D | Mathematical structures | Meaning, abstract structure and encoding are separable. |
| 11E | Estimands, methods, units | Check quantity semantics, rounding and constraints before declaring equivalence. |
| 11F | Generality and subsumption | Parameter variation alone need not multiply records. |
| 11G | EDAM and related precedent | Acknowledge influence. Validate counts separately before reuse. |
| 11H | Human and machine consumption | Selection of what to present may become an important computational result. |

## Parts 12A–12C.1b · The design transition

| Stage | What it contributed | Status at this boundary |
|---|---|---|
| 12A | Consolidated scope, definitions and foundations | Reconcile project definitions against R1–R4. |
| 12B | Characteristics of division and competency questions | Four facets under trial. Multiple purposes retained. |
| 12C.1a | Measurement, quantity, estimation, prediction, determination, classification and specification | Competing interpretations remain explicit. |
| 12C.1a Supplement | Qualification and result-oriented naming | Direction accepted. Section 14 was a test only. |
| 12C.1b | Identity, detection, matching, correspondence, comparisons, change and effects | Section 18 was a test only. |
| Reflections | Minting, evidence states, composite results, formal foundations and language types | Preserve suggestions and alternatives. |
| 12C.1c | Probability and uncertainty revisited for design | Next. No completed findings attributed here. |

### Deferred work

11I concerns treatment space and its implications for scale. 11J concerns human limits and assignment of functions to people and machines. 11K concerns automated advice and authority. Other projects comparable to EDAM, and the history of compendia centered on EDAM operations, remain research questions. Defer crosswalk design. Preserve a later inquiry into programming-language types for G.

### Original deliverables still outstanding

A formal project position, experimental release, full assignment guidance, empirical prototype classification, broader evaluation, repository and maintenance decisions remain future deliverables. This consolidation supplies supporting material for those tasks. The diagnostic questions in Appendix E are a review of labels and outputs, not an empirical classification.


# B · Working definitions

## Language for subsequent investigators

| Expression | Working meaning and qualification |
|---|---|
| Clinical computational capability | Ability established by the semantic input and result kinds in R2. Use the full definition in Part II. |
| Computational result | Information produced in an exercise, or a specified kind of such information when describing a capability. State which is intended. |
| Result instance | A particular produced result, potentially identifiable and versioned. |
| CIS and CRS | Computational Input Specification and Computational Result Specification. Together express the essential semantic relationship. |
| GCRT | General Computational Result Type. A property for classification applicable across many capabilities. |
| Meta-characteristic | Governing abstraction that guides the choice of classification properties. |
| Characteristic of division | Property used to separate categories within a division. |
| Facet | A distinct line of classification intended to organize values under a selected property. |
| Direct meaning | What a result explicitly represents, including its declared context. |
| Consequential meaning | What recipients infer or do as a consequence of receiving the result. |
| Referent | Entity, population, relationship, event, result or circumstance to which information pertains. |
| Comparator | Reference against which a relation, difference, assessment or contrast is expressed. |
| Target | What is to be characterized, including relevant population, time, conditions and scale. |
| Parameterization | Exposing a variable aspect of the task as an input rather than fixing it in a specific capability definition. |
| Subsumption | A more general description includes a more specific one under stated criteria. Interchangeability requires further evidence. |

## Terms particularly vulnerable to conflation

| Expression | Boundary to preserve |
|---|---|
| Estimate | A value offered for an unknown target. Degree of precision alone is insufficient. |
| Estimator | A rule for producing an estimate from data. |
| Estimand | The quantity or contrast targeted by an estimation question. |
| Prediction | A characterization of an unobserved target. Its time relation must be clarified. |
| Forecast prediction | Prediction directed beyond the relevant origin. A proposed qualified term. |
| Likelihood | Preserve ordinary usage and distinguish the technical statistical function. |
| Uncertainty characterization | A result explicitly describing uncertainty concerning a target. |
| Advice | Information object targeted at an unmade decision in Flynn's account. |
| Rider | Proposed additional result exclusively about another result. Temporal and plurality rules remain open. |
| Panel | Determinate collection of required capabilities associated with a recurring task. |
| Order | Subject matter relative to computation. See R5. |
| Compound result | Result with distinguishable constituent information. |
| Multistage result | Result produced through several computational stages. |
| Assignment | Establishment or representation of a relation such as designation or membership. Specify which. |
| Logical foundation | Formal properties that clarify what an answer means and how it relates to alternatives. |
| Abstract structure | Organization and permitted values considered independently of a particular encoding. |
| Knowledge basis | Knowledge supporting production of the result. Optional at Basic level. |
| Evaluative neutrality | Registration and description without project judgment of quality, utility or value. |


# C · Commitments and open decisions

## Decision register · Governing choices

The identifiers below are stable within this edition. Project denotes an existing repository position. Working denotes an agreement in the discussion. Proposal, candidate, test, hypothesis, superseded, deferred and open retain the meanings in Part I.

| ID and status | Position | Rationale or consequence |
|---|---|---|
| C01 · Project | Identity depends on semantic inputs and results [R2]. | Do not identify software, execution or a result in isolation. |
| C02 · Project | Require evidence of realization and clinical relevance [R3]. | Include clinically oriented research and historical accomplishments. |
| C03 · Project | Apply evaluative and method neutrality [R2–R3]. | Quality assessment may itself be a result. |
| C04 · Project | Typological classification is optional and revisable [R4]. | Proceed with Basic records amid disagreement. |
| C05 · Project | Order follows subject matter [R5]. | Correct earlier dependency-based shorthand. |
| C06 · Project | Preserve determinate Panel membership [R7]. | Alternative input routes may require different Panels. |
| C07 · Working | Use computational result and prefer qualified result names. | Keep multiword names where they reduce ambiguity. |
| C08 · Working | Investigate separable results even in one software item. | Preserve granularity without decomposing every arithmetic step. |
| C09 · Working | Include informational selection and exclude action implementation. | Both software and physical side effects remain outside scope. |
| C10 · Working | Preserve disagreement among scientific traditions. | State which concept is used, with boundaries. |
| C11 · Working | Add general information beyond domain indexing. | Reuse clinical vocabularies. |
| C12 · Working | Keep discovery alongside communication, accounting and inquiry. | Test multiple functions with competency questions. |

## Decision register · Design under examination

| ID and status | Position | What would settle or alter it |
|---|---|---|
| C13 · Working | Use GCRT as the working name of a characteristic of division. | Check generality against real records. |
| C14 · Test | A, C, D and G, with coordinate exclusivity under trial. | Compare failures and added value. |
| C15 · Open | Whether B warrants a distinct facet. | Matched cases after 12C.1c. |
| C16 · Candidate | Forecast prediction. | Test diagnostic and prognostic language. |
| C17 · Working | Prefer statistical association when statistical meaning is intended. | Retain other forms of association elsewhere. |
| C18 · Proposal | Detection finding. | Test whether it reliably signals process-relative meaning. |
| C19 · Open | Strict prior-result rider versus broader relation. | Test intervals, identifiers and explanations. |
| C20 · Candidate | Constitutive computational result. | Examine authoritative assignment and creation. |
| C21 · Proposal | Formal foundations in concept definitions. | Test scientific clarity and author burden. |
| C22 · Proposal | Compositional description of G. | Check nested structures and competing representations. |
| C23 · Proposal | Interpretation element for Refined records. | Check added value over detailed CRS and external links. |
| C24 · Hypothesis | Ten million useful records and at most 5% extensive refinement. | Representative sampling and use studies. |
| C25 · Hypothesis | Automated advice, self-care and presentation selection grow. | Longitudinal study by task, consumer and setting. |
| C26 · Deferred | 11I–K and projects comparable to EDAM. | Reopen after the core classification work. |

## Decision register · Revisions worth remembering

| Earlier direction | Later disposition | Reason to preserve the change |
|---|---|---|
| Informational accomplishment | Superseded by computational result | Existing project language already served the need. |
| Aggregate software feature as a unit | Superseded for granularity analysis | One implementation can produce separable meanings. |
| Fact as a primary general type | Set aside | Retrieval, truth, scope and currency do different work. |
| General purpose as principal division | Superseded provisionally by result type | Purposes can be contested and multiply with use. |
| Prediction always concerns the future | Qualified | Unknown present states are predicted in clinical science. |
| Risk is solely an estimate | Reopened | A scalar can specify a complete forecast. |
| Detection status | Withdrawn as preferred wording | Finding, process status and fidelity can diverge. |
| All statuses are tripartite | Unadopted | Evidence conflict and procedural state spaces require more. |
| Rider inferred from display adjacency | Unadopted | Aboutness requires identifying the referent. |
| Number of stages establishes order | Superseded by R5 | Dependency depth and subject matter differ. |
| Exhaustive knowledge as documentation goal | Set aside | Breadth and selective depth serve different needs. |

The register captures the direction of reasoning. Some entries record rejected interpretations explored during discussion. Their presence does not mean the project ever endorsed them. Future changes should record dates, examples, decision authority and effects on earlier records.


# D · Candidate result inventory

## Quantities, prediction and uncertainty

**Candidates for testing only.** Each row names information a consumer could seek. Some terms may become combinations of properties or remain CRS descriptions. No hierarchy or assignment is adopted.

| Candidate result | Direct question | Do not infer automatically |
|---|---|---|
| Measured quantity | What value is attributed through measurement? | Exactness |
| Count | How many members satisfy this definition? | Complete capture of the underlying events |
| Aggregate quantity | What total or summary describes these values? | A population estimate |
| Derived quantity | What quantity follows from the stated relation? | A new empirical observation |
| Score | What value applies on this scale? | Equal intervals or probability |
| Quantity estimate | What value is estimated for this unknown? | A future target |
| Present-state prediction | What unobserved condition holds now? | Future onset |
| Forecast prediction | What outcome is anticipated beyond the origin? | A point prediction only |
| Probability estimate | What probability is assigned to this event? | A unique classification under A |
| Predictive distribution | How is probability distributed over possible outcomes? | Uncertainty solely about the mean |
| Confidence interval | What interval does this procedure give for the parameter? | A posterior probability about this realized interval |
| Prediction interval | What range is offered for an unobserved outcome? | An interval for the population mean |
| Significance finding | Was the prespecified statistical criterion met? | Effect magnitude or clinical importance |
| Effect magnitude estimate | How large is the contrast on this scale? | Statistical significance or causation |

## Identity, findings and relations

| Candidate result | Direct question | Boundary |
|---|---|---|
| Entity identity assertion | Which entity is meant? | May require multiple designators |
| Identity equivalence finding | Do the references concern one entity? | Does not require knowing its name |
| Assigned identifier | Which scoped designation applies? | Distinguish record and person |
| Presence finding | Is the phenomenon present? | Identify time and location |
| Occurrence finding | Did an event occur? | Establish interval |
| Detection finding | What did the specified process detect? | Avoid inferring absence from nondetection |
| Criterion satisfaction finding | Does the condition hold? | State what equality at a boundary means |
| Category assignment | Which class applies? | Establish scheme and whether classes overlap |
| Differential diagnosis | What diagnoses remain candidates? | Preserve ranking only if given |
| Correspondence | Which elements map to which others? | Mapping need not be identity |
| Similarity | How alike are these objects? | Identify features and scale |
| Distance | How far apart are they? | State reference and metric assumptions |
| Agreement | How closely do observations concur? | Correlation alone is insufficient |
| Statistical association | How do variables covary or depend? | Preserve scale and conditioning |
| Reference deviation | How far from a specified reference? | State subtraction direction |
| Change | What differs across two times? | Baseline need not be a counterfactual |
| Trajectory | How does the target vary across time? | Identify observed or projected points |
| Causal effect estimate | How would outcomes differ under alternatives? | Specify alternatives and target population |
| Causal attribution | What role did a factor play in this event? | Different from average treatment effect |

## Decisions, formal products and evaluation

| Candidate result | Direct question | Boundary |
|---|---|---|
| Alternative set | What options exist? | Does not favor an option |
| Feasible set | Which satisfy constraints? | State constraints |
| Ranking | In what order do the objects stand? | Include ties and partial order |
| Priority assignment | Which deserves earlier attention? | Priority can differ from probability |
| Recommendation | Which course is advised? | Need not enact a choice |
| Decision | Which course has been selected under the model? | Identify scope of authority |
| Optimal solution | Which solution attains the objective? | Optimality depends on constraints |
| Information value | What decision improvement is expected? | Distinguish cost and gross value |
| Entailment finding | Does the conclusion follow? | Identify premises and logic |
| Procedure state | Where does the case stand? | Different from next required step |
| Query specification | What expression would retrieve the set? | Does not supply actual membership |
| Result set | Which objects are returned? | May be incomplete or ranked |
| Integrated interpretation | What do these results jointly indicate? | Distinguish juxtaposition |
| Fitted model | What relationship has been constructed? | Distinguish predictions using it |
| Reassessment time | When should this be revisited? | Identify the task being scheduled |
| Calibration characterization | How do predicted probabilities align with outcomes? | Specify evaluation sample |
| Instance explanation | How did this result arise? | Attribution may be only one component |
| Provenance account | Through which sources and transformations? | Lineage alone does not justify the claim |


# E · Cases and prototype review

## Difficult cases for future regression tests

**New tests with findings only.** The expected distinctions below describe what should remain discoverable. They do not prescribe category assignments.

| Pair or collection | Expected distinction | What to vary |
|---|---|---|
| Same recorded address twice | Retrieval versus assertion of current residence | Date and assumption of persistence |
| Prescription and ingestion | Documented order versus exposure | Actual administration data |
| $100 due and $100 expected | Obligation versus anticipated repayment | Certainty of future performance |
| Screening eligibility and recommendation | Rule satisfaction versus preferred action | Preferences and contraindications |
| Same numerical 15% | Risk, fraction, grade or support | Target and semantics |
| Interval and point | Complementary results versus strict rider relation | Parameter, estimator or instance |
| Allergy records | Contradiction versus no evidence | Support for each proposition |
| Case-control pair and linked records | Constructed pairing versus identity | Objective of matching |
| Month-six response | Baseline change versus intervention contrast | Untreated comparator |
| Selection of a selector | Order versus chain depth | Subject of selection |
| Array of probabilities | Marginals versus joint distribution | Dependence information |
| Two thresholds | Separate assignments versus a single partition | Equality and missing values |
| Model and explanation | Global behavior versus one exercise | Reference case and explanation target |

For each test preserve source, input information, explicit result, unanswered question, competing descriptions, reason for disagreement and adjudication status. A regression occurs when a formerly answerable question becomes unavailable or a known difference disappears without an explicit rationale.

## Prototype review · 1–7

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10001-6 · Three-year liver cancer risk prediction | Numeric risk result | Is the output an absolute event probability or another numeric risk measure? Verify origin and horizon. |
| C3-10002-4 · Three-year liver cancer risk interpretation | Interpretation / recommendation | Does the service supply an interpretation, an action recommendation or both? |
| C3-10003-2 · Prostate cancer risk calculation | Array of risk results | Which events and conditioning assumptions distinguish the array entries? Is there joint information? |
| C3-10004-0 · Six-year lung cancer risk interpretation | Screening recommendation | Does the six-year horizon describe the risk input or a time for the recommended screening? |
| C3-10005-7 · Six-year lung cancer risk prediction | Numeric risk result | What event and population define this probability? Compare with the recommendation task. |
| C3-10006-5 · Prostate cancer risk interpretation | Screening recommendation | Which prostate cancer risks support the recommendation and are they independently available? |
| C3-10007-3 · PHQ-9 total score interpretation | Text interpretation | Does the text supply a severity class, a further interpretation or an action? |

## Prototype review · 8–14

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10008-1 · HLA-B–based abacavir recommendations | Structured recommendation | What distinction is made between a genotype finding and advice for a drug? |
| C3-10009-9 · CYP2C19-based clopidogrel recommendations | Structured recommendation | Does a predicted phenotype appear as a separate result alongside advice? |
| C3-10010-7 · CYP2C19 genotype-to-phenotype translation | Diplotype and phenotype | Are diplotype and phenotype both computed, and can either be obtained independently? |
| C3-10011-5 · Opioid presence detection | Opioid-presence result with medication detail | What is detected in which sources? Is medication detail a separate result or supporting evidence? |
| C3-10012-3 · Opioid–benzodiazepine co-prescribing detection | Combination-detection result | Does co-prescribing mean overlapping active orders, dispensing or inferred exposure? |
| C3-10013-1 · Medication Regimen Complexity Index calculation | Medication Regimen Complexity Index | Is the index alone returned or are components independently reported? |
| C3-10014-9 · Post-PCI bleeding risk estimation | Estimated bleeding risk | What interval, reference treatment and definition of bleeding are used? |

## Prototype review · 15–22

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10015-6 · Post-PCI myocardial infarction / stent-thrombosis risk estimation | Estimated MI / stent-thrombosis risk | Is the endpoint composite or are two probabilities provided? |
| C3-10016-4 · Abdominal aortic aneurysm screening recommendation | Screening inclusion result | Does inclusion in a screening group carry an explicit recommendation? |
| C3-10017-2 · Prediabetes and type 2 diabetes screening recommendation | Screening inclusion result | Is the result a shared eligibility finding for two conditions or distinct conclusions? |
| C3-10018-0 · Statin primary-prevention recommendation | Statin-use inclusion result | Does inclusion mean meeting a rule, recommendation to use, or an actual decision? |
| C3-10019-8 · Meggitt–Wagner diabetic-foot lesion classification | Wagner score, grade label, and analysis status | Do grade and score encode the same class? Separate analysis status from lesion severity. |
| C3-10020-6 · Diabetic-foot ulcer healing prognosis at 16 weeks | Prognostic group and healing probability | Does the prognostic group derive from the healing probability or an independent model output? |
| C3-10021-4 · Diabetic-foot ulcer HBOT guideline-branch determination | Guideline-branch result or out-of-scope / error status | How are branch selection, scope applicability and execution error distinguished? |
| C3-10022-2 · Outpatient HBOT regimen execution-burden estimation | Regimen range and burden analysis | Which parts describe the regimen specification and which quantify execution burden? |

## Prototype labels and competency questions

The prototype presents several kinds of descriptors together. The counts below reproduce its category field at the pinned revision. They describe the sample, not the frequency of types in healthcare.

| Existing category | Records |
|---|---|
| Prediction and stratification | 6 |
| Clinical decision support | 7 |
| Medication and treatment | 6 |
| Laboratory and diagnostic | 2 |
| Workflow and operational | 1 |

### Findings and competency questions

The labels combine functions, clinical topics, settings and intended uses. A drug recommendation can fall under medication, decision support and a recommendation type simultaneously. Testing should preserve the original category, operation and output strings while evaluating a separate interpretation of each result.

1. Can a catalog user distinguish risk production from interpretation and advice for the same clinical subject?
2. Can an agent identify which records could use an already available probability and which require raw observations?
3. Can a curator identify possible duplicate capabilities implemented by different services without conflating different input requirements?
4. Can a researcher count the number of distinct forecast capabilities without counting software items or output columns?
5. Can a reader distinguish a valid indeterminate finding from a system failure?
6. Can an institution distinguish computations that have been realized somewhere from those supported by its own profile?


# F · Open questions

## Questions that can change the design

| Issue | Test case | Resolution sought |
|---|---|---|
| F01 · Probability | Single conditional event risk | Determine whether forecast and estimate are independent descriptions. |
| F02 · Epistemic characterization | Estimated change | Decide whether B adds enough information. |
| F03 · C redundancy | Count and enumeration | Compare information gained beyond A. |
| F04 · Structure | Distribution encoded as scalar or vector | Distinguish abstract meaning from representation. |
| F05 · Rider | Confidence interval versus forecast identifier | State referent and timing requirements. |
| F06 · New designation | Candidate versus committed identifier | Clarify when information establishes a relationship. |
| F07 · Logical values | Neither versus both sources of support | Test explicit evidence configurations and logic. |
| F08 · Temporal orientation | Prediction of an existing condition | Decide what belongs in the type and the CRS. |
| F09 · Granularity | Score and grade, shared model | Test information equivalence and separate realization. |
| F10 · Parameterization | Fixed versus variable treatment horizon | Avoid both lost meaning and artificial multiplication. |
| F11 · Explanation | One forecast versus model behavior | Test referent, fidelity and provenance. |
| F12 · Order | Computation concerning a prior result | Resolve instance-level aboutness under R5. |
| F13 · Consumer | Complete machine output versus human selection | Test capability differences versus presentation use. |
| F14 · Vocabulary | Qualified term or combination | Compare discoverability and authoring cost. |

## Evidence still worth recovering

### Historical checks

Recover exact earlier experimental tables, full bibliographies and the detailed review of advice literature if a complete conversation export becomes available. Preserve original section numbers and source wording in a separate historical annex. Do not promote an old row to a decision unless the accompanying exchange supports that interpretation.

The earlier EDAM exploration reported working counts for an evolving ontology. A later replication should record release identifier, imports, obsolescence filters, root exclusions, asserted and inherited relations and how multiple inheritance was counted. A registry of tools annotated with EDAM operations would answer a different question from a compendium whose primary entries are the operations themselves.

### Empirical checks

Study clinical computation in therapeutic areas with many products and active comparators, as well as diagnostic, administrative, statistical and research settings. Test whether a statistical capability can serve multiple clinical domains without loss of meaning. Examine failed matches and hard cases rather than limiting the study to completed classifications.

### Architectural checks

Revisit the original mandate to support independent utilization. Can a consumer interpret exported assignments without a specific web interface? Can a software agent recover dependencies and distinguish the classification of an object from a classification produced by that object? Can an author correct a type without changing the identity?

### Documentation checks

A future release should pin the repository state, identify changes since this report and keep a decision log. Verify every bibliographic detail before journal publication. The selected reading list below is a source guide for research continuation. It includes standards, primary scholarship and contextual reading. It makes no claim to systematic review coverage.


# G · Project sources and scholarly guide

## Repository baseline and source key

Revision 99f36f88afb766781a9e620b010497c20b25c1d5 of kgrid/C3Atlas was inspected for this report. Links below preserve that snapshot. Check for subsequent changes before using these materials as current implementation instructions.

R1 · [PURPOSE.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/PURPOSE.md)

R2 · [Positions/IDENTITY.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/IDENTITY.md)

R3 · [Positions/INCLUSION.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/INCLUSION.md)

R4 · [Positions/TEMPLATES.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/TEMPLATES.md)

R5 · [Positions/ORDERS.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/ORDERS.md)

R6 · [Positions/GRAPHS.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/GRAPHS.md)

R7 · [Positions/PANELS.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/PANELS.md)

R8 · [Positions/PROFILE.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/PROFILE.md)

R9 · [api/capabilities.json](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/api/capabilities.json)

R10 · [Research/RO-0001-LOINC-Computational-Content/README.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Research/RO-0001-LOINC-Computational-Content/README.md)

R11 · [Templates/Basic/0.6/template.jsonld](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Templates/Basic/0.6/template.jsonld)

R12 · [Positions/INDEPENDENT.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/INDEPENDENT.md)

R13 · [Positions/VOCABULARY.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/VOCABULARY.md)

R14 · [Positions/LHS.md](https://github.com/kgrid/C3Atlas/blob/99f36f88afb766781a9e620b010497c20b25c1d5/Positions/LHS.md)

The original development brief is “C3Atlas Computational Capability Typology Development”, 18 December 2026, sections 1–22. It supplied the assignment, sequencing and proposed deliverables. The discussion through the latest 12C.1b reflection supplied the working judgments. Neither is a published project standard.

S-numbers below are local source locators. Each linked entry gives a title or recognizable short title and the reason for retaining it. Sources were checked at the level of retrieved records, excerpts or standards sections. Full-text appraisal was not performed for every work.

## Classification, knowledge and prediction

S00 · [Nickerson, Varshney & Muntermann (2013). A method for taxonomy development and its application in information systems](https://www.tandfonline.com/doi/full/10.1057/ejis.2012.26). Meta-characteristic and design constraints.

S01 · [Grüninger & Fox (1994). The role of competency questions in enterprise engineering](https://eil.mie.utoronto.ca/wp-content/uploads/enterprise-modelling/papers/benchIFIP94.pdf#page=1). Test what a model permits users to ask.

S02 · [Ison et al. (2013). EDAM, an ontology of bioinformatics operations, types of data and identifiers, topics and formats](https://pmc.ncbi.nlm.nih.gov/articles/PMC3654706/). Separate operations and topics.

S03 · [Parasuraman, Sheridan & Wickens (2000). A model for types and levels of human interaction with automation](https://pubmed.ncbi.nlm.nih.gov/11760769/). Functions and degrees of automation.

S04 · [Floridi. Semantic information and the network theory of account, in The Philosophy of Information](https://academic.oup.com/book/32518/chapter-abstract/270226973). Accountable knowledge.

S05 · [Shannon (1948). A mathematical theory of communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=1). Probabilistic uncertainty and its limits as a semantic account.

S06 · [Flynn AJ (2020). Theory of advice as an information object targeted at an unmade decision. Journal of Documentation 76, 212–230](https://doi.org/10.1108/JD-05-2019-0099). Advice as a role.

S07 · [Simon (1955). A behavioral model of rational choice](https://academic.oup.com/qje/article-abstract/69/1/99/1919737). Limits on decision processes.

S08 · [Prediction intervals and empirical Bayes confidence intervals](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/prediction-intervals-and-empirical-bayes-confidence-intervals/137C42B8C6C0C1F258EE8AB11BC7A5AF). Supplementary example of the two interval problems.

S09 · [Collins et al. (2015). TRIPOD statement](https://onlinelibrary.wiley.com/doi/full/10.1111/dme.12654). Clinical diagnostic and prognostic prediction.

## Measurement, comparison and clinical studies

S10 · [JCGM. International vocabulary of metrology, 2.1 Measurement](https://jcgm.bipm.org/vim/en/2.1.html). Empirical measurement and quantity attribution.

S11 · [Stevens (1946). On the theory of scales of measurement](https://pubmed.ncbi.nlm.nih.gov/17750512/). A broader conceptualization of measurement.

S12 · [Bland & Altman (1986). Statistical methods for assessing agreement between two methods of clinical measurement](https://www.sciencedirect.com/science/article/pii/S0140673686908378). Agreement and differences.

S13 · [Laffin, Besser & Alenghat. A data-zone scoring system to assess generalizability of clinical trial results to individual patients](https://journals.sagepub.com/doi/abs/10.1177/2047487318815967). Trial proximity.

S14 · [Eisenhauer et al. (2009). New response evaluation criteria in solid tumours, revised RECIST guideline 1.1](https://www.sciencedirect.com/science/article/pii/S0959804908008733). Response categories.

S15 · [Hernán & Robins. Causal Inference, What If](https://miguelhernan.org/whatifbook). Counterfactual outcomes and contrasts.

S16 · [Pearl. Probabilities of causation, three counterfactual interpretations and their identification](https://ics.uci.edu/~dechter/courses/ics-295cr/2021-22_Q2_Winter/reading/Probabilities%20of%20Causation%20-%20Three%20Counterfactual%20Interpretations%20and%20Their%20Identification.pdf#page=1). Event attribution.

S17 · [Naranjo et al. (1981). A method for estimating the probability of adverse drug reactions](https://ascpt.onlinelibrary.wiley.com/doi/10.1038/clpt.1981.154). Scores and causal assessments.

S18 · [Stanford Medicine. Green Button and personalizing medical practice guidelines](https://med.stanford.edu/news/all-news/2015/10/the-promise-of-personalizing-medical-practice-guidelines-in-real-time). Context for cohort-supported inquiry.

S19 · [Davis et al. (2020). Detection of calibration drift in clinical prediction models to inform model updating. JBI 112, 103611](https://www.sciencedirect.com/science/article/pii/S1532046420302392). Timing model reassessment.

## Statistical interpretation, logic and types

S20 · [Wasserstein & Lazar (2016). The ASA statement on p-values](https://www.tandfonline.com/doi/abs/10.1080/00031305.2016.1154108). Interpretation of significance.

S21 · [Greenland et al. (2016). Statistical tests, P values, confidence intervals, and power](https://link.springer.com/article/10.1007/s10654-016-0149-3). Common misinterpretations.

S22 · [Gneiting & Raftery. Strictly proper scoring rules, prediction, and estimation](https://stat.uw.edu/research/preprints/tech-report/strictly-proper-scoring-rules-prediction-and-estimation). Assessing probabilistic forecasts.

S23 · [Dawes, Faust & Meehl (1989). Clinical versus actuarial judgment](https://pubmed.ncbi.nlm.nih.gov/2648573/). Formal and human judgment.

S24 · [Bishop & Trout. Epistemology and the Psychology of Human Judgment](https://academic.oup.com/book/36404). Cognitive performance and normative implications.

S25 · [Omori & Wansing, eds. New Essays on Belnap–Dunn Logic](https://link.springer.com/book/10.1007/978-3-030-31136-0). Support, conflict and gaps.

S26 · [Zadeh (1965). Fuzzy sets](https://www.sciencedirect.com/science/article/pii/S001999586590241X). Graded membership.

S27 · [McMurry et al. (2017). Identifiers for the 21st century](https://pubmed.ncbi.nlm.nih.gov/28662064/). Persistent designation and reuse in life science data.

S28 · [Buneman, Khanna & Tan (2001). Why and where, a characterization of data provenance](https://www.pure.ed.ac.uk/ws/files/16509989/Why_and_Where_A_Characterization_of_Data_Provenance.pdf#page=3). Lineage and provenance questions.

S29 · [Cardelli & Wegner (1985). On understanding types, data abstraction, and polymorphism](https://classes.cs.uchicago.edu/archive/2012/spring/22300-1/papers/Cardelli-Wegner.pdf#page=1). Constructed types and abstraction.

## Decisions, evaluation and identifiers

S30 · [Cesa-Bianchi & Lugosi. Prediction, Learning, and Games](https://cesa-bianchi.di.unimi.it/predbook/). Learning from experts.

S31 · [Claxton. The irrelevance of inference, a decision-making approach to the stochastic evaluation of health care technologies](https://www.york.ac.uk/che/pdf/tp8.pdf#page=3). Economic decisions under uncertainty.

S32 · [Manning, Raghavan & Schütze. Introduction to Information Retrieval](https://www.cambridge.org/highereducation/books/introduction-to-information-retrieval/669D108D20F556C5C30957D63B5AB65C). Queries, ranking and relevance.

S33 · [Rudin (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead](https://www.nature.com/articles/s42256-019-0048-x%3B). Limits of post hoc accounts.

S34 · [ICH E9(R1). Addendum on estimands and sensitivity analysis in clinical trials](https://ich.org/wp-content/uploads/2026/10/E9-R1_Step4_Guideline_2019_1203.pdf#page=19). Treatment effect targets.

S35 · [Coiera. Technology, cognition and error](https://pmc.ncbi.nlm.nih.gov/articles/PMC4484254/). Human attention and clinical work.

S36 · [Patient-tailored prioritization for a pediatric care decision support system through machine learning. JAMIA (2013)](https://pubmed.ncbi.nlm.nih.gov/23886921/). Selecting information to present.

S37 · [van der Aalst. Process Mining, Discovery, Conformance and Enhancement of Business Processes](https://link.springer.com/book/10.1007/978-3-642-19345-3). Trace and model distinctions.

S38 · [HL7 FHIR R5. Datatypes, Identifier](https://hl7.org/fhir/R5/datatypes.html#Identifier). Namespace, value, assignment and validity.

S39 · [DICOM PS3.5, chapter 9. Unique Identifiers](https://dicom.nema.org/medical/dicom/2021c/output/chtml/part05/chapter_9.html). Uniqueness and assigning scope.

## Clinical standards and scientific accounts

S40 · [HL7 Clinical Quality Language. Logical specification](https://cql.hl7.org/R2/04-logicalspecification.html). Three-valued semantics and typed expressions.

S41 · [HL7. Observation interpretation, detected](https://terminology.hl7.org/3.0.0/ValueSet-v3-ObservationInterpretationDetected.html). Process-relative findings.

S42 · [W3C. OWL 2 Web Ontology Language Primer](https://www.w3.org/TR/owl-primer/). Open-world reasoning.

S43 · [OMG. Business Process Model and Notation](https://www.omg.org/bpmn/). Process representations.

S44 · [HL7. DataAbsentReason](https://terminology.hl7.org/3.1.0/CodeSystem-data-absent-reason.json.html). Missing and unavailable values.

S45 · [Hyndman & Athanasopoulos. Forecasting, Principles and Practice, chapter 5](https://otexts.robjhyndman.com/fpp3/toolbox.html). Forecasting concepts and intervals.

S46 · [Boghossian. Fear of Knowledge](https://academic.oup.com/book/9291). Relativism and scientific knowledge.

S47 · [Popper. The Logic of Scientific Discovery](https://www.issr.org.uk/library/the-logic-of-scientific-discovery/). Revisability and critical testing.

S48 · [Cronbach & Meehl (1955). Construct validity in psychological tests](https://doi.org/10.1037/h0040957). Networks of empirical relationships.

S49 · [Fellegi & Sunter (1969). A theory for record linkage](https://nhis.ipums.org/nhis/resources/Fellegi69.pdf#page=1). Linkage and identity evidence.

## Methods, representation and procedure

S50 · [Meehl (1954). Clinical Versus Statistical Prediction](https://books.google.com/books/about/Clinical_Versus_Statistical_Prediction.html?id=o2XKzwEACAAJ). Historical basis for actuarial comparisons.

S51 · [Kent et al. PATH statement](https://scholarlypublications.universiteitleiden.nl/handle/1887/3185130?m=9940743550202711&rep=01). Predictive approaches to treatment effect heterogeneity.

S52 · [JCGM 100 (2008). Evaluation of measurement data, guide to the expression of uncertainty in measurement](https://www.iasonline.org/wp-content/uploads/2025/09/JCGM_100_2008_E-GUM.pdf#page=45). Measurement uncertainty.

S53 · [Stanford Encyclopedia of Philosophy. Truth Values](https://plato.stanford.edu/entries/truth-values/). Many-valued logics and the four-valued framework.

S54 · [UCUM. The Unified Code for Units of Measure](https://ucum.org/ucum). Unit expression and interoperability.

S55 · [Cox. Principles of Statistical Inference, chapter 8, Additional objectives](https://www.cambridge.org/core/books/abs/principles-of-statistical-inference/additional-objectives/D0B1AA9323837FA6882EEE5A822C46C6). Prediction and inference.

S56 · [W3C. PROV-DM, The PROV Data Model](https://www.w3.org/TR/prov-dm/). Entities, activities and agents.

S57 · [OMG. Decision Model and Notation](https://www.omg.org/dmn/index.htm). Decision models and formalized rules.

S58 · [OMG. Case Management Model and Notation](https://www.omg.org/cmmn/). Case plans and state-dependent work.

S59 · [GRADE guidelines 3. Rating the quality of evidence](https://pubmed.ncbi.nlm.nih.gov/21208779/). Evidence assessment as distinct information.

## Additional clinical and conceptual precedents

S60 · [Stanford Encyclopedia of Philosophy. Modal Logic](https://plato.stanford.edu/entries/logic-modal/). Formal systems for modalities.

S61 · [Bringing cohort studies to the bedside, framework for a green button to support clinical decision-making](https://pubmed.ncbi.nlm.nih.gov/25959863/). Cohort construction and clinical inquiry.

S62 · [Probabilistic asthma case finding, a noisy OR reformulation. AMIA](https://pubmed.ncbi.nlm.nih.gov/18998893/). Downs and colleagues on probabilistic reasoning.

S63 · [Brier (1950). Verification of forecasts expressed in terms of probability](https://scispace.com/papers/verification-of-forecasts-expressed-in-terms-of-probability-2b2hfncok6). Forecast verification.

S64 · [Identifying key parameters in cost-effectiveness analysis using value of information](https://pubmed.ncbi.nlm.nih.gov/16389669/). Quantifying the value of resolving uncertainty.

S65 · [Hjørland. Facet analysis, the logical approach to knowledge organization](https://www.sciencedirect.com/science/article/pii/S0306457312001203). Foundations and controversy in faceted classification.

S66 · [Kostopoulou. Advice taking in medical decision making](https://pubmed.ncbi.nlm.nih.gov/42229629/). Further reading beyond the historical advice literature.

S67 · [Guidelines for Reporting Reliability and Agreement Studies (GRRAS)](https://pubmed.ncbi.nlm.nih.gov/21514934/). Conditions of reliability and agreement analysis.

S68 · [Logical observation identifier names and codes (LOINC) database](https://pubmed.ncbi.nlm.nih.gov/8565239/). Reusable names for observations.

S69 · [PheKB, a catalog and workflow for creating electronic phenotype algorithms](https://pubmed.ncbi.nlm.nih.gov/27026615/). Phenotyping precedent and potential future comparison.


# H · Continuation brief

## Instructions for the next investigator

> Resume C3Atlas Computational Capability Typology Development with Investigation Part 12C.1c on Probability, Likelihood, Uncertainty, Statistical Significance, Magnitude of Effect and Related Characterizations. Cite relevant scholarly literature. Preserve competing scientific meanings and state which choices are proposed for C3Atlas.

Read Parts I–V, IX, XIII and XVI plus Appendices C and F. Check the current repository against the recorded revision. Preserve the existing identity definition, clinical relevance, method and evaluative neutrality, and optional classification. Distinguish project positions, working agreements and proposals.

Start with a single patient-specific event probability for a fixed horizon. Compare a population parameter estimate, a complete binary forecast, a present diagnostic probability, a risk category and an action recommendation. Then examine an estimate, confidence interval, standard error, prediction interval and model-specific uncertainty result. For each, identify the exact referent and whether it is exclusively about a preceding result.

Test ordinary and statistical likelihood, effect size, significance and clinical importance. Include probability distributions and cases where values between zero and one express something else. Ask which information a person or agent can directly obtain, what remains unestablished and whether other capabilities may produce it separately.

Retain A, C, D and G as the comparison condition. Use qualified result-oriented names and generalized questions. Mark all experimental tables as tests with findings only. Document collisions and abstentions. Do not force a class to fill a record. Preserve the distinction between classification of a capability and a classification it computes.

Next investigate the proposed supplement on logical and mathematical foundations. Then reconsider B and the architecture before 12C.1d. Maintain the deferred issues in Appendix A. No repository edit, classification release or completion of the Basic record project is implied by this handoff.

## Checklist for a future consolidation

| Check | Evidence of completion |
|---|---|
| Repository reconciliation | Revision, changed sources, conflicts and disposition recorded |
| Investigation coverage | Each new part entered with findings, residual questions and status |
| Terminology history | Old and proposed labels linked to reasons for the change |
| Identity and granularity | Separate outputs adjudicated before classification |
| Scientific commitments | Rival meanings stated with supporting sources and limits |
| Experimental record | Original tables preserved and separated from approved decisions |
| Empirical evidence | Sampling, definitions, disagreement and missingness documented |
| Machine consumption | Structural and semantic interpretations independently testable |
| Deferred agenda | Each item carried forward, resolved or explicitly retired |
| Publication status | Report version clearly separated from the typology version |

### Working files

The Markdown edition contains the same substantive sections as the PDF. The companion source archive includes numbered chapter files, a reading order, the prototype review data and a source index. The PDF contents and bookmarks provide direct access to every part and appendix.

### Closing position

Keep the cost of entry into C3Atlas low enough to preserve what has already been achieved in clinical computation. Invest selectively in richer definitions and relationships that many records can reuse. Let documented cases reveal where the proposed categories preserve meaning, where they duplicate one another and where they fail.

