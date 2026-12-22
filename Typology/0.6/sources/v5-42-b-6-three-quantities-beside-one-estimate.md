# 42 · B.6 · Three quantities beside one estimate

The CmdStanPy Bernoulli worked example reports a posterior mean near 0.255235, posterior standard deviation 0.126052 and MCSE of the mean 0.003261 [W15]. The standard deviation describes spread in the posterior. The MCSE describes numerical precision in obtaining its mean. A single label such as “uncertainty” would leave the reader unable to tell which is which.

## A clinical modeling example

A six-model analysis of biennial breast screening with digital breast tomosynthesis from ages 40 through 74 versus no screening reported a median 8.2 breast cancer deaths averted per 1,000 women, with a range of 6.1 to 10.6 across models [W16]. These endpoints summarize disagreement among specified model outputs. They supply no stated confidence level for an interval and no probability law over models.

| Relationship | Evidence needed |
| --- | --- |
| Common target | An estimate and an interval both concern the same parameter. |
| Specific result | The description identifies the estimate whose numerical accuracy is characterized. |
| Collection | A range explicitly spans results from the named models. |
| Exercise | Diagnostics concern the conduct or behavior of a particular computation. |

## Implication

Retain Confidence Interval and Standard Error as intelligible names. Keep Uncertainty Characterization and Error open as broader candidates. A statistic can concern a parameter, a set of estimates, or one exercise. Decide from the claim made. No additional user endorsement of the B.6 proposals is assumed.
