# 22 · A.9 · Can the question be answered?

> Information sufficiency is the adequacy of available information for answering a specified question under specified conditions.

## The same evidence can suffice for one question

A constructed cohort contains 1,000 people. There are 150 known events, 750 known non-events and 100 missing outcomes. Assume one binary outcome per person and no restrictions on the missing outcomes. The full-cohort proportion can be any of 101 values from 15% to 25% in steps of 0.1 percentage point.

| Question | Direct answer | Is the information sufficient? |
| --- | --- | --- |
| What is the exact proportion? | The exact value remains undetermined. | No |
| Did more than 30% experience the event? | No. | Yes |
| Did more than 20% experience it? | Both answers remain possible. | No |
| What are the sharp lower and upper bounds? | 15% and 25%. | Yes |

For the strict 20% threshold, finding 51 further events settles the answer in favor of yes. Finding 50 further non-events settles it in favor of no. In the worst case it takes all 100 observations. These limits follow from the constructed case. A capability returning only the counts does not thereby return the bounds or a stopping rule.

## Which kind of limit is supplied?

An impossibility depends on premises. Infeasibility concerns joint satisfaction of constraints. Three one-hour exams cannot fit into two one-hour slots on a single machine under a no-overlap rule. A search that ended without a solution may leave feasibility unknown. A solver’s INFEASIBLE and UNKNOWN statuses illustrate this distinction [V15]. A computed extra hour, a proposed revised schedule and an explanation of conflicting constraints would be other results.

Determining that the question admits a unique answer differs from returning that answer. Retain Determinacy Finding as a candidate. The question, the available information and the standard for an adequate answer belong together. Preserve feasibility and identifiability as more specific possibilities. This is a description of explicitly supplied limits, with no implied assessment of a capability by C3Atlas.
