# C3Atlas · Consolidation 0.5 sources

Extract the sources directory beside the complete report README and PDF. The working brief is [Appendix M](v5-58-continuation-brief.md). Consult the [extended work plan](plan-0.5.md), [verification](verification.md) and [coverage register](coverage-0.5.csv). The previous [work plan](work-plan.md), [source index](index-0.4.md), [verification](verification-0.4.md) and [evidence notes](evidence-notes.md) document earlier decisions.

## Rebuilding

In a fresh extraction run `python3 sources/build.py` with ReportLab 4.4.9, pypdf 6.21.4 and the macOS supplemental Arial and Georgia fonts. This writes the two assembled report files beside sources. The Markdown modules supply the complete text. The PDF uses baseline-0.4.pdf for the historical body pages and renders current material from the new modules. Historical text changes would require a corresponding baseline PDF update. Use `python3 sources/calculations.py` to reproduce the numerical checks. SHA256SUMS lists the distributed files.

## Reading the registers

The 0.5 comparisons register records rows from the current tables. Competency uses the section 30 legend and cases uses the section 50 legend. Recommendations are read with the six reflections in section 54. The 0.5 roadmap supersedes the earlier schedule. Earlier codes and decision statuses are retained in context. The W links are listed in sources-0.5.csv.

## Assembly order

