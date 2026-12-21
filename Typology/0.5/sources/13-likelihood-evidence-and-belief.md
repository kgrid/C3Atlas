# XIII · Likelihood, evidence and belief

## 12C.1c.3 · How probable, given what?

“Likely” can express a verbal assessment, an explicitly bounded probability category or ordinary speech. Its interpretation varies among readers [T15]. Statistical likelihood fixes the observations and varies candidate parameters. For discrete data the same expression P(data given parameter) can be read in two directions of inquiry. With a fixed parameter, vary possible observations to obtain their probability law. With fixed observations, vary the parameter to obtain a likelihood function [T16]. For continuous observations the corresponding density can exceed one.

### Three healings among twenty

Under independent Bernoulli outcomes with common probability p, the likelihood of the observed count is proportional to p cubed times (1 − p) to the seventeenth power. The table uses the binomial coefficient 1,140. Relative values divide by the maximum.

| Candidate p | Probability of exactly three | Relative likelihood |
| --- | --- | --- |
| 0.05 | 0.05958 | 0.2454 |
| 0.10 | 0.19012 | 0.7829 |
| 0.15 | 0.24283 | 1.0000 |
| 0.20 | 0.20536 | 0.8457 |
| 0.30 | 0.07160 | 0.2949 |
| 0.40 | 0.01235 | 0.0509 |
| 0.50 | 0.00109 | 0.0045 |

The observed fraction and the maximum likelihood estimate are both 0.15. The maximized likelihood is about 0.243. The ratio comparing 0.15 with 0.30 is 3.39. A common positive multiplier independent of p changes absolute likelihood values while preserving the ratios. Integrating a likelihood over candidate parameters need not yield one. An 80% relative likelihood does not confer 80% posterior probability.

Royall’s likelihood account uses the ratio to characterize how observations favor one simple hypothesis over another [T17]. Bayesian model comparison can integrate over model-specific priors to produce marginal likelihoods and their ratio, a Bayes factor [T18]. Comparing maximized likelihoods answers a different question. For fully specified simple hypotheses these distinctions may disappear numerically.

## The same observation can lead to different conclusions

For a hypothetical diagnostic test with sensitivity 0.90 and specificity 0.85, a positive result has a likelihood ratio of 6. The negative ratio is about 0.118. Multiply pretest odds by the applicable ratio and convert the result to a probability [T19]. Assume the stated ratio applies conditional on the information already used.

| Pretest probability | Positive ratio | Post-test probability |
| --- | --- | --- |
| 1% | 6 | 5.7% |
| 10% | 6 | 40.0% |
| 50% | 6 | 85.7% |
| 90% | 6 | 98.2% |

A proposition’s final credibility differs from the contribution of new observations [T20]. The increase from 1% to 10% exceeds the increase from 90% to 91% in absolute points even though the second final probability is higher. Changes in probability, odds and log odds answer distinct requests. A recommendation needs additional commitments about actions and consequences.

### Evidence as a role

A passage may mention a proposition, agree with it, contradict it or report observations relevant to it. Retrieval alone establishes none of the stronger relationships. In variant interpretation, meeting a criterion, earning points, combining evidence, estimating pathogenicity, assigning a class and explaining it are distinguishable products [T21, T22]. For allergy records, absence of any assertions differs from an explicit negative assertion, opposing assertions, and an inability to decide.

Evidence about the content of a recommendation differs from evidence that a particular implementation correctly applied a rule. The first may concern a general proposition. The second may exclusively concern one exercise. In generated text, a token probability, an assessor’s correctness estimate, agreement across answers and a verbal expression of confidence have different targets.

### Terminology disposition

“Relative Evidential Support” proved difficult to interpret. “Evidential Support” remains suspended as a preferred assignable label. A source passage, evidence-strength category and likelihood ratio provide different answers. For a ratio ask “How much more probable are these observations under one specified hypothesis than the other?” Preserve the direction of comparison. H3 retains the earlier label for historical testing.
