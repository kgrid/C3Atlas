# XVIII · Composition, order and riders

## Graphs, Panels, riders and computational orders

The following distinctions prevent several superficially similar relationships from being treated as one.

| Relationship | Governing question |
|---|---|
| Information dependency | Can this result supply information required by another capability? |
| Execution dependency | Must this specific implementation run before another? |
| Panel membership | Are these particular capabilities jointly needed for a recurring task? |
| Rider relationship | Does the additional result concern only another result? |
| Computational order | What is the computation principally about? |
| Profile | What capabilities are associated with an actor or environment? |

A Graph can describe potential information flow without mandating execution in a fixed sequence [R6]. A Panel has determinate membership. An “any one of three eGFR calculations” condition expresses alternatives, unsuitable for a single Panel. Different established collections can support the same task [R7].

### Correcting an earlier shortcut

R5 uses the subject matter of the result. A patient treatment recommendation remains first-order even if it consumes ten previous results. A recommendation identifying which first-order calculations to run, in what priority and how often, is second-order. A recommendation selecting among the selectors is third-order. An entire EHR as input does not raise the order by itself.

This correction supersedes an earlier shorthand that placed a menu of patient-specific computations at third order merely because it followed several computations. Order is also independent of algorithmic complexity, human oversight and the number of nodes in a graph.

### A consequence for users

A single information system can offer several first-order results, second-order advice concerning which ones matter and a display policy choosing what to show. A profile describes support for those capabilities [R8]. It cannot establish that all were exercised for a given patient.

## Riders and the limits of decomposition

The user's proposed rider gives additional information exclusively about a previously computed result. A broader proposal allows one or more other results, including concurrent production. Retain both wordings until the temporal and plurality questions are decided.

### Test the referent

An identifier minted exclusively for a particular forecast is a strong rider candidate. An identifier for the patient described by that forecast has a different referent. An explanation of a particular result can qualify. A population-level performance study of its model may instead concern the model across exercises.

A confidence interval may be a reusable companion to an estimate while targeting a parameter. An estimated standard error may describe a sampling distribution. An assessment of the integrity of one reported result has a different target again. Preserve separate capability candidates while recording the exact claim before applying rider status. Exclusivity concerns what is conveyed. Additional inputs may be required.

### Four sources of apparent unity

Presentation unity means several results appear in one view. Structural unity means they share a data object. Computational unity means they come from one invocation. Semantic unity means a result conveys an integrated meaning. Only the last directly addresses whether a distinct integrated result exists.

A multistage computation can deliver one scalar. A single retrieval can deliver a compound object. A recommendation may follow parallel benefit and harm forecasts, an eligibility finding and a comparison. A separate combined interpretation may be valuable. No rule requires a record for every arithmetic step, nor must internal stages be visible to establish the final capability.

A practical question is whether a general capability can serve as a rider only in some arrangements. If so, a qualified relation between records or exercises is preferable to a permanent class membership. This remains open.

## Working agreement after 12C.1c.4

> Shared target of characterization means that two computational results characterize the same underlying matter. Result-specific characterization means that one computational result provides information specifically concerning another computational result.

Use these relationships before deciding rider status. A conventional interval for prevalence and its point estimate generally share prevalence as their target. A result integrity check may concern only one issued value. An explanation may concern a particular exercise, the general model or the clinical proposition independently of its production.

### A test of exclusivity

Replace a report with a different report about the same target. Would the additional answer still refer to the same thing? An identifier minted for the first report would not transfer. A population parameter could stay fixed. An error bound on this exact approximation depends on which approximation is examined. A standard error may describe the estimator across possible samples. Inspect the direct claim before deciding.

The original narrow rider requires an earlier result and exclusive aboutness. The broader alternative permits concurrent or plural targets. Neither timing nor plurality has been settled. A general capability may play this role on some occasions. Test a relation between exercises alongside a relation between capability records. Keep identity, rider status, order and Panel membership independent.