- [28 · Where the investigation stands](v5-28-where-the-investigation-stands.md)
- [29 · A.10 · What a description must distinguish](v5-29-a-10-what-a-description-must-distinguish.md)
- [30 · A.10 · Reading the twenty questions](v5-30-a-10-reading-the-twenty-questions.md)
- [31 · A.10 · Reuse, scope and accounting](v5-31-a-10-reuse-scope-and-accounting.md)
- [32 · B.1 · Status, state and transition](v5-32-b-1-status-state-and-transition.md)
- [33 · B.2 · Which probability is being returned?](v5-33-b-2-which-probability-is-being-returned.md)
- [34 · B.2 · Conditions, clocks and scope](v5-34-b-2-conditions-clocks-and-scope.md)
- [35 · B.3 · Occupancy, duration and event time](v5-35-b-3-occupancy-duration-and-event-time.md)
- [36 · B.3 · Paths and trajectories](v5-36-b-3-paths-and-trajectories.md)
- [37 · B.4 · Sampling and allocation](v5-37-b-4-sampling-and-allocation.md)
- [38 · B.4 · What was picked or assigned?](v5-38-b-4-what-was-picked-or-assigned.md)
- [39 · B.5 · What a simulation supplies](v5-39-b-5-what-a-simulation-supplies.md)
- [40 · B.5 · A summary of what, in which order?](v5-40-b-5-a-summary-of-what-in-which-order.md)
- [41 · B.6 · Uncertainty about which quantity?](v5-41-b-6-uncertainty-about-which-quantity.md)
- [42 · B.6 · Three quantities beside one estimate](v5-42-b-6-three-quantities-beside-one-estimate.md)
- [43 · B.7 · Fixed targets and variable answers](v5-43-b-7-fixed-targets-and-variable-answers.md)
- [44 · B.8 · General questions and direct answers](v5-44-b-8-general-questions-and-direct-answers.md)
- [45 · Milestone 3 · The interim architecture](v5-45-milestone-3-the-interim-architecture.md)
- [46 · Milestone 3 · One facet or two?](v5-46-milestone-3-one-facet-or-two.md)
- [47 · Milestone 3 · Immediate referent and order](v5-47-milestone-3-immediate-referent-and-order.md)
- [48 · Milestone 3 · Scope, modality and structure](v5-48-milestone-3-scope-modality-and-structure.md)
- [49 · Milestone 3 · Relating descriptions to results](v5-49-milestone-3-relating-descriptions-to-results.md)
- [50 · Review cases · Evidence and comparisons](v5-50-review-cases-evidence-and-comparisons.md)
- [51 · Review cases · Scope and interpretation](v5-51-review-cases-scope-and-interpretation.md)
- [52 · Clinical prototypes and the opacity test](v5-52-clinical-prototypes-and-the-opacity-test.md)
- [53 · Review decisions and remaining alternatives](v5-53-review-decisions-and-remaining-alternatives.md)
- [54 · Review decisions and reflections on §22](v5-54-review-decisions-and-reflections-on-22.md)
- [55 · Development milestones and checks](v5-55-development-milestones-and-checks.md)
- [56 · Sources · States, paths and selection](v5-56-sources-states-paths-and-selection.md)
- [57 · Sources · Simulation and project materials](v5-57-sources-simulation-and-project-materials.md)
- [01 · Where the investigation stands](00-01-where-the-investigation-stands.md)
- [12 · A.4 · Explicitness and logical consequence](00-12-a-4-explicitness-and-logical-consequence.md)
- [13 · A.4 · What did the reasoner return?](00-13-a-4-what-did-the-reasoner-return.md)
- [14 · A.5 · Members, counts and collections](00-14-a-5-members-counts-and-collections.md)
- [15 · A.5 · Selection and extent of coverage](00-15-a-5-selection-and-extent-of-coverage.md)
- [16 · A.6 · What is reported about a relationship?](00-16-a-6-what-is-reported-about-a-relationship.md)
- [17 · A.6 · Discovery, construction and comparison](00-17-a-6-discovery-construction-and-comparison.md)
- [18 · A.7 · Mathematical objects](00-18-a-7-mathematical-objects.md)
- [19 · A.7 · The Opaque Implementation Test](00-19-a-7-the-opaque-implementation-test.md)
- [20 · A.8 · Conversion and capability identity](00-20-a-8-conversion-and-capability-identity.md)
- [21 · A.8 · What can be derived?](00-21-a-8-what-can-be-derived.md)
- [22 · A.9 · Can the question be answered?](00-22-a-9-can-the-question-be-answered.md)
- [23 · A.9 · Identification and compatible values](00-23-a-9-identification-and-compatible-values.md)
- [24 · A.9 · Further information and abstention](00-24-a-9-further-information-and-abstention.md)
- [25 · Decisions and their limits](00-25-decisions-and-their-limits.md)
- [26 · Sources for A.4 through A.9](00-26-sources-for-a-4-through-a-9.md)
- [27 · Coverage and evidence](00-27-coverage-and-evidence.md)
- [02 · 12C.1c.6 · What an explicit result establishes](00-02-consolidated-implications.md)
- [03 · A.1 · Propositions, predicates and questions](00-03-questions.md)
- [04 · A.2 · What a finding establishes](00-04-findings.md)
- [05 · A.3 · What can, may, must or should happen](00-05-modality.md)
- [06 · Cases that distinguish competing designs](00-06-case-comparisons.md)
- [07 · Twenty accepted competency questions](00-07-competency.md)
- [08 · Generalized questions and qualified concepts](00-08-generalized.md)
- [09 · Decisions, alternatives and evaluation](00-09-decisions.md)
- [10 · Roadmap and continuity check](00-10-roadmap.md)
- [11 · Project and scholarly sources for 0.3](00-11-source-guide.md)
- [I · Executive findings](01-executive-findings.md)
- [II · C3Atlas positions](02-c3atlas-positions.md)
- [III · Conceptual foundations](03-conceptual-foundations.md)
- [IV · Scope and granularity](04-scope-and-granularity.md)
- [V · Classification theory](05-classification-theory.md)
- [VI · Earlier investigations](06-earlier-investigations.md)
- [VII · Design principles](07-design-principles.md)
- [VIII · Characteristics of division](08-characteristics-of-division.md)
- [IX · The four-facet experiment](09-the-four-facet-experiment.md)
- [X · Result terminology](10-result-terminology.md)
- [XI · Probability and prediction](11-probability-and-prediction.md)
- [XII · Probability distributions](12-probability-distributions.md)
- [XIII · Likelihood, evidence and belief](13-likelihood-evidence-and-belief.md)
- [XIV · Uncertainty characterization](14-uncertainty-characterization.md)
- [XV · Significance, effect and worth](15-significance-effect-and-worth.md)
- [XVI · Assumptions and applicability](16-assumptions-and-applicability.md)
- [XVII · Mathematical objects and representations](17-mathematical-objects-and-representations.md)
- [XVIII · Composition, order and riders](18-composition-order-and-riders.md)
- [XIX · Conjecture and the art of medicine](19-conjecture-and-the-art-of-medicine.md)
- [XX · Personal significance and life priorities](20-personal-significance-and-life-priorities.md)
- [XXI · Findings from tests](21-findings-from-tests.md)
- [XXII · Basic and Refined records](22-basic-and-refined-records.md)
- [XXIII · Research hypotheses](23-research-hypotheses.md)
- [XXIV · Development roadmap](24-development-roadmap.md)
- [XXV · Conclusions](25-conclusions.md)
- [Appendix A · Investigation register](26-investigation-register.md)
- [Appendix B · Working definitions](27-working-definitions.md)
- [Appendix C · Commitments and open decisions](28-commitments-and-open-decisions.md)
- [Appendix D · Candidate result inventory](29-candidate-result-inventory.md)
- [Appendix E · Cases and prototype review](30-cases-and-prototype-review.md)
- [Appendix F · Open questions](31-open-questions.md)
- [Appendix G · Project sources and scholarly guide](32-project-sources-and-scholarly-guide.md)
- [Appendix H · Experimental classification tables](33-experimental-classification-tables.md)
- [Appendix I · Terminology history](34-terminology-history.md)
- [Appendix J · Boundary cases](35-boundary-cases.md)
- [Appendix K · Changes since 0.1](36-changes-since-0-1.md)
- [Appendix L · Continuation brief](37-continuation-brief.md)
- [Appendix M · Continuation brief](v5-58-continuation-brief.md)

