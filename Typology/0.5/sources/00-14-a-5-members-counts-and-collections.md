# 14 · A.5 · Members, counts and collections

> A computational result can be inherently plural in its informational content while remaining a single computational result.

## One cohort, several questions

In this constructed case a universe contains 100 people. Twelve meet a rule, and a service returns five qualifying identifiers. The following questions can be answered separately if the requisite information is available.

| Question | Illustrative answer | Candidate description |
| --- | --- | --- |
| Does person p qualify? | Yes. | Membership Finding |
| Does anyone qualify? | Yes. | Existence Finding |
| How many qualify? | Twelve people. | Count |
| Which people were returned? | Five identified members. | Member Enumeration |
| Which one was selected? | Person p. | Selection |
| In what order? | A ranked list of five. | Ranking |
| What fraction of those qualifying was returned? | 5/12. | Extent of Coverage |

Member Enumeration is the preferred expression. Declaring that a specified person belongs to a set and assigning a person a class can coincide in a particular case. Preserve both candidates. A membership question can concern a named set fixed in advance. A classification question can ask which class to assign. Presence remains open where it overlaps with existence or occurrence.

## What constitutes the collection?

Three visits by one patient yield three events and one distinct patient. A sequence can preserve timing. A multiset can preserve repetitions. A set can disregard repetitions. Interpret “all” and complements relative to an explicit universe, eligibility period and criterion of identity. A record of no qualifying observation cannot establish the absence of the underlying condition by itself.

The FHIR ValueSet operations illustrate the distinction between testing a code and expanding a set [V03, V04]. The former addresses a proposed member. The latter can return a collection. These operations exemplify information patterns. Their inclusion here confers no registration status.
