# 12 · A.4 · Explicitness and logical consequence

> Explicitness is the degree to which the meaning of a computational result is evident from the information it provides.

## What follows from a returned probability?

Consider a constructed binary example based on the healing question in section 02. Assume a defined event, time origin and 16-week horizon. Healing and its complement exhaust the possibilities under the stated interpretation. Missing observation is a separate issue.

| Specification or act | What the result supplies |
| --- | --- |
| Return P(healing) = 0.15. | A probability concerning the specified event. A recipient can derive 0.85. |
| Return the Bernoulli law parameterized by 0.15. | A specification of the full binary law. One number can convey that law. |
| Compute and return P(no healing) = 0.85. | A computed probability of the complementary event. |
| Determine whether the complement follows from given premises. | An Entailment Finding about a proposed conclusion. |
| Return the steps establishing that conclusion. | A derivation that may itself be a computational result. |

The same numeral can be supplied under different specifications. The question is what the capability expressly provides. An implication available to a recipient does not automatically enter the description. When a machine systematically computes a consequence, the consequence is a computational result even if a person anticipated it. Deciding whether to register a distinct capability remains a further question.

## Three distinctions to retain

The scope of the information supplied, the degree to which its meaning is evident, and a particular recipient’s comprehension can vary independently. A compact equation can be highly explicit. A recipient may use another computation, including generative AI, to restate it in explanatory terms. The restatement may make the original accessible without enlarging its specified content.

The earlier wording emphasized a declared interpretation. The revised definition centers the evidence of meaning in the result itself. The specification still matters when determining what was supplied. No obligation to assess clarity or improve comprehension follows for C3Atlas. See D04, D14, QF12 and [V01].
