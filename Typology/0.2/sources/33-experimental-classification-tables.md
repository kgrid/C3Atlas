# Appendix H · Experimental classification tables

## Reading the five experiments

Tests with findings only. No assignments adopted. Each table preserves the result and facet cells of a 12C.1c trial in original order. Headings have been standardized. A is General Computational Result Type, C is Input-Result Relationship, D is Computational Order and G is Computational Result Structure. “First” and “Second” are hypotheses in these tables. An uncertain order or a mixed level of description is a finding to revisit.

## H1 · 12C.1c.1 · Probability and prediction


| Result | A | C | D | G |
| --- | --- | --- | --- | --- |
| Historical proportion healed | Observed proportion | Aggregation | First | Bounded scalar |
| Estimated population healing probability | Probability estimate | Statistical inference, if established | First | Bounded scalar |
| Present probability of infection | Probability estimate or prediction | Conditional inference | First | Bounded scalar |
| Future healing probability | Probability estimate or probabilistic forecast | Conditional prediction | First | Bounded scalar |
| Binary predictive distribution | Predictive distribution | Conditional prediction | First | Scalar or probability pair |
| Prognostic group | Category assignment | Criterion satisfaction | First | Categorical value |
| Low-probability designation | Probability category assignment | Threshold comparison | First | Categorical value |
| Predicted nonhealing | Predicted category assignment | Classification | First | Categorical value |
| Recommended intervention | Recommendation | Insufficient information to specify further | First | Action specification |
| Calibration of a prediction capability | Calibration characterization | Comparison with outcomes | Second | Depends on the characterization |

Check the dual description of a forecast and the missing evidence for C. A category, prediction and recommendation have different targets.

## H2 · 12C.1c.2 · Probability distributions


| Result | A | C | D | G |
| --- | --- | --- | --- | --- |
| Patient counts by hospital unit | Frequency distribution | Grouping and enumeration | First | Category-to-count mapping |
| Relative frequencies by hospital unit | Relative frequency distribution | Normalization of counts | First | Constrained vector |
| Empirical distribution of observed stays | Empirical distribution | Aggregation of observations | First | Discrete probability measure |
| Estimated population distribution of stays | Distribution estimate | Inference beyond observations | First | Probability measure |
| Predicted distribution of next patient's stay | Predictive distribution | Prediction | First | Probability measure |
| Probability of healing by week 16 | Probability or predictive distribution | Conditional prediction | First | Bounded scalar |
| Posterior distribution of healing probability | Parameter distribution | Updating, if established | First, provisionally | Distribution over [0,1] |
| Sampling distribution of an estimator | Sampling distribution | Characterization of repeated estimation | Requires adjudication | Probability measure |
| Distribution of errors of a prediction capability | Error distribution | Evaluation of computational results | Second, provisionally | Probability measure |
| Joint probabilities of two binary events | Joint probability distribution | Insufficient information | First, assuming clinical events | Constrained matrix |

Check whether G describes a law or the values used to specify it. A matrix does not establish a joint distribution.

## H3 · 12C.1c.3 · Likelihood and evidence


| Result | A | C | D | G |
| --- | --- | --- | --- | --- |
| Likelihood function for healing probability | Likelihood function | Evaluation of candidate parameters against data | First | Nonnegative real-valued function |
| Maximum likelihood estimate | Parameter estimate | Selection of maximizing value | First | Bounded scalar |
| Diagnostic likelihood ratio | Relative evidential support | Comparison of conditional probabilities | First | Nonnegative extended scalar where defined |
| Post-test probability | Probability | Updating | First | Bounded scalar |
| Change in probability | Change | Comparison | First | Signed bounded scalar |
| Strong evidence designation | Evidence-strength characterization | Category assignment | First, assuming clinical evidence | Ordered category |
| Supporting clinical observations | Evidence collection | Selection by relevance | First | Collection |
| Conflicting allergy documentation | Evidence-conflict finding | Comparison of assertions | First | Categorical finding |
| Bayes factor comparing clinical hypotheses | Relative evidential support | Model comparison | First, provisionally | Nonnegative ratio |
| Evidence supporting a particular computational recommendation | Supporting evidence collection | Identification of supporting information | Requires adjudication | Collection |
| Probability of a specific extraction error | Probability | Result-specific assessment | Second, provisionally | Bounded scalar |

Relative evidential support was subsequently set aside as a preferred label. Distinguish proposition, computation and its exercise.

## H4 · 12C.1c.4 · Uncertainty characterization


| Result | A | C | D | G |
| --- | --- | --- | --- | --- |
| Population mean confidence interval | Confidence interval | Statistical inference | First | Bounded interval |
| Posterior credible interval | Credible interval | Posterior summarization | First | Bounded interval |
| Individual prediction interval | Prediction interval | Prediction | First | Bounded interval |
| Missing-outcome identification bounds | Identification bounds | Logical and mathematical constraint | First | Bounded interval |
| Standard error of a clinical estimator | Standard error | Sampling variability characterization | Requires adjudication | Nonnegative scalar |
| Monte Carlo standard error | Simulation error characterization | Computational approximation assessment | Second, provisionally | Nonnegative scalar |
| Numerical error bound for a specified result | Error bound | Result-specific evaluation | Second, provisionally | Nonnegative scalar |
| Prediction instability | Variation across predictions | Comparison | Second, provisionally | Quantity or distribution |
| Probability of a specific extraction error | Probability | Result-specific assessment | Second, provisionally | Bounded scalar |
| Sensitivity to a clinical assumption | Change or sensitivity | Comparison across scenarios | Depends on referent | Function, table or quantity |

Assess targets before rider status. Test whether each proposed order follows from subject matter rather than dependency depth.

## H5 · 12C.1c.5 · Significance and magnitude


| Result | A | C | D | G |
| --- | --- | --- | --- | --- |
| P-value | Probability or P-value | Evaluation under a reference distribution | First, for clinical study hypothesis | Bounded scalar |
| Statistical significance | Criterion satisfaction finding | Threshold comparison | First | Boolean or categorical |
| Absolute risk reduction | Difference | Between-condition comparison | First | Signed bounded scalar |
| Relative risk reduction | Relative difference | Reference-based comparison | First | Scalar |
| Average treatment effect | Estimated causal effect | Counterfactual comparison | First | Signed quantity |
| Probability of individual benefit | Probability | Counterfactual characterization | First | Bounded scalar |
| Probability-of-benefit bounds | Identification bounds | Constraint-based inference | First | Interval |
| Clinical importance finding | Criterion satisfaction | Threshold comparison | First | Categorical |
| Weighted net benefit | Net benefit | Aggregation under supplied values | First | Signed quantity |
| Indifference threshold | Threshold value | Equality of competing valuations | First | Scalar or quantity |
| Statistical significance of a model performance difference | Criterion satisfaction | Threshold comparison | Second, provisionally | Boolean or categorical |

Keep statistical and personal criteria distinct. A value judgment may enter through the objective, inputs or interpretation.
