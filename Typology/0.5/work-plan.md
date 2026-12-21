# Remaining work after the A.10 comparison

Read [Appendix L](37-continuation-brief.md) first. The following detailed agenda carries forward the Development III handoff. Apply the updated dispositions in [the current register](decisions-0.4.csv). Test G without implementation encoding. Run the Opaque Implementation Test at milestones 3 and 5. Treat all proposals for version checkpoints as provisional.

### 12C.1c Supplement B — states, randomness and simulation

| Part | Work and expected comparison |
|---|---|
| B.1 | Define states, representations, possible transitions, observed transitions and state histories. |
| B.2 | Compare Markov transition probabilities, transition matrices and conditional or time-dependent descriptions. |
| B.3 | Distinguish state occupancy, individual trajectories, durations, time-to-event results and distributions over paths. |
| B.4 | Separate random sampling, randomized allocation, pseudorandom draws and randomness used internally. |
| B.5 | Identify the information provided by one simulated run, a collection of runs, generated data and summaries. |
| B.6 | Compare Monte Carlo estimates, numerical approximation error, sampling uncertainty, model uncertainty and uncertainty about the clinical target. |
| B.7 | Cross deterministic and stochastic methods with fixed results, probability laws, sampled results and assignments. Include randomized optimization targeting a fixed quantity. |
| B.8 | Consolidate generalized questions, direct answer forms, candidates, overlaps and residual issues. Select cases for the architecture review. |

**Run milestone 3 at this point.** Return to the following two families before assembling a full candidate typology.

### 12C.1d — advice, choice and decisions

1. Revisit Flynn’s theory of advice and the distinction between information aimed at an unmade decision and an explicit recommendation. Compare permission, obligation, preference, selection, decision and implementation.
2. Distinguish ordering, ranking, prioritization, ties, choice, utility, net benefit, value of information, satisficing and optimization. Preserve the difference between a computed decision and the later use of another result.
3. **12C.1d Supplement A, operations research.** Compare feasibility, best found, local and global optima, objectives, constraints, neighborhoods, tolerances and certificates. Separate the chosen arrangement, objective value and guarantee.
4. **12C.1d Supplement B, personal significance and social relationships.** Preserve goals, independence, function, participation, burden, competing priorities, relationships to healthcare and intervention preferences including medical minimalism and maximalism. Compare disease-specific benefit with broader personal worth.
5. **12C.1d Supplement C, prevention and deprescribing.** Examine SWE, time to benefit, tradeoffs, reassessment and Prodesse. Ask whether benefit is materializing and sufficient to justify continued exposure. Distinguish the computational result from subsequent clinical judgment. Consider consolidation 0.6.

### 12C.1e — retrieved, constructed and evaluated information

1. Revisit query formulation, information needs, relevance, matching, retrieval, result sets and ranked subsets.
2. Compare extraction, transformation, combination, aggregation, summarization, synthesis and interpretation. Track what meaning changes or is retained.
3. Compare generation of identifiers, narratives, models, datasets and other informational objects with retrieval of existing representations.
4. Distinguish explanations, attributions, justifications, evidential accounts and provenance. Revisit the question “How come?”
5. Cover evaluation of reliability, validity, accuracy, agreement, repeatability, robustness and performance. Revisit reassessment, drift, updating and recalibration. Recheck the candidate architecture and consider consolidation 0.7.

## 5. Milestone 3 — interim architecture review

Conduct this review after 12C.1c B.8, before 12C.1d. Recommend a provisional architecture and explain what evidence would change the recommendation. Avoid expanding the agenda indefinitely. Consider a cumulative 0.5 checkpoint.

### Facets under consideration

| Facet | Standing | Purpose and test |
| --- | --- | --- |
| A · General Computational Result Type | Central comparator | What general kind of information is supplied? Test qualified names. |
| B · Epistemic characterization | Reopen | Preserve estimation and prediction even where they coexist. Compare with qualified A. |
| C · Input–result relationship | Comparator | Does a relation to supplied information add anything beyond A? |
| D · Computational order | Comparator | Distinguish subject matter relative to computation from dependency depth. |
| E · Temporal orientation | Test | Distinguish past, current and future targets from modality. |
| F · Modality | Elevated for testing | Test seven qualifications and identify what each qualifies. |
| G · Result structure | Comparator | Compare mathematical kind and abstract representation. Exclude implementation encoding. |
| H · Referent | Open | Test a short vocabulary for immediate targets with links to underlying matters. |
| I · Rider relationship | Study as relation | Distinguish characterizing a specific result from sharing a target. |
| J · Decision role | Set aside | Uses change by person and situation. A computed decision remains eligible as a result. |
| K · Consumer | Outside principal trial | Support people and agents without fixing consumer identity as a type. |
| L · Domain | Use external terminology | Avoid duplicating clinical vocabularies. |

### Comparisons to run

1. Hold the case evidence, proposed result units and questions constant. Start with CIS and CRS alone, then the original four facets A/C/D/G. Compare qualified GCRTs, additional epistemic characterization B, minimal typology with richer CRS, and explicitly related descriptions. Test question classes as an explanatory and discovery aid across designs. Avoid making concept assignment depend on the order in which a curator encounters questions.
2. Test C for duplication of A. Separate D from graph depth. Distinguish E from F. Test F through qualified names alone, an independent restricted facet, qualifications linked to the matter qualified, and CRS wording alone. The seven proposals are Possible, Impossible, Necessary, Permitted, Prohibited, Required and Optional. No default Actuality. A capability testing whether authorization is required can return either answer.
3. Test a compact H. Distinguish the immediate target from underlying clinical matters. For a count of permitted alternatives or cost estimate of required monitoring, identify which matter is qualified. Ask whether a search about requirements should retrieve the latter. Investigate I as an explicit relationship. Keep J set aside because downstream decision roles vary.
4. Reuse the binary forecast, posterior over a probability, confidence interval, Monte Carlo error, assigned identifier and advice. Add identity matching, opioid presence versus use, a smoking history with missing timing, screening inclusion, valid/due/overdue immunization dates, feasibility and simulation outputs. Use the ten prototype revisits in section 06 and exact trial rows in H. Distinguish documented cases from teaching examples.
5. Compare added information, discovery, collisions, comprehensibility, stability and burden. Keep the limits of paper comparisons explicit. Record dissent and alternatives before moving to 12C.1d.

