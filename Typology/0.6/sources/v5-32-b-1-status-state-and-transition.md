# 32 · B.1 · Status, state and transition

A state describes a configuration of specified characteristics at a relevant time. A recorded status is a statement about that configuration. The distinction matters when observations are intermittent or classifications are uncertain. A transition relates states in an ordering. Some conventions admit a transition to the same state. A change of state requires a difference.

## Cardiac allograft vasculopathy

The msm tutorial pairs consecutive observations in transplant follow-up [W01]. Rows start at the earlier observation. Columns show the next observed condition or death.

| Earlier status | None | Mild | Severe | Death |
| --- | --- | --- | --- | --- |
| No CAV | 1,367 | 204 | 44 | 148 |
| Mild CAV | 46 | 134 | 54 | 48 |
| Severe CAV | 4 | 13 | 107 | 55 |

The 44 pairs from no CAV to severe CAV coexist with a model disallowing that direct jump. Mild disease can intervene between examinations. The data establish endpoint pairs. They leave the intervening sequence uncertain. A diagonal pair likewise allows departure and return.

## Three distinct questions

Which status was recorded? Which transitions are allowed by the model? Which states can be reached through one or more steps? These return, respectively, an attributed status, a direct relation and a reachability relation. A square table could display either relation.

Keep State available as a referent. Set aside History as a general result name. Claiming to compute a person’s history exceeds what a bounded set of observations establishes. Past Statuses remains tentative. Specify the observed interval, coverage and source when consequential.
