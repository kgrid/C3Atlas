# Evidence notes for the next comparison

These notes preserve examples behind the investigations. They distinguish documentation from constructed variations. A product cited for one operation does not necessarily provide every other result considered alongside it. See [sources](sources-0.4.csv) and [the prior source guide](00-11-source-guide.md).

## A.4

The diabetic foot ulcer prototype C3-10020-6 served as a starting point. The separate workshop demonstration examined during the investigation (revision e17ac46, DFU-Prognostic-Indicator-KO/src/prognosis.js) included group and probability, percent, area and duration categories, normalized inputs and comparisons. The prototype description is shorter and the revisions differ. Avoid attributing the entire demonstration to the registered example. The four variations on 0.15 in the report are controlled comparisons. A reader’s ability to derive a consequence bears on logical omniscience, not whether a service returned the consequence.

Use the [OWL reasoner interface](https://owlcs.github.io/owlapi/apidocs_5/org/semanticweb/owlapi/reasoner/OWLReasoner.html) to compare isEntailed, isSatisfiable and isConsistent. Preserve the distinction between a conclusion, proof, minimal grounds and an explanation organized for a recipient. Consider inferred terminology hierarchies alongside reasoning about an individual.

## A.5

ValueSet expansion, cohort generation and eligibility assessments differ in what is enumerated. In an event-based cohort ask whether repeated entry is allowed before interpreting a count as people. A paginated retrieval result may be a partial enumeration. Prediction sets can supply several labels or no label. A claim about coverage across repeated cases requires its own scope. It differs from the fraction of a particular cohort returned.

- [OHDSI CohortGenerator](https://ohdsi.github.io/CohortGenerator/)
- [Conformal prediction in digital pathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC9755280/)

## A.6

Compare the construction of study groups in MatchIt with the discovery of candidate correspondences in record linkage. A mapping may have direction and conditions of applicability. A similar phenotype is not an assertion of patient identity. The three scores and point sets in section 17 are constructed, independent of any software defaults.

- [FHIR R4 ConceptMap](https://hl7.org/fhir/R4/conceptmap.html)
- [Phenomizer and semantic similarity](https://pmc.ncbi.nlm.nih.gov/articles/PMC2756558/)

## A.7

For the prostate example, the service illustrates a sequence. The program exposes named quantities noRisk, lowRisk and highRisk under a common normalization. The revision, example inputs and two sets of percentages appear in section 19 and V10–V11. A different implementation could provide the same specified mathematical object. The abstract possibility of a distribution requires clinical meanings for the outcomes. Naming fields or serializing them cannot establish those meanings by itself.

A graph can be represented by a matrix. A distribution can be represented using a mass function. A generated model can be the subject of a later evaluation. Ask which facts a consumer needs to identify the product, apart from how to execute a computation.

- [MRtrix3 connectivity matrix](https://userdocs.mrtrix.org/en/latest/reference/commands/tck2connectome.html)

## A.8

Preserve the evidence that related effect measures can be supplied separately. In applying the example, fix outcome, comparator, time horizon and risk direction. Conversion from an odds ratio to a risk ratio generally requires a reference risk. Distinguish a change in scale from a change of quantity, including mass concentration versus substance concentration. LOINC 1751-7 and 54347-0 are useful albumin examples for follow-up. No code assignment follows.

- [Centre for Evidence-Based Medicine tools for prospective studies](https://ebm-tools.knowledgetranslation.net/calculator/prospective/)

## A.9

In radiation treatment planning a region described as impossible can be conditional on a model and its target-coverage requirement. Check scope before translating the label to an unconditional modal claim. A conflict set identifying infeasible constraints, a proposal to relax constraints and the minimum additional resource each answer different questions. An irreducible conflict need not be the smallest conflict. Keep a solver’s inability to complete a search distinct from its report of infeasibility.

- [Plan evaluation and dose-volume constraints](https://pmc.ncbi.nlm.nih.gov/articles/PMC8035557/)
- [Related PlanIQ investigation](https://pmc.ncbi.nlm.nih.gov/articles/PMC5874967/)
- [Gurobi infeasibility analysis](https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html)

Study identification bounds separately from uncertainty in their estimated endpoints. In a tool whose specification assigns a meaning to a null result, the declared meaning governs. A generic missing value cannot be assigned that same interpretation. For a selective classifier, record precisely which of the withheld label, decision, reason or referral is returned.

The above links are reading aids from the investigations. Their presence makes no claim of comprehensive review or continuing availability.
