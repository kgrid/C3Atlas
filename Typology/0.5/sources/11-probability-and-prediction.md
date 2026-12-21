# XI · Probability and prediction

## 12C.1c.1 · One number and two possible targets

At the initial assessment a service assigns a 15% probability that this ulcer will heal within 16 weeks. What can a consumer obtain directly? A probability for a defined event, conditional on the stated information. For an exhaustive binary outcome, the complement is mathematically recoverable. Assign a complete distribution only when the specification gives the result that meaning. Healing gets 0.15 and its complement gets 0.85. It has supplied neither an assurance of nonhealing nor an action recommendation.

The example is hypothetical. Before calling an endpoint binary, specify how death, amputation and incomplete follow-up affect the outcome definition and ascertainment. Failure to observe healing is different from observing failure to heal. Changing the strategy for post-baseline treatment can change the target itself [T04].

### Parameter or outcome?

Let Y equal one for healing and zero otherwise. For a profile x, p(x) = P(Y = 1 given X = x). Estimating p(x) targets a conditional probability. Predicting the outcome of ulcer i targets an unobserved Y for that case. Under a Bernoulli model one value can answer both requests, although the targets differ. Cox distinguishes parameters from unobserved random variables and explains why the formal separation becomes less pronounced in Bayesian analysis [S55]. A predictive distribution is a standard way to forecast [T02].

A frequentist reference to long-run occurrences, a propensity attributed to a system, a degree of belief and evidential interpretations can motivate the same number. A probability derived from equally possible alternatives may be exact under its specification. Dawid examines the difficult passage between group and individual understandings [T01]. Preserve the declared claim. Avoid inferring an estimation method, calibration or unique personal propensity from the number.

## Enumeration and extrapolation

Consider a hospital with 10,000 patients and 1,500 events in a defined year. Assume complete observation and one binary outcome per patient.

| Information request | Direct answer | Additional commitment |
| --- | --- | --- |
| How many events occurred? | 1,500 | Count within the defined collection |
| What fraction had the event? | 15% | Ratio of two counts |
| What chance under uniform selection of one member? | 15% | Specified random selection |
| What fraction in a sample of 1,000 with 150 events? | 15% | Exact description of that sample |
| What proportion in a larger target population? | Estimated 15% | Inference under a justified sampling design |
| What chance for a new case? | Possibly 15% | A prediction using an applicable reference population |

A census removes sampling error for the enumerated population. Measurement, coverage and processing errors can remain [T05]. Even a census can become evidence for estimating a continuing process. In the other direction, the sample proportion is exact for that sample. Which population is being described determines whether estimation is involved.

## Before occurrence or before ascertainment?

The Latin roots of prediction suggest saying beforehand [T06]. Clinical usage includes diagnosis of a state already present as well as prognosis [S09]. Keep four clocks separate. The information origin sets what could be known, the target time locates the phenomenon, ascertainment locates discovery, and execution locates the computation. A 2026 replay using a 2020 information boundary can forecast a 2021 event relative to 2020. Check later information leakage separately.

Predicting an infection now differs from forecasting tomorrow’s assay. A forecast can be a point value and a present-state prediction can be probabilistic. Test temporal orientation separately from probability and estimation. Neither probability nor prediction includes every instance of the other.

## Prototype C3-10020-6

The prototype describes area and duration as inputs. The inspected demonstration implementation maps four groups to probabilities [T07, T08]. The values below come from that implementation. Its equality conventions are specification choices. The source revision differs from the revision cited in the prototype.

| Area in cm² | Duration in weeks | Assigned probability |
| --- | --- | --- |
| At least 2 | At least 8 | 20.3% |
| At least 2 | Below 8 | 30.4% |
| Below 2 | At least 8 | 44.8% |
| Below 2 | Below 8 | 63.1% |

For 3 cm² and ten weeks the group asserts two facts about initial characteristics. The 20.3% characterizes a prospect of healing. A recalibration could change the second while preserving the first. The decimal 0.203 and 20.3% express the same value. One-to-one correspondence in a table is weaker evidence of equivalence than conversion by definition.

A probability category describes the probability. A predicted outcome category describes the ulcer’s anticipated state. A recommendation expresses what to do. The first can be “moderate” while a 0.50 decision threshold maps a 0.49 probability to predicted nonhealing. Ask which products were actually returned. See H1 for the unresolved assignment collision.
