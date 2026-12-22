# 35 · B.3 · Occupancy, duration and event time

In the CAV example a mean visit to the CAV-free state lasts about 5.87 years. Expected total time there from an initially CAV-free start is about 8.82 years under the model [W01]. Return visits contribute to the second quantity.

| Question | Direct answer | Detail that changes meaning |
| --- | --- | --- |
| Where is the person at t? | Status or probability of occupancy | A point in time and state definition |
| How long does this visit last? | Sojourn duration | Entry and next exit |
| How much time is spent there? | Accumulated duration | All qualifying spells and observation window |
| When does the event first occur? | Event time or elapsed time | Origin, event and competing outcomes |
| What is the chance of a visit by t? | First-passage probability | Whether earlier visits count |
| What is the expected event-free time up to t? | Restricted mean duration | Area under the specified event-free survival curve up to t |

## Incomplete follow-up

The mstate tutorial begins with 2,204 transplant recipients. Its first transitions include 1,169 platelet recoveries and 458 relapses or deaths, leaving 577 without a recorded first transition in that tabulation [W05]. Absence of a recorded event by last follow-up leaves later occurrence open. A censoring time and an event time can occupy the same numeric field.

Retain Duration for independent investigation. A duration, its expectation and a distribution over durations may all be offered. The time unit by itself identifies none of these distinctions.