## 6. Milestone 4 — assemble and simplify

### 12C.2 · Assemble

1. Reconcile candidate inventories, identifiers, alternative names, rejected terms and scientific meanings. Keep the research identifiers local.
2. Distinguish organizing concepts, assignable types, qualifiers, relations, external domain terms and record detail. Map candidates to the trial structures.
3. Prepare definitions, generalized questions, answer forms, realized examples and explicit qualifications. Preserve competing interpretations, status, evidence and reasons for change.
4. Prepare initial assignment guidance covering multiple results, alternative representations, Panels, linked capabilities, riders, orders, missing evidence and abstention. Retain unresolved granularity cases.

### 12C.3 · Simplify

1. Identify duplication and collisions. Compare precise qualified names with combinations of reusable concepts. Eliminate fields that add little to the questions people or agents can answer.
2. Check whether definitions remain intelligible without specialist preparation. Simplify the required learning burden while preserving consequential distinctions and findability.
3. Set aside what belongs in the CRS or established domain terminology. Repeat the competency comparison and preserve reasons for each merge, split, retention or withdrawal. Prepare an experimental candidate set and guidance for evaluation. Consider consolidation 0.8.

## 7. Milestone 5 — 12D empirical evaluation and revision

1. Inventory the original 22 prototypes and any subsequent changes. Add independently documented Basic candidates across practice, research, statistics, operations and workflow. Include matched pairs differing in one property. Keep constructed tests separate.
2. Reserve unseen evaluation cases. Keep related implementations or output families together to limit leakage between development and final testing.
3. Have independent curators identify meaningful result units, essential inputs, referents, comparators and potential splits before assigning types. Assess granularity disagreements separately.
4. Give independent assessors agreed units for facet assignment. Record reasons, source evidence and abstentions. Separate missing documentation from vocabulary gaps and unresolved scientific meaning.
5. Evaluate people and agents independently. Measure paraphrase, recognition of examples, discrimination, learnability, discovery, consistency, stability under changed wording or implementation, and unsupported interpretations.
6. Record coverage with denominators, collisions, category frequencies, raw and suitable chance-adjusted agreement, time, lookups, disputed assumptions and gains beyond CIS/CRS. Vary presentation order. Avoid equating high agreement on an overbroad label with usefulness.
7. Analyze disagreements before revising definitions. Date each change. Set adoption criteria after pilot findings and before final evaluation. Retest on held-out cases. Report actual participants, methods, limitations and failures. Do not represent simulated ratings as independent human evidence.

## 8. Milestone 6 — 12E, formalization and release

1. Specify how Basic and Refined records can represent assignments, optionality, provisional status, multiple descriptions and links to the CIS and CRS. Reconcile the current templates, namespace and vocabulary.
2. Examine terminology identifiers, relationships, JSON-LD representation, versioning and consistency for people and agents. Prepare examples and assignment instructions. Assess the effect on existing records and tools. Consider consolidation 0.9 after evaluation and record design.
3. Propose a formal Typology Starting Position for separate agreement before any experimental classification release. Distinguish the report number from the vocabulary version.
4. After agreement, separately scope repository layout, machine-readable vocabulary, documentation, publication, tooling, quality checks, migration, stewardship and maintenance. Changes require explicit authorization.

## 9. Open questions, deferred work and preservation

- **A.1 §34.** Questions A–E were deferred. Revisit candidate description patterns, subject versus information, capability-level questions, creation versus discovery and answer completeness. Honor the later withdrawal of routine boundary-question inventories.
- **A.2.** Test whether qualified findings or determinations are more intelligible, whether sufficiency belongs among the foundations, how evidence presence and conflict should be represented, and how prominent question classes should be.
- **A.3 §39.** No answers were presumed. Test independent F, its seven terms, Feasibility as a GCRT, explicit linkage to referents, discovery by embedded qualifications, and question-based organization.
- **Earlier deferred work.** Keep 11I treatment space and scale, 11J human limitations and allocation of functions, 11K automated advice and authority, EDAM-related precedents and compendia, later crosswalk work and the earlier proposal about programming-language types, subject to the exclusion of implementation encoding. Preserve the possibility of documenting attempts to obtain missing information. Record absence separately from any evidence of intentional restriction. These are not prerequisites for A.10.
- **Working registers.** Consult roadmap.csv, facets.csv, architecture.csv, decision-updates.csv, issues.csv (F01–F26), terminology-history.csv, generalized-questions.csv, qualified-concepts.csv, cross-investigation.csv, logical-distinctions.csv, evaluation-pairs.csv, modality-comparison.csv, experiments.csv, prototype-revisits.csv and the source guides. Preserve historical status when newer directions supersede proposals.
- **Routine for each investigation.** Orient the reader in one line. Name the question. Explain distinctions with examples and sources. Compare proposed terms, their questions and direct answers. Record findings, competing descriptions, status, user reflections, decisions, withdrawn language, outstanding issues and next step. Avoid treating the user’s reflections as blanket acceptance. Keep the project moving toward assembly.

