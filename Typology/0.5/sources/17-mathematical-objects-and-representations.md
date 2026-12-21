# XVII · Mathematical objects and representations

## Three questions for every apparent conversion

What does the consumer learn? What mathematical object specifies it? Which values must travel to another system? A binary forecast, a Bernoulli law and a scalar can describe successive levels. A serum concentration and a probability may both travel as decimals. The encoding does not define either.

### Tests before declaring equivalence

Ask whether the referent and substantive claim coincide, whether each expression can be recovered from the other using declared conventions and whether information or assumptions would be added. Then investigate real constituencies and uses. These are tests for adjudication, not a mechanical rule for merging records.

| Pair | What the recipient needs | Open curatorial issue |
| --- | --- | --- |
| 0.203 and 20.3% | Scale convention | Ordinary display equivalence |
| Risk ratio and relative reduction | Reference and orientation | Different established questions despite reversibility |
| Absolute reduction and rounded NNT | Horizon and rounding | Original value cannot always be recovered |
| Group and healing probability | Substantive correspondence table | Meanings can separate under recalibration |
| Joint and marginal distributions | Dependence information | Loss cannot generally be reversed |
| Scalar and probability pair | Exhaustive binary outcome labels | Avoid counting two forecasts |

Distinct communities can supply evidence of independently recognized results. Their existence alone does not justify identifiers for every display. Examine conversion errors, ambiguity and interoperability as well as reuse. The project lead’s infusion-concentration analogy illustrates a safety reason to harmonize choices [T43]. Distinguish cataloging variation, describing equivalences and recommending a restricted set for use. These have different authorities.

## Mathematical foundations retained for the supplement

## Names should carry the necessary distinctions

Prefer expressions naming the information obtained. Permit three or more words when the added words establish the referent, claim or interpretation. The user’s example “entity identity assertion” prevents conflation with the entity and its identifier. Appending assertion to every name would dilute its usefulness.

| Earlier expression | Preferred direction for testing | Why |
|---|---|---|
| Informational accomplishment | Computational result | Consistency with project vocabulary |
| General computational purpose | General Computational Result Type | Separates represented information from its use |
| Prediction | Forecast prediction, where appropriate | Makes the future target explicit |
| Determination | Criterion satisfaction finding or another qualified result | States what was established |
| Detection status | Detection finding | Separates process outcome from completion and fidelity |
| Association | Statistical association | Excludes unrelated uses of association |
| Identification | Entity identity assertion or assigned identifier | Preserves different claims |
| Classification | Category assignment | Names the resulting membership |

### A test of conceptual commitment

For a result named likelihood, ask whether it expresses event probability, relative support under a statistical model, or an ordinal verbal assessment. For a result named risk, ask about endpoint, time horizon, conditioning and scale. For a result named score, ask what the score represents, what values are permissible and whether a category or action is embedded in its definition.

Names are aids to communication. A readable label cannot substitute for a definition where established disciplines disagree. Preserve a qualified scientific meaning alongside familiar search terms. Avoid language that leads an agent to treat an informal expression as a mathematically constrained quantity.

## The logical basis of findings

A phenomenon may admit two mutually exclusive states while a computation can return affirmative, negative or indeterminate findings. An explicit indeterminate finding can be useful evidence that an assessment occurred. It need not imply that the phenomenon occupies a third state.

| Support for P | Support for its negation | Evidence configuration |
|---|---|---|
| Yes | No | Affirmative only |
| No | Yes | Negative only |
| No | No | Neither |
| Yes | Yes | Conflicting |

The table is a test of distinctions only. The four configurations are motivated by Belnap–Dunn work [S25, S53]. A three-valued answer may collapse the last two rows. A clinical record with contradictory allergy assertions and a chart containing no allergy statements illustrate the cost of that collapse.

### Three separations

An enumeration of three answers supplies a value space. A logic must also determine behavior under operations such as conjunction and negation. Clinical Quality Language provides a relevant precedent for three-valued operations [S40]. Its null semantics should not be equated automatically with an explicit indeterminate observation.

A failed computation, unavailable input, inapplicability, absent value and completed indeterminate finding require separate treatment [S41, S44]. A system may successfully compute a report that another process failed.

A procedure may have many states including planned, active, suspended and complete. Membership in any one of them can support a separate yes/no/indeterminate finding. The word status cannot mandate one universal number of values.

### Direction for the supplement

Test predicate satisfaction, set membership, equivalence, order, distance, cardinality, probability, optimization and logical consequence as possible foundations of type definitions. Specify when formal properties actually hold. A similarity score called a distance may violate symmetry or the triangle inequality. An ordered list need not express preference.

## Facet G and programming-language types

Programming-language theory offers elementary values, constructed types and constraints [S29]. Clinical languages supply examples such as quantities, intervals, lists and tuples [S40]. A useful structural vocabulary could allow a small number of constructors to express many combinations.

| Abstract expression | Possible clinical content | What remains unspecified |
|---|---|---|
| Integer | Count or assigned code | Whether arithmetic is meaningful |
| Real in [0, 1] | Probability, fraction or membership grade | Governing semantics |
| Set of identifiers | Selected cohort | Selection condition and authority |
| Sequence of pairs of time and quantity | Trajectory | Observed, reconstructed or forecast |
| Matrix of real values | Pairwise associations | Relation, reference and ordering |
| Record with value and unit | Quantity | Which quantity was measured |
| Alternative of finding or failure | Typed service response | Clinical content of successful branch |

### Three levels

General result semantics answer what the information means. Abstract structure describes the organization of values. An implementation representation such as a floating-point format or JSON string determines how they are encoded. A mathematical real need not be exactly representable as a machine value.

A distribution can be represented by parameters, samples, a density function or a table of probabilities. A vector can be serialized as an array. A scalar can specify a full Bernoulli distribution. These examples challenge the assumption that every structural expression should be a coordinate category.

### Research implication

Try a compositional grammar in a separate exercise. Permit constrained values, optional fields, collections and nested structures. Test preservation of ordering, ties, multiplicity, dependence and missingness. A flag that a count permits a negative value could reveal an error in a description or a mislabeled net change. Such a check concerns descriptive consistency. It cannot establish scientific validity.
