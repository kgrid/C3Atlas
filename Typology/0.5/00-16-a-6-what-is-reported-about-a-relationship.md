# 16 · A.6 · What is reported about a relationship?

## Two cohorts with sixty people in common

In a constructed comparison A has 80 members, B has 100 and their intersection has 60. The relationship under study is overlap. A finding, count, proportion and symmetric index supply different information about it.

| Question | Calculation | Result |
| --- | --- | --- |
| Is any member shared? | 60 > 0 | Yes |
| How many are shared? | Size of intersection | 60 |
| How much of B is covered by A? | 60 / 100 | 60% |
| How much of A is covered by B? | 60 / 80 | 75% |
| What is the Jaccard similarity? | 60 / (80 + 100 − 60) | 0.50 |
| What is the Dice similarity? | 120 / (80 + 100) | About 0.667 |

If B is explicitly treated as the reference and A as retrieved, the two directional fractions can be interpreted as recall and precision respectively. Changing the role changes the interpretation. C3Atlas can describe a capability that calculates such a measure while remaining neutral about the performance of the system being measured.

## Four places a relationship can occur

A computed overlap can itself be the result. A selected cohort can stand in a subset relationship to an input. An assessment can concern an earlier result. Two registered capabilities can have convertible outputs. These four uses belong at different levels of description.

The arguments of a relationship need not all be supplied inputs. A fixed reference population might be named in the specification. A baseline could be supplied and a comparison value computed. Preserve direction, reference, time and the role of a comparator where consequential. The choice between typed relationships, qualified result names and specification text is still open.

The important distinction is between the kind of relationship and the kind of information supplied about it. A single heading Relationship would obscure much of what a searcher wants to distinguish.
