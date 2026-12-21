# 19 · A.7 · The Opaque Implementation Test

> Given sufficient computational input and result specifications, can a curator make the proposed distinction with the method, algorithm and implementation entirely withheld?

## A documented prostate risk example

C3-10003-2 raises a question of result unity [U03]. The underlying clinical example distinguishes no cancer, low-grade cancer and high-grade cancer on biopsy [V09]. The examined service and program supply complementary evidence [V10, V11]. The following values are percentages rounded independently.

| Source of figures | No cancer | Low grade | High grade |
| --- | --- | --- | --- |
| Service example | 91.6564 | 6.9751 | 1.3685 |
| Earlier calculation using the illustrated inputs | 85.7519 | 9.6969 | 4.5512 |

The earlier calculation used age 54, PSA 1.1 and indicators DRE, PriorBiop, FamHist and AA set to 1. The example values may have been supplied independently. No conclusion about accuracy, version equivalence or the origin of the difference is warranted. Neither row is an observed outcome distribution.

A shared denominator and exhaustive outcome categories support interpreting the result as a single predictive distribution. Three fields alone would be insufficient. A complete logical specification could supply all the information needed. The program helped examine this example. Access to it cannot become a precondition for classification.

## Procedure for milestones 3 and 5

1. Supply only the computational input specification (CIS), CRS and relevant declared meanings. Withhold implementation details.
2. Record the proposed distinction and the passage supporting it. If a meaning is missing, record the gap and allow a curator to abstain.
3. Ask whether a fuller statement of what is supplied could close the gap. If so, distinguish sparse evidence from a defect in the proposed distinction.
4. Exclude a distinction that inherently depends on learning how the computation works. Optional inspection of an implementation for research cannot rescue such a requirement.

Run the comparison on differently expressed specifications as well as proprietary examples. The test is part of the research plan. Its performance has yet to be measured.
