# II · C3Atlas positions

## The unit of identification

> C3Atlas identifies what can be computed from what, independently of how.

R1 gives the current mission in terms of identifying and discovering accumulated accomplishments in practice and clinically oriented research. The earlier aspiration for a universally understood vocabulary also foregrounded communication and accounting. Both matter. The repository wording governs quotations of the mission.

R2 §2 defines a clinical computational capability as “the ability to produce a specified kind or collection of kinds of clinically meaningful information from specified kinds of input information, irrespective of the computational method employed.”

### Five objects to keep separate

| Object | Example | What changes it |
|---|---|---|
| Capability | Estimate GFR from specified clinical inputs | A meaningful change in required information or result |
| Exercise | One computation for one case | A different run, time or patient |
| Result instance | A particular eGFR value | The information produced on that occasion |
| Implementation | A service exposing the computation | Software, deployment or version changes |
| General type | Quantity estimate | Revision of the classification or its application |

The Computational Input Specification (CIS) and Computational Result Specification (CRS) identify the information on the two sides. The typology adds general distinctions across many such pairs. A type cannot identify a capability uniquely. An estimate based on age, sex and creatinine, one based on age, sex and cystatin C, and one requiring both markers can share a result type while remaining distinct.

### What independence of method permits

A proprietary algorithm can qualify when the meanings on both sides are intelligible. A file name alone will seldom establish what the computation consumes. A declared named score may define a particular result, even when a formula is associated with that name. Establish whether a changed formula changes the intended referent, scale or interpretation. A version change alone supplies insufficient grounds for another identity.

## Realization, inclusion and curation

R3 establishes four tests. They should be applied before a disagreement about type labels delays inclusion.

| Test | Evidence to seek | Failure to avoid |
|---|---|---|
| Realization | Credible evidence that the specified result has been computed from these kinds of inputs | Inferring realization from mathematical possibility |
| Clinical relevance | An identifiable purpose in practice or clinically oriented research | Grading merit as a condition of registration |
| Definitional sufficiency | Intelligible essential meanings for inputs and results | Accepting opaque files or unqualified labels as sufficient |
| Distinctness | A meaningful difference from represented capabilities | Counting vendors or algorithms as new capabilities |

Historical realizations and documented working prototypes can matter. Merely imagining a capability supports investigation or a suggestion. It cannot substitute for evidence of realization. Current availability in a particular institution is another question. Clinical practice and clinical research overlap, often within one learning process. Forcing a mutually exclusive domain choice would discard that overlap.

### Four authoring obligations

Under R4 the substantive mandatory contributions are the capability name, CIS, CRS and evidence of realization. Definition, knowledge basis and typological classification are optional. C3Atlas assigns the identifier, curatorial level and record status. The system records creation and modification times. The checked template has twelve elements.

A Suggested capability precedes inclusion. Basic and Refined describe curatorial development. Current and Archived concern record status. A record becomes Refined when one Basic element meets its Refined specification or one exclusively Refined element is populated to specification. All Basic requirements continue. Refinement can remain selective throughout the life of the record.

> C3Atlas can aspire to comprehensive coverage of clinical computational capabilities without aspiring to exhaustive and always up to date records about each capability.

That working limitation recognizes finite curatorial resources. It also guards against a common error in classification design. Requiring a deep epistemic or methodological description for every record could undermine coverage of the very long tail the project seeks to preserve.

