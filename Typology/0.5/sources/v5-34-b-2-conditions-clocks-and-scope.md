# 34 · B.2 · Conditions, clocks and scope

> “From what state, at what time, under what conditions, until when?” is a useful prompt for writing a result specification.

A ten-year risk from transplant and a ten-year risk conditional on surviving five years after transplant answer different questions. Even a common endpoint at year ten leaves different intervals at risk. A model may depend on time since entry, attained age, calendar date or duration already spent in a state.

| Location | Example | Consequence |
| --- | --- | --- |
| CIS | The caller supplies a starting state and elapsed time. | These are inputs a prospective user must be able to supply. |
| CRS | Each row gives endpoint probabilities conditional on its labeled starting state. | The conditioning states may all appear in the output. |
| Applicability | The offering covers transplant recipients meeting stated eligibility criteria. | Eligibility limits the intended population. It need not be a variable entered on each request. |
| Returned function | A curve maps elapsed time to a probability. | The curve itself may be supplied. Repeated access at chosen times is a different promise. |

## When does a transition matrix add a type?

Probability and a matrix description together still leave the axes and conditioning unspecified. “Transition probability matrix” is economical when its conventional meaning applies. A specific matrix may require labels for origin, destination, horizon, competing events and conditioning. Test Rate as a candidate where an actual capability supplies an intensity. Rate remains open.

The same caution applies to Markov assumptions. Use them to interpret a documented model. Leave them unassigned when the available account reports only the results.
