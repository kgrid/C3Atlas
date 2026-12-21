# 06 · Cases that distinguish competing designs

## Published examples

**Immunization forecasting [U18].** The Texas Children’s Hospital system reported vaccine, dose number and three dates. The earliest valid date reflects minimum age or interval conditions. The due date conveys recommended timing. The overdue date marks the boundary beyond the recommended interval. None of these labels by itself predicts actual administration. Test the dates separately without automatically creating three capability records.

**Clinical text [U32–U33].** The 2012 i2b2 study distinguished polarity, event type, time and modality. Its modality labels were factual, conditional, possible and proposed. Reported average precision and recall of 0.96 alongside kappa of 0.37 for modality illustrate why the evaluation should report category frequencies and more than one agreement statistic. Classifying a mention as proposed differs from proposing an intervention.

**Radiotherapy planning [U34].** A published PlanIQ example distinguished impossible, difficult, challenging and probable regions under a model of achievable dose distributions. The word probable alone supplies no calibrated probability. A graphical structure can express feasibility.

**Administrative requirements [U35].** Da Vinci Coverage Requirements Discovery illustrates coverage and authorization requirements. An authorization requirement, an authorization request and an authorization granted concern different facts. The standard provides representational precedent. Evidence of a realized capability is separately required.

## Prototype review at the 0.3 boundary

Entries in the project prototype [U03] are developmental. Appendix E retains the full set of 22. These selected re-examinations preserve the limitations of the recorded evidence.



| Prototype | Direct question or result | Curatorial consequence |
| --- | --- | --- |
| C3-10004-0 | What screening recommendation accompanies the supplied risk information? | Distinguish producing risk from interpreting it. |
| C3-10008-1 | What medication recommendation is returned for the HLA-B information? | Use the declared recommendation. Do not infer an obligation. |
| C3-10011-5 | Which opioid presence and medication details are returned for the regimen? | Scope is the supplied regimen. Actual use is a different target. |
| C3-10012-3 | Is the specified medication combination represented? | Preserve the definition of co-prescribing. |
| C3-10013-1 | What complexity index describes this regimen? | The index concerns the regimen. Individual ability requires its own explicit basis. |
| C3-10016-4 | What screening inclusion result is returned? | Title suggests advice. Value meanings and input requirements need confirmation. Abstain where necessary. |
| C3-10019-8 | Which Wagner grade and analysis status are returned? | Check score and label equivalence and the status meaning before splitting. |
| C3-10020-6 | Which prognostic group and associated healing probability are returned? | Two meaningful questions prompt granularity review. Group assignment differs from individual outcome. |
| C3-10021-4 | Which guideline branch or out-of-scope or error status is reported? | Separate scope, procedural branching and execution. String flags can express Boolean meanings. |
| C3-10022-2 | What execution burden is estimated for a contemplated course? | The contemplated course bears the qualification. Burden is the immediate target. |


## Reconstructed comparison for A.3

A and G below show candidate result meaning and structure. Hold the same input relationship and order fixed where appropriate in a full A/C/D/G comparison. Rows that lack a named source are analytical examples. They do not propose capability development.



| Case | A candidate | G candidate | Contribution of F or a relation |
| --- | --- | --- | --- |
| Earliest valid date | Temporal boundary | Date | Validity conditions constrain timing. Permission can overstate it. |
| Recommended date | Recommended timing | Date | A precise A term may suffice. |
| Actual date | Occurrence time | Date | A default actuality tag adds little. |
| Authorization required? | Requirement determination | Boolean | The answer may be no. Required alone could misstate it. |
| Authorization granted? | Authorization status | Category | An actual grant differs from general permission. |
| Treatment feasible? | Feasibility determination | Boolean | Test constraints before adding Possible. |
| Permitted treatments | Count | Integer | Permission qualifies the counted members. |
| Required monitoring | Cost estimate | Money | The requirement attaches to monitoring. |
| Admission risk | Probability | Bounded scalar | Possibility adds little. |
| Proposed event in text | Classification | Category | Modality is the object of classification. |


A capability that evaluates whether an action is required can return either answer. A typological label describing what is assessed must not silently assert the value that one execution might return. Test this distinction in both human and machine interpretation.
