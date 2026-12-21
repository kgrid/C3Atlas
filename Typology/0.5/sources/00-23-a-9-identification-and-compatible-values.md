# 23 · A.9 · Identification and compatible values

## What do the margins leave open?

For two events with probabilities 0.20 and 0.30, their intersection can range from 0 to 0.20. Their union can range from 0.30 to 0.50. Independence would narrow the possibilities. It cannot be inferred from the two margins.

Now consider three constructed populations of 1,000 people. In each, five-year stroke risk is 10% under control and 7% under treatment. Each individual has two hypothetical outcomes. “Helped” means a stroke only under control. “Harmed” means a stroke only under treatment. These joint outcomes are illustrative possibilities [V16].

| Population | Helped | Harmed | Stroke under both | Neither |
| --- | --- | --- | --- | --- |
| A | 30 | 0 | 70 | 900 |
| B | 50 | 20 | 50 | 880 |
| C | 100 | 70 | 0 | 830 |

In each row the control count is helped plus both. The treatment count is harmed plus both. The net reduction is three percentage points, corresponding to a rounded number needed to treat of 34. The proportion helped ranges from 3% to 10%, the proportion harmed from 0% to 7%. These ranges are linked. The difference must be 3 percentage points.

## A precise marginal answer can coexist with an unidentified joint answer

Even exact margins would leave this ambiguity. Estimating the margins more precisely addresses sampling uncertainty. Identifiability asks whether the information and assumptions uniquely determine the target. A confidence interval and an identification interval answer different questions. The cfid software illustrates computation of identification expressions under specified models [V17].

Preserve Bounds and the more specific Identification Bounds (Q37). Numerical limits do not in general enumerate every compatible value. A list of possible diagnoses or feasible schedules can instead be a Member Enumeration qualified by possibility or feasibility. Defer Compatible Alternatives as an independent GCRT. That disposition is an editorial recommendation following clarification, open to review.