## Registers and data row counts

- [affirmation-denial.csv](affirmation-denial.csv) · 4
- [architecture.csv](architecture.csv) · 4
- [baseline-coverage.csv](baseline-coverage.csv) · 48
- [boundary-cases.csv](boundary-cases.csv) · 22
- [candidates.csv](candidates.csv) · 130
- [cases-0.5.csv](cases-0.5.csv) · 24
- [comparisons-0.4.csv](comparisons-0.4.csv) · 77
- [comparisons-0.5.csv](comparisons-0.5.csv) · 186
- [competency-0.5.csv](competency-0.5.csv) · 20
- [competency-questions.csv](competency-questions.csv) · 20
- [completeness-sufficiency.csv](completeness-sufficiency.csv) · 4
- [coverage-0.4.csv](coverage-0.4.csv) · 88
- [coverage-0.5.csv](coverage-0.5.csv) · 102
- [cross-investigation.csv](cross-investigation.csv) · 14
- [decision-updates.csv](decision-updates.csv) · 17
- [decisions-0.4.csv](decisions-0.4.csv) · 28
- [decisions.csv](decisions.csv) · 51
- [evaluation-pairs.csv](evaluation-pairs.csv) · 13
- [experiments.csv](experiments.csv) · 52
- [facets.csv](facets.csv) · 12
- [generalized-questions.csv](generalized-questions.csv) · 55
- [issues.csv](issues.csv) · 26
- [logical-distinctions.csv](logical-distinctions.csv) · 13
- [modal-qualifications.csv](modal-qualifications.csv) · 7
- [modality-comparison.csv](modality-comparison.csv) · 10
- [prototype-review.csv](prototype-review.csv) · 22
- [prototype-revisits.csv](prototype-revisits.csv) · 10
- [qualified-concepts.csv](qualified-concepts.csv) · 33
- [question-foundations.csv](question-foundations.csv) · 4
- [question-levels.csv](question-levels.csv) · 5
- [recommendations-0.5.csv](recommendations-0.5.csv) · 24
- [revisits-0.5.csv](revisits-0.5.csv) · 10
- [roadmap-0.4.csv](roadmap-0.4.csv) · 25
- [roadmap-0.5.csv](roadmap-0.5.csv) · 6
- [roadmap.csv](roadmap.csv) · 25
- [sources-0.3.csv](sources-0.3.csv) · 40
- [sources-0.4.csv](sources-0.4.csv) · 20
- [sources-0.5.csv](sources-0.5.csv) · 21
- [sources.csv](sources.csv) · 135
- [terminology-history.csv](terminology-history.csv) · 21
- [tests-0.4.csv](tests-0.4.csv) · 6
- [thread-coverage.csv](thread-coverage.csv) · 26
