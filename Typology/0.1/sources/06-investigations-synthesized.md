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

