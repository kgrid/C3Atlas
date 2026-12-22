# 80 · D · Scoring, converting and interpreting

The PHQ-9 item scores 2, 2, 1, 2, 1, 1, 2, 1, 0 sum to 12. The conventional range 10–14 carries a moderate classification [X44]. Prototype C3-10007-3 accepts the total and returns text. Its input cannot recover the individual responses. Inspect the words returned before assigning classification or recommendation. LOINC distinguishes the property Score from the quantitative scale type.

## PROMIS Adult Depression 4a, version 1.0 [X45]

| Raw total | Table T-score | Standard error |
| --- | --- | --- |
| 4 | 41.0 | 6.2 |
| 5 | 49.0 | 3.2 |
| 7 | 53.9 | 2.4 |
| 8 | 55.7 | 2.3 |

The T metric centers a reference population at 50 with a standard deviation of 10 [X46]. The table shows unequal changes for equal raw increments. A standard error concerns uncertainty about the score estimate. The HealthMeasures service can use item identity and response patterns [X47]. Different patterns with identical totals can yield different T-scores. The table and the service establish distinct input requirements.

## Which claims can a score support?

A score assigns a value under an assessment convention. A scale score locates a subject on an assessment scale. A rating, sum, transformed score, individual domain, profile and standard error may be separately useful. Numeric appearance cannot establish comparable intervals, a meaningful zero, or that 20 represents twice the symptom burden of 10. A raw change can differ from reliable change, personal importance and causal attribution.
