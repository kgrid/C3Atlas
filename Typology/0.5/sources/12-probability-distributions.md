# XII · Probability distributions

## 12C.1c.2 · What is distributed?

A hospital has 120 medical, 80 surgical, 30 intensive care and 20 rehabilitation patients. The four counts describe occupancy. Dividing by 250 gives 0.48, 0.32, 0.12 and 0.08. These fractions also specify the unit probabilities for uniform selection of one patient. The normalized vector alone loses the total. A frequency distribution can communicate an allocation without making a prediction.

### Ten completed stays

Consider lengths of stay of 1, 2, 2, 3, 3, 3, 4, 5, 7 and 10 days. The empirical cumulative distribution at x is the number at or below x divided by ten. At three days it is exactly 0.60.

| Target | Role of the same empirical function |
| --- | --- |
| These ten episodes | Complete description of recorded values |
| All 10,000 episodes from which ten were sampled | Possible finite-population distribution estimate |
| Continuing admission process | Possible estimate even if the entire historical cohort was observed |
| Next admission | Predictive distribution if the historical distribution is offered for that purpose |

Empirical describes the relationship to observed values. Estimated describes a claim about a target. They can coexist. Sampling designs may require weights [T09, T10]. A smoothed density or fitted family can assign probability to values never observed. A method name alone seldom identifies a new capability. A request for the empirical distribution has a specific answer that smoothing changes.

## Distributions over probabilities

Suppose the probability parameter has one of two illustrative posterior distributions. Under a Bernoulli model the predictive probability for a single new outcome is the posterior mean [T11].

| Posterior | Mean | Standard deviation | One new success |
| --- | --- | --- | --- |
| Beta(3, 17) | 0.15 | 0.0779 | 0.15 |
| Beta(150, 850) | 0.15 | 0.0113 | 0.15 |

The two posterior distributions imply identical predictions for one binary outcome. For two conditionally independent cases sharing the same unknown parameter, the probability of two successes is the posterior mean of its square. This equals its variance plus the square of its mean. It is about 0.02857 versus 0.02263. Dependence induced by the shared parameter matters. Recovering the posterior from the single forecast is impossible.

A sampling distribution instead describes a statistic across samples. A bootstrap distribution can approximate it. A distribution of assigned probabilities across patients answers yet another question. Always identify what varies and across which cases.

## Why a list of risks is insufficient

Let A and B have probabilities 0.20 and 0.30. All three rows below preserve those marginals [T12].

| Scenario | Both | A only | B only | Neither |
| --- | --- | --- | --- | --- |
| Exclusive | 0.00 | 0.20 | 0.30 | 0.50 |
| Independent | 0.06 | 0.14 | 0.24 | 0.56 |
| A implies B | 0.20 | 0.00 | 0.10 | 0.70 |

The union ranges from 0.30 to 0.50. A Panel returning the two marginals does not determine their joint distribution. For C3-10003-2 the phrase “array of risk results” leaves open several endpoints, horizons, conditioning events and dependence. Abstain pending documentation.

### Time and completeness

For time T to an event, F(t) = P(T ≤ t) and S(t) = 1 − F(t) describe equivalent information under matched definitions. A value at week 16 leaves most of either curve unspecified. Censoring leaves event times partly observed. Competing events can change which probability the question calls for [T13].

Check three forms of completeness independently. Were all relevant observations obtained? Is a complete probability law specified? Can a consumer recover it from what is delivered? A named normal family plus mean and standard deviation determines a law. The same two moments in isolation do not. A histogram discards within-bin detail. A finite set of draws exactly determines its empirical law and usually approximates a different target [T14].

A distribution can supply event probabilities, quantiles, expectations where defined, samples and downstream decisions. Preserve these potential graph edges without multiplying capability records for every mathematical consequence. Test Frequency Distribution and Probability Distribution separately. The placement of Distribution as an organizing concept remains open.
