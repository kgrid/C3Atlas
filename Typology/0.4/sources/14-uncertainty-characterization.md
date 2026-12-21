# XIV · Uncertainty characterization

## 12C.1c.4 · What remains uncertain?

> An uncertainty characterization is a computational result explicitly describing the nature, extent, distribution, source or limits of uncertainty concerning another computational result or other specified matter.

This working definition includes information about prior results explicitly. Most information can change uncertainty. Only some computations characterize it directly. A result exposing contradictions may increase a reader’s uncertainty while improving understanding.

Aleatory uncertainty concerns variability treated as random under the adopted description. Epistemic uncertainty concerns gaps in knowledge. What counts as reducible can change with the information boundary. Clinical ambiguity and complexity, measurement uncertainty, parameter uncertainty, heterogeneity and model structure warrant separate questions [T23–T25, S52]. A completely observed cohort can vary greatly even when its recorded dispersion is known exactly.

### One sample, two intervals

Take 100 independent normal observations with sample mean 125 and sample standard deviation 15 mmHg. The estimated standard error of the mean is 15 divided by 10, or 1.5. With a t multiplier of about 1.984 for 99 degrees of freedom, the intervals answer very different questions [T26–T28].

| Output | Value in mmHg | Target |
| --- | --- | --- |
| Mean | 125 | Sample average or estimate of population mean, as declared |
| Standard deviation | 15 | Spread among recorded values |
| Estimated standard error | 1.5 | Sampling variability of the sample mean |
| 95% confidence interval | 122.02 to 127.98 | Unknown population mean |
| 95% prediction interval | 95.09 to 154.91 | One new independent observation |

The first half-width uses 1.984 times 1.5. The second uses 1.984 times 15 times the square root of 1.01. As sample size grows the first can become tiny while individual variation persists. Precision about a group does not transfer automatically to a person.

## What a percentage qualifies

A frequentist confidence level describes coverage of the procedure under stated assumptions [S21]. A Bayesian credible interval contains designated posterior mass given data, model and prior. A prediction interval concerns an unobserved outcome. A tolerance interval might aim to include 95% of the population with 99% confidence. A reference interval describes designated values of a reference distribution. Matching endpoints do not settle which promise was made.

### Complete enrollment with missing outcomes

Of 1,000 patients, 150 have the event, 750 do not and 100 outcomes remain unknown. Among the 900 observed cases, 16.67% have the event. Among all 1,000, the possible event counts range from 150 to 250. Thus the finite-population proportion lies between 15% and 25%, in increments of 0.1 percentage point. Both extremes can occur. No distribution for missing outcomes was needed [T29].

This is an exact result about incomplete knowledge. The bounds are conditional on the known classifications, denominator and binary endpoint. They carry no inherent confidence percentage. If a rule requires a rate above 30%, these bounds settle that question. If it requires more than 20%, they leave the answer open. Resolution depends on the conjecture.

## Whose uncertainty?

In a hypothetical group of 1,000 with identical 20% forecasts, two equal subgroups can have observed frequencies of 5% and 35%. The combined 20% agreement hides the split. Under exchangeability a conformal prediction procedure can guarantee marginal coverage without establishing coverage for every patient profile [T30]. Distinguish the development population, stated target, person receiving the result and population over which performance was assessed.

For one profile consider predictions of 8%, 11%, 15%, 19% and 22% from redevelopment on different samples. Their mean is 15%. The observed range describes instability across models. It supplies no automatic interval for the person’s underlying risk [T31]. Uncertainty about measurement, model structure, transport to another population or changing treatment may remain outside an interval.

### Numerical and clinical uncertainty

For independent simulation draws with 1,500 successes in 10,000, the estimated Monte Carlo standard error is about 0.00357. At the same proportion in one million draws it falls to about 0.000357. For correlated draws effective sample size can matter [T32]. More computation alone supplies no evidence that the model describes the patient better.

A bound certifying rounding error in a named calculation has a more specific referent than a confidence interval for a population parameter [T33]. Part XVIII sets out the accepted distinction. Keep the statistical result, its referent and its relation to other results separately testable.
