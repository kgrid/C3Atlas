# 03 · A.1 · Propositions, predicates and questions

## What does 0.20 say?

An illustrative healing result of 0.20 is intelligible as a decimal. Its clinical meaning depends on the question, target and declared interpretation. A type such as double permits numerical operations across many domains. Value, precision and logical fidelity can survive transmission even if a recipient loses the association with a clinical event. The same value can represent an observed fraction, a probability, a coefficient or a membership degree.

**Abstraction** sets aside distinctions irrelevant to an operation. **Decontextualization** separates information from context needed to interpret it. **Recontextualization** recovers or supplies that context, sometimes incorrectly. The first need not cause the second. A schema, label, annotation, unit-aware type, specification or identifier can preserve an association outside an arithmetic operation. F# units of measure illustrate partial protection at compile time [U24]. A unit alone cannot identify the endpoint or horizon of a probability.

VALUE.md [U02] now addresses preservation, transmission, standardization and recovery of meaning. Associating a capability identifier with an output can link it to specifications of its inputs and results. Particular observations, subject, time, provenance and version may still matter.

## Four concepts in ordinary language



| Concept | Working meaning | Clinical illustration |
| --- | --- | --- |
| Predicate | An expression for a property, condition or relation with places for entities. | Contains an opioid, applied to a regimen. |
| Proposition | Content that can be true or false under a sufficiently specified interpretation. | The supplied regimen contains an opioid. |
| Assertion | Presenting a proposition as holding. | The record reports an opioid. Attribution to a record is part of the claim. |
| Question | The matter an answer would address, independent of wording or an act of asking. | Does the supplied regimen contain an opioid? |


A patient’s denial, a record’s report of a denial and a clinical conclusion about the patient have different contents. No beliefs or authority need be attributed to software. Clinical NLP also uses assertion for contextual status [U04–U08, U13]. Proposition and Assertion are too broad as default general result types.

Let p be healing by week 16. A returned estimate of 0.20 expresses a claim about a probability assigned to p. The event, the claim about the event and the question answered occupy different positions. As a semantic check, can a reader reconstruct the direct answer from the CRS and a returned value? The test should also work for a set, curve, identifier or generated model.

## The predicate can stay fixed while the question changes

For contains(regimen, medication), fixing both arguments permits an existence test. Fixing only the regimen permits identification of medications. Fixing the medication permits identification of regimens. Counting matching pairs changes the result yet again. SPARQL ASK, SELECT and COUNT illustrate these operations over represented information [U09]. Matching a graph and establishing actual medication use require different specifications.

A finite set of 256 possibilities can be distinguished by eight suitably chosen binary questions. Recovering the index does not recover its interpretation without the shared code. Aristotelian dialectic and division are historical precedents for binary questions. They do not establish universal finite binary reduction. Arbitrary exact real values illustrate the limit [U25–U26].

## Generalized result questions

> A generalized result question expresses the kind of question a result answers while abstracting from individual values and circumstances that do not change the kind of information provided.

Question semantics distinguishes an interrogative sentence, what it asks and the act of asking [U07]. A background process can supply an answer without anyone issuing a query. Test whether every realized capability can be described by at least one meaningful question. An identifier assigned in a namespace or a model constructed from observations can answer a question even if the object comes into existence in producing the answer.



| Level | Example |
| --- | --- |
| Individual exercise | What healing probability is assigned to this ulcer at this assessment? |
| Capability | Given initial area and duration, what 16-week healing probability is associated with the assigned group? |
| General result | What probability is assigned to the specified event under the stated conditions? |
| Discovery | Which capabilities can supply such a probability from the observations available to me? |
| Competency | Can a consumer distinguish a probability producer from a probability consumer? |


Retain the question together with a direct answer form. Avoid leading presuppositions about existence, uniqueness, causation or benefit. Specify one, some, all or the highest-ranked subset when coverage matters. A question can be useful without expressing every detail. Avoid branching tests that make assignments depend on the order of questions.

The proposal to maintain a routine list of nearby unanswered questions was withdrawn. Compare documented meanings where ambiguity actually arises. The ability to decompose a question is insufficient to establish multiple capabilities. Interval endpoints, coordinates, model parameters and members of an ordered list make useful checks.

Floridi’s questions about how something came about can seek an origin, mechanism or purpose [U27]. An account of the patient’s condition, an explanation of a prediction and the provenance of the result can each involve different targets. The relationship is relevant to later work on explanations and computational order.
