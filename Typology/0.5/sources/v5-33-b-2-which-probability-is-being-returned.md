# 33 · B.2 · Which probability is being returned?

Start free of CAV at time zero. Use the continuous-time model worked in the msm manual [W01–W04]. The values below concern that fitted example. They are unsuitable as clinical estimates for a new patient.

| Question | Value | What counts |
| --- | --- | --- |
| Is severe CAV the next different state? | 0 | Only a direct jump to severe disease. |
| Is severe CAV occupied at year ten? | 0.0879 | Any admissible route ending there at ten years. |
| Has severe CAV been reached by year ten? | About 0.357 | A visit at any qualifying time, including a visit followed by departure. |
| Is there no CAV at year ten? | 0.3094 | Absence at the endpoint, including return. |
| Has the initial CAV-free state persisted throughout? | About 0.182 | No exit from the initial state. |

The difference of approximately 0.127 between the last two probabilities corresponds to leaving and returning by year ten. The continuous-residence calculation uses exp(−10 / 5.869552). First passage can be calculated by making severe disease absorbing for that question. The source package provides a numerical reproduction using rounded model inputs.

## What a matrix promises

A count reports pairs. An intensity reports an instantaneous rate with inverse-time units. A transition probability reports a conditional chance over a stated interval. Row distributions conditional on different starting states do not by themselves specify the joint distribution of starting and ending states.

Distinguish a prohibited jump, a zero observed count and an undefined proportion when no starting observations exist. The display value zero cannot safely stand for all three.
