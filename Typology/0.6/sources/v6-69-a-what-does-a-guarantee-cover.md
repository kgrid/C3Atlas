# 69 · A · What does a guarantee cover?

Consider penalties 12, 7, 10, 8, 4 and 9 for arrangements A–F, with immediate neighbors in this order. B is locally optimal. E is globally optimal. D is the best found if only C, D and F have been examined. The earlier five-schedule example in §67 has different penalties.

## Constructed minimization example

| Returned information | Claim |
| --- | --- |
| An arrangement costing $104,000 | Establishes an upper bound if feasible |
| Valid lower bound of $100,000 | No admissible arrangement can cost less |
| Absolute gap of $4,000 | Maximum remaining improvement supported by these bounds |
| Relative gap of 3.85% | Gap divided by the incumbent value [X16] |
| Within 5% | A tolerance finding under this convention |

The actual remaining improvement could be zero. A bound on a fixed optimum can characterize uncertainty without a probability distribution. Feasibility, integrality and objective tolerances serve different purposes. A clinical standard of acceptability is yet another criterion.

## Separate the claim and the evidence

An optimal schedule, an assertion of optimality, an independently checkable certificate and a verification finding differ. SCIP documents proof logging and completion requirements for verification [X17]. A certificate can support a claim about a particular solution. Establish its target before treating it as a rider.

A guarantee can change what the customer receives even when the returned matrix has no field labeled “optimal.” A neighborhood that defines local optimality matters to the promise. A neighborhood used privately in search need never be disclosed to describe a feasible result.
