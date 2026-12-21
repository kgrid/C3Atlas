# Appendix E · Cases and prototype review

## Difficult cases for future regression tests

**New tests with findings only.** The expected distinctions below describe what should remain discoverable. They do not prescribe category assignments.

| Pair or collection | Expected distinction | What to vary |
|---|---|---|
| Same recorded address twice | Retrieval versus assertion of current residence | Date and assumption of persistence |
| Prescription and ingestion | Documented order versus exposure | Actual administration data |
| $100 due and $100 expected | Obligation versus anticipated repayment | Certainty of future performance |
| Screening eligibility and recommendation | Rule satisfaction versus preferred action | Preferences and contraindications |
| Same numerical 15% | Risk, fraction, grade or support | Target and semantics |
| Interval and point | Complementary results versus strict rider relation | Parameter, estimator or instance |
| Allergy records | Contradiction versus no evidence | Support for each proposition |
| Case-control pair and linked records | Constructed pairing versus identity | Objective of matching |
| Month-six response | Baseline change versus intervention contrast | Untreated comparator |
| Selection of a selector | Order versus chain depth | Subject of selection |
| Array of probabilities | Marginals versus joint distribution | Dependence information |
| Two thresholds | Separate assignments versus a single partition | Equality and missing values |
| Model and explanation | Global behavior versus one exercise | Reference case and explanation target |

For each test preserve source, input information, explicit result, unanswered question, competing descriptions, reason for disagreement and adjudication status. A regression occurs when a formerly answerable question becomes unavailable or a known difference disappears without an explicit rationale.

## Prototype review · 1–7

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10001-6 · Three-year liver cancer risk prediction | Numeric risk result | Is the output an absolute event probability or another numeric risk measure? Verify origin and horizon. |
| C3-10002-4 · Three-year liver cancer risk interpretation | Interpretation / recommendation | Does the service supply an interpretation, an action recommendation or both? |
| C3-10003-2 · Prostate cancer risk calculation | Array of risk results | Which events and conditioning assumptions distinguish the array entries? Is there joint information? |
| C3-10004-0 · Six-year lung cancer risk interpretation | Screening recommendation | Does the six-year horizon describe the risk input or a time for the recommended screening? |
| C3-10005-7 · Six-year lung cancer risk prediction | Numeric risk result | What event and population define this probability? Compare with the recommendation task. |
| C3-10006-5 · Prostate cancer risk interpretation | Screening recommendation | Which prostate cancer risks support the recommendation and are they independently available? |
| C3-10007-3 · PHQ-9 total score interpretation | Text interpretation | Does the text supply a severity class, a further interpretation or an action? |

## Prototype review · 8–14

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10008-1 · HLA-B–based abacavir recommendations | Structured recommendation | What distinction is made between a genotype finding and advice for a drug? |
| C3-10009-9 · CYP2C19-based clopidogrel recommendations | Structured recommendation | Does a predicted phenotype appear as a separate result alongside advice? |
| C3-10010-7 · CYP2C19 genotype-to-phenotype translation | Diplotype and phenotype | Are diplotype and phenotype both computed, and can either be obtained independently? |
| C3-10011-5 · Opioid presence detection | Opioid-presence result with medication detail | What is detected in which sources? Is medication detail a separate result or supporting evidence? |
| C3-10012-3 · Opioid–benzodiazepine co-prescribing detection | Combination-detection result | Does co-prescribing mean overlapping active orders, dispensing or inferred exposure? |
| C3-10013-1 · Medication Regimen Complexity Index calculation | Medication Regimen Complexity Index | Is the index alone returned or are components independently reported? |
| C3-10014-9 · Post-PCI bleeding risk estimation | Estimated bleeding risk | What interval, reference treatment and definition of bleeding are used? |

## Prototype review · 15–22

R9 snapshot. Original titles and output descriptions are preserved for traceability. Questions are new. No assignments adopted.

| Prototype and title | Output as supplied | Question for the curator |
|---|---|---|
| C3-10015-6 · Post-PCI myocardial infarction / stent-thrombosis risk estimation | Estimated MI / stent-thrombosis risk | Is the endpoint composite or are two probabilities provided? |
| C3-10016-4 · Abdominal aortic aneurysm screening recommendation | Screening inclusion result | Does inclusion in a screening group carry an explicit recommendation? |
| C3-10017-2 · Prediabetes and type 2 diabetes screening recommendation | Screening inclusion result | Is the result a shared eligibility finding for two conditions or distinct conclusions? |
| C3-10018-0 · Statin primary-prevention recommendation | Statin-use inclusion result | Does inclusion mean meeting a rule, recommendation to use, or an actual decision? |
| C3-10019-8 · Meggitt–Wagner diabetic-foot lesion classification | Wagner score, grade label, and analysis status | Do grade and score encode the same class? Separate analysis status from lesion severity. |
| C3-10020-6 · Diabetic-foot ulcer healing prognosis at 16 weeks | Prognostic group and healing probability | Does the prognostic group derive from the healing probability or an independent model output? |
| C3-10021-4 · Diabetic-foot ulcer HBOT guideline-branch determination | Guideline-branch result or out-of-scope / error status | How are branch selection, scope applicability and execution error distinguished? |
| C3-10022-2 · Outpatient HBOT regimen execution-burden estimation | Regimen range and burden analysis | Which parts describe the regimen specification and which quantify execution burden? |

## Prototype labels and competency questions

The prototype presents several kinds of descriptors together. The counts below reproduce its category field at the pinned revision. They describe the sample, not the frequency of types in healthcare.

| Existing category | Records |
|---|---|
| Prediction and stratification | 6 |
| Clinical decision support | 7 |
| Medication and treatment | 6 |
| Laboratory and diagnostic | 2 |
| Workflow and operational | 1 |

### Findings and competency questions

The labels combine functions, clinical topics, settings and intended uses. A drug recommendation can fall under medication, decision support and a recommendation type simultaneously. Testing should preserve the original category, operation and output strings while evaluating a separate interpretation of each result.

1. Can a catalog user distinguish risk production from interpretation and advice for the same clinical subject?
2. Can an agent identify which records could use an already available probability and which require raw observations?
3. Can a curator identify possible duplicate capabilities implemented by different services without conflating different input requirements?
4. Can a researcher count the number of distinct forecast capabilities without counting software items or output columns?
5. Can a reader distinguish a valid indeterminate finding from a system failure?
6. Can an institution distinguish computations that have been realized somewhere from those supported by its own profile?

## Additional review prompts in 0.2


| Prototype | Prompt |
| --- | --- |
| C3-10001-6 | Test numerical risk versus probability before calling this a Bernoulli forecast. |
| C3-10002-4 | Separate verbal probability, interpretation and advice. |
| C3-10003-2 | Abstain on joint information. Establish endpoint and dependence for each item. |
| C3-10016-4 | Establish whether meeting a rule communicates advice. |
| C3-10019-8 | Test invertibility separately from shared meaning and execution status. |
| C3-10020-6 | Distinguish the area-duration group from its assigned probability. Verify the pinned implementation before adjudication. |
