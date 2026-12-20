# IV · Scope and granularity

## Where informational computation ends

Parasuraman, Sheridan and Wickens distinguish acquisition, analysis, decision and action selection, and action implementation [S03]. The working boundary includes informational products of the first three. It excludes implementation of actions, whether physical or digital. The degree to which each function is automated is a separate property.

| In-scope candidate | Related implementation outside the working scope |
|---|---|
| A computed dose specification | Driving an infusion pump |
| A proposed or selected order | Committing an order transaction |
| A computed message payload with clinical meaning | Delivering the message |
| A next-step finding in a procedure | Performing that step |
| A query definition for a cohort | Saving a query file as an incidental side effect |

The pure-function analogy was useful because it surfaced software side effects. It does not impose a purity requirement. A stateful service can produce an independently meaningful informational result. Hardware and memory changes inherent in computation fall below the level of description of interest.

### A difficult case

An identifier service can compute a candidate value, authoritatively associate it with an entity and return confirmation. Those outputs say different things. A transaction may be necessary for an assignment to become authoritative. The database write remains an implementation activity. The returned designation or confirmation may merit a record when separately meaningful and realized in clinical work.

An implementation log that reports a successful write needs an independent clinical or research purpose to qualify. Routine internal operations do not acquire a clinical purpose solely because a hospital operates the computer.

### Operational proxies

A record showing a current opioid prescription and a report of actual ingestion concern different phenomena. C3Atlas may register the former even if the latter motivated its use. Describe the explicit result faithfully. Where justified, refinement can state what further inference a consumer would have to make.

## When to separate results

> As a general rule, computational results having distinct informational meanings and capable of separate computational realization warrant consideration as distinct clinical computational capabilities, even when routinely computed, presented, or interpreted together.

This working rule operationalizes R2 and R3. It preserves the repository's allowance for a specified collection. It offers grounds for investigation rather than an automatic one-field-per-record rule.

### A curator’s sequence

1. Write an answer sentence for each apparent output. Identify its subject, target, time and reference. State what a consumer would learn directly.
2. Ask whether one answer can vary while another is fixed. A risk category can remain fixed across many probability values. The person can receive different recommendations at the same probability under different policies.
3. Ask whether the outputs have distinct, meaningful uses or separate realizations. Look for evidence. Additional computational work is a clue. It does not by itself establish another capability.
4. Check whether the apparent components jointly constitute one result. The two bounds of an interval usually serve one interval meaning. A coordinate pair may identify one location.
5. Preserve dependencies, recurring collections and integrated interpretations through appropriate relations. Verify each proposed identity independently.

### The decisive example

An event probability, a categorical interpretation of it and a recommendation for prevention express three kinds of information. One software item can exhibit all three capabilities. A combined interpretation can itself warrant a further record if it conveys a separately computable conclusion.

A point estimate and a confidence interval similarly deserve separate consideration. They can be produced independently and answer different questions. A recurring need to view both could support a fixed Panel. Neither their shared display nor the use of specialized statistics establishes that every interval is a rider. The target of the interval matters.

This rule prevents two opposite failures. Taking a software product as the unit hides meaningful computations. Chasing every arithmetic intermediate obscures the clinical result and makes opaque systems impossible to register.

