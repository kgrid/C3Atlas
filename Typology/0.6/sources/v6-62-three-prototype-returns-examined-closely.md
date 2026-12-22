# 62 · Three prototype returns examined closely

The current prototype descriptions are drafts [X04]. Inspection of their referenced artifacts adds evidence. It does not establish behavior of a deployed endpoint or current clinical applicability.

## C3-10004-0 · Screening from a supplied risk

The lung cancer artifact accepts a six-year risk. Its published source favors considering screening above 1.35 on its percentage convention and discourages screening otherwise [X05]. Equality enters the latter branch even though its rationale describes a lower value. Preserve that discrepancy. The screening recommendation remains first-order. Producing the risk itself is a separate accomplishment.

## C3-10008-1 · An attributed recommendation

The abacavir artifact returns a risk implication, CPIC recommendation content and a strength classification [X06]. The source distinguishes carrier and noncarrier results using HLA-B diplotype information. The carrier branch discourages use and the other refers to standard dosing guidance. Both carry a strong classification. Strength characterizes the recommendation. It establishes no obligation or prohibition by itself.

## C3-10016-4 · What inclusion means

| Python branch [X07] | Inclusion | Accompanying meaning |
| --- | --- | --- |
| B | True | Favor screening |
| C | True | Selective offering |
| D | True | Discourage routine screening |
| I | True | Insufficient evidence |
| No match | False | No matched statement |

The service schema illustrates a numeric flag. The Python function takes age, gender and never-smoking status and returns richer information. Family history occurs in guidance without a dedicated input. Inclusion identifies a match in the examined function. Inferring eligibility or endorsement from it would misstate the result. Keep the operational contract unresolved.
