# Checking the C3Atlas Typology Against Key Computer Science Resources

## 1. Purpose

The development of the C3Atlas computational capability typology should be informed by established bodies of work in computer science, mathematics, information science, and computational science that account for the nature, variety, and scope of computation.

Although no single comprehensive resource has yet been identified that classifies computations according to the informational meaning of their results, numerous resources collectively provide extensive coverage of computational problems, operations, methods, primitives, mathematical functions, and implemented computational functionality.

These resources provide opportunities to systematically check the emerging C3Atlas typology for coverage, coherence, appropriate abstraction, redundancy, and terminological clarity.

The purpose of this work is not to derive the C3Atlas typology directly from existing computer science classifications. Rather, it is to use these classifications and compendia as independent sources of evidence against which the C3Atlas typology can be developed, challenged, and evaluated.

## 2. Fundamental Orientation

C3Atlas adheres to its established identity principle:

> C3Atlas identifies what can be computed from what, independently of how.

Consequently, C3Atlas must distinguish among several levels at which computation can be characterized.

| Level | Illustrative Examples |
|---|---|
| Primitive computational moves | Read, write, compare, branch |
| Composable computational operations | Filter, sort, map, reduce |
| Computational methods | Regression, dynamic programming, Bayesian inference |
| Computational problems | Find, count, enumerate, optimize |
| General computational results | Estimate, classification, recommendation, member enumeration |
| Domain-specific computational capabilities | Estimation of a patient's five-year cardiovascular mortality risk |

C3Atlas is principally concerned with the informational meaning of computational results and with identifying domain-specific computational capabilities based on their inputs and results.

The other levels nevertheless provide important perspectives from which to examine the scope and organization of the C3Atlas typology.

A foundational distinction for this work is that **computational universality does not imply semantic comprehensiveness**. A relatively small collection of computational primitives can suffice to express an enormous variety of computations without providing an adequate vocabulary for characterizing what their results mean.

## 3. Perspectives on the Scope of Computation

At least six complementary perspectives warrant systematic investigation.

| Perspective | Principal Subject | Anticipated Relevance to C3Atlas |
|---|---|---|
| Computability theory | What can be computed in principle | Foundational |
| Computational problem taxonomies | Kinds of problems computation solves | Very high |
| Computational operation taxonomies | Kinds of operations performed | Very high |
| Mathematical computation taxonomies | Kinds of mathematical problems and functions | High |
| Computational primitives and algebras | Elementary and composable computational moves | High |
| General-purpose computational function libraries | Computational functionality that has actually been implemented | Very high |

These perspectives provide complementary rather than interchangeable accounts of computation. Examining all of them should help identify omissions and conceptual difficulties that might not become apparent through the examination of clinical computational capabilities alone.

## 4. Key Resources

### 4.1. Computability Theory and Computational Problem Classifications

**Priority: Foundational and very high**

Theoretical computer science provides formal accounts of computation through such frameworks as Turing machines, lambda calculus, and recursive function theory.

It also distinguishes several general kinds of computational problems.

| Computational Problem Type | Characteristic Result | Illustrative Clinical Application |
|---|---|---|
| Decision problem | Whether a specified condition holds | Whether a patient meets diagnostic criteria |
| Search problem | A qualifying solution | Identification of a compatible organ donor |
| Counting problem | Number of qualifying solutions | Number of patients eligible for a clinical trial |
| Enumeration problem | A collection of qualifying solutions | Identification of all patients eligible for a clinical trial |
| Optimization problem | A solution satisfying an optimality criterion | An optimal radiation treatment plan |
| Function problem | A computed value or object | Estimated creatinine clearance |
| Sampling problem | A sample satisfying specified requirements | A randomly sampled patient cohort |

These distinctions are particularly pertinent to C3Atlas investigations concerning qualification, membership, member enumeration, cardinality, selection, and optimization.

Terminological differences also warrant examination. For example, a decision problem in theoretical computer science ordinarily concerns whether a proposition holds, rather than necessarily involving a decision about what action to take in clinical practice.

**Starting resource:**

- [National University of Singapore — Introduction to Algorithms](https://nus-cs1010-2526-s2.github.io/website/notes/02-algo.html)

This investigation should extend beyond introductory resources to established theoretical computer science literature.

### 4.2. NIST Dictionary of Algorithms and Data Structures (DADS)

**Priority: Very high**

**Resources:**

- [NIST Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/)
- [DADS Alphabetical Index](https://xlinux.nist.gov/dads/terms.html)
- [NIST Publication Describing DADS](https://www.nist.gov/publications/dads-line-dictionary-algorithms-and-data-structures)

The National Institute of Standards and Technology Dictionary of Algorithms and Data Structures provides a curated, relatively domain-independent collection of computational terminology.

Its coverage includes searching, sorting, matching, partitioning, graph computation, traversal, optimization, pattern recognition, and numerous other computational activities.

DADS contains terminology pertaining to several distinct subjects:

- Computational methods and algorithms.
- Computational problems.
- Computational operations.
- Computational input and result structures.
- Mathematical and computational properties.
- Computational results.

This mixture makes DADS particularly useful for testing the distinctions that C3Atlas seeks to maintain among General Computational Result Types (GCRTs), structural result types, input-result relationships, and computational methods.

A systematic review should identify DADS entries that illuminate the informational meaning of computational results, regardless of whether the entries themselves are organized around result meaning.

### 4.3. Skiena's Catalog of Algorithmic Problems

**Priority: Very high**

**Resources:**

- [The Stony Brook Algorithm Repository](https://algorist.com/algorist.html)
- [The Algorithm Design Manual, Third Edition](https://researchconnect.stonybrook.edu/en/publications/the-algorithm-design-manual-third-edition/)

Steven Skiena's *The Algorithm Design Manual* includes a catalog of 75 important algorithmic problems encountered in practice.

Its problem-oriented organization makes it especially valuable for C3Atlas.

Examples include finding nearest neighbors, finding shortest paths, partitioning sets, matching entities, scheduling activities, finding patterns, constructing networks, satisfying constraints, and identifying optimal arrangements.

Many of these problems have direct or potential applications in clinical practice, clinical research, and healthcare delivery.

A systematic examination of the entire catalog is recommended. For each problem, the investigation should characterize the informational meaning of the result independently of the algorithm used to produce it.

The catalog provides a relatively well-bounded opportunity to establish and test a general methodology for external typology checking before undertaking larger investigations.

### 4.4. NIST Guide to Available Mathematical Software (GAMS)

**Priority: Very high**

**Resource:**

- [NIST Guide to Available Mathematical Software](https://gams.nist.gov/)

GAMS provides an explicit problem taxonomy for mathematical computation.

Its organization concerns the kinds of mathematical problems for which computational software is available. Relevant areas include equation solving, numerical integration, differentiation, interpolation, approximation, optimization, statistical analysis, and mathematical transformation.

| Mathematical Computational Activity | Potential Informational Meaning of Result |
|---|---|
| Interpolation | An unknown value within a represented domain |
| Extrapolation | An unknown value beyond a represented domain |
| Numerical integration | An accumulated quantity |
| Differentiation | A rate of change |
| Equation solving | A value or collection of values satisfying specified conditions |
| Function fitting | A mathematical representation of a relationship |
| Optimization | A preferred or optimal solution under specified criteria |

These examples illustrate the importance of distinguishing a mathematical operation from the meaning of its result.

The investigation should examine whether existing or proposed C3Atlas GCRTs adequately characterize the results of the mathematical computations cataloged in GAMS and whether additional typological facets are required.

### 4.5. Wolfram Language Computational Function Catalog

**Priority: Exceptionally high**

**Resources:**

- [Wolfram Language Documentation Center](https://reference.wolfram.com/language/)
- [Wolfram Language Overview](https://reference.wolfram.com/language/guide/LanguageOverview)
- [Wolfram Language Knowledgebase](https://www.wolfram.com/language/core-areas/knowledgebase/)

The Wolfram Language provides an extensive inventory of implemented computational functionality spanning numerous disciplines and application areas.

Its importance for C3Atlas derives particularly from its empirical breadth. Rather than providing only a theoretical account of what is computable, it documents a large variety of things that people have found worthwhile to make computable.

| Computational Area | Potential Relevance to C3Atlas |
|---|---|
| Entity computation | Identity, membership, qualification |
| Data manipulation | Extraction, aggregation, transformation |
| Probability and statistics | Distributions, estimation, uncertainty |
| Machine learning | Classification, prediction, generation |
| Graphs and networks | Connectivity, proximity, relationships |
| Temporal computation | Duration, recurrence, temporal relationships |
| Geometry and spatial computation | Shape, distance, spatial relationships |
| Knowledge representation | Assertions, entailment, semantic relationships |
| Optimization | Selection, ranking, allocation |
| Signal and image processing | Detection, recognition, characterization |
| Simulation | Possible states, trajectories, scenarios |
| Natural language computation | Interpretation, synthesis, translation |

The Wolfram Language documentation should serve as a broad computational coverage challenge for C3Atlas.

Given the size of the resource, the investigation may need to proceed through successive computational areas rather than through a single comprehensive review.

The objective is not to adopt the Wolfram classification or to create a GCRT corresponding to every Wolfram function. It is to examine the variety of informationally meaningful computational results represented by these functions and assess whether the C3Atlas typology adequately accounts for them.

### 4.6. EDAM Ontology

**Priority: Very high**

**Resources:**

- [EDAM Ontology](https://edamontology.org/page_1.2.html)
- [EDAM Technical Documentation](https://github.com/edamontology/edamontologyDocs/blob/main/technical_details.rst)
- [EDAM Ontology GitHub Repository](https://github.com/edamontology/edamontology)

EDAM is among the closest existing precedents for aspects of the C3Atlas initiative.

It provides structured terminology concerning bioinformatics operations, data, identifiers, formats, and topics.

EDAM has already been considered during C3Atlas typology development, particularly in Investigation Part 11G. A more systematic examination of its Operation hierarchy is warranted.

EDAM is substantially oriented toward describing and discovering bioinformatics tools and resources. C3Atlas, in contrast, identifies computational capabilities independently of their implementations.

This distinction should guide the investigation. EDAM operations may illuminate GCRTs, input-result relationships, structural result types, or other typological facets without necessarily corresponding directly to any single C3Atlas facet.

### 4.7. Relational Algebra and Other Computational Algebras

**Priority: High**

**Starting resource:**

- [Operations in the Relational Data Model](https://asc.harvard.edu/mta_days/mta_db/pgsql/doc/html/relmodel-oper.html)

Relational algebra provides a formal collection of composable computational operations. It is particularly relevant to investigating elementary and reusable computational moves.

Other related bodies of work include:

- Set algebra.
- Boolean algebra.
- Linear algebra.
- Relational calculus.
- Temporal logic.
- Functional programming and its compositional operations.

Examples of clinically relevant results arising from such computational moves include:

| Computational Move | Illustrative Clinical Computational Result |
|---|---|
| Set intersection | Patients belonging to two specified cohorts |
| Set difference | Eligible patients not receiving treatment |
| Set union | Combined membership of several cohorts |
| Projection | Specified attributes of qualifying patients |
| Filtering | Members satisfying specified conditions |
| Grouping | Partitioned patient populations |
| Joining | Correspondences between records |
| Aggregation | Summary characteristics of a population |

These resources should be particularly useful for examining qualification, membership, enumeration, selection, transformation, combination, and aggregation.

The objective is not to establish a GCRT for every computational move. Instead, the investigation should determine whether computational moves can produce clinically meaningful results that are not adequately accounted for by the emerging typology.

### 4.8. Compendia of Computational Optimization Problems

**Priority: High for a focused investigation**

**Resource:**

- [A Compendium of NP Optimization Problems](https://www.csc.kth.se/tcs/compendium/)

This compendium collects formally characterized optimization problems and information about their computational approximability.

It provides opportunities to examine computational results involving:

- Optimal assignments.
- Optimal allocations.
- Optimal configurations.
- Optimal paths.
- Optimal schedules.
- Optimal partitions.
- Optimal selections.
- Solutions satisfying specified objectives and constraints.

An important typological issue is whether optimality is itself a general computational result type, a characteristic or qualification of another result type, an input-result relationship, or something that can serve different roles in different computational capabilities.

The investigation should also consider the informational distinctions among optimal solutions, feasible solutions, recommended solutions, ranked alternatives, and other results associated with optimization.

### 4.9. ACM Computing Classification System

**Priority: Moderate**

**Resources:**

- [ACM Computing Classification System](https://www.acm.org/publications/class-2012)
- [ACM Computing Classification System — Hierarchical Listing](https://cran.r-project.org/web/classifications/ACM-2012.html)

The ACM Computing Classification System provides broad coverage of computer science as a discipline.

Its principal organizing concern is computational subject matter rather than the informational meaning of computational results. Consequently, it is less directly applicable to C3Atlas than several of the other identified resources.

Nevertheless, it provides a useful high-level disciplinary coverage check. Its examination may identify areas of computer science with clinically relevant computational capabilities that have received insufficient attention during typology development.

## 5. Types of Typology Checking

The external investigations should support at least five distinct kinds of checking.

| Type of Check | Purpose |
|---|---|
| **Coverage checking** | Identify kinds of clinically relevant computational results that are not adequately accommodated by the typology. |
| **Discrimination checking** | Determine whether informationally different computational results are being conflated. |
| **Redundancy checking** | Determine whether different typological categories characterize essentially the same kind of computational result. |
| **Abstraction checking** | Determine whether proposed typological categories inadvertently characterize methods, operations, structural forms, or subject matter rather than their intended subjects. |
| **Terminology checking** | Identify established terminology, competing meanings, ambiguities, and potentially misleading expressions. |

These checks should apply to the emerging C3Atlas typology as a whole, not exclusively to its General Computational Result Type facet.

For example, a resource may reveal that a computational distinction is important but is better represented as an input-result relationship, a structural result characteristic, or another typological facet than as a GCRT.

## 6. Proposed Investigation Method

Each external resource should be examined systematically, with findings documented in a consistent manner.

A preliminary information model for recording findings is proposed below.

| Field | Purpose |
|---|---|
| Source | Identification of the external resource |
| Source term | Established terminology used by the resource |
| Source definition | Definition or characterization provided by the resource, when available |
| Computational problem or operation | What the computation accomplishes |
| Example computational result | An illustrative result of the computation |
| Informational meaning | What the result purports to characterize |
| Clinical applicability | Actual or plausible application to clinical practice or clinically oriented research |
| Candidate GCRT | Existing or proposed General Computational Result Type |
| Other typological facets | Other applicable C3Atlas typological characteristics |
| Coverage assessment | Whether the typology adequately accommodates the example |
| Implications | Potential revisions, distinctions, or questions requiring further investigation |

Preliminary coverage assessment categories might include:

- **Adequate:** The existing typology accommodates the computational result satisfactorily.
- **Inadequate:** The existing typology lacks a necessary distinction or category.
- **Ambiguous:** More than one interpretation or classification is plausible, or the applicable typological distinction remains unclear.
- **Out of scope:** The example does not pertain to a computational capability within the established scope of C3Atlas.

These assessment categories concern the adequacy of the typology, not the quality, usefulness, validity, or clinical value of the computational capability being examined.

The investigation methodology should be refined through its initial applications.

## 7. Proposed Sequence of External Investigations

The following sequence is proposed for incorporation into the C3Atlas typology development roadmap.

| Investigation | Subject | Principal Objective |
|---|---|---|
| CS.1 | Computability theory and computational problem classifications | Establish foundational distinctions and examine general computational problem types. |
| CS.2 | Skiena's catalog of 75 algorithmic problems | Conduct a bounded, systematic examination of computational problem results and test the investigation methodology. |
| CS.3 | NIST Dictionary of Algorithms and Data Structures | Examine established computational terminology and identify coverage and abstraction issues. |
| CS.4 | NIST GAMS mathematical problem taxonomy | Check coverage of mathematical and numerical computational results. |
| CS.5 | Relational algebra and other computational algebras | Investigate elementary and composable computational moves and their informationally meaningful results. |
| CS.6 | EDAM Operation hierarchy | Systematically examine a major domain-oriented computational operation ontology. |
| CS.7 | Wolfram Language computational function catalog | Conduct an extensive empirical computational coverage investigation. |
| CS.8 | Specialized computational compendia, including optimization problems | Investigate particular computational areas requiring greater depth. |
| CS.9 | ACM Computing Classification System | Conduct a broad disciplinary coverage check. |
| CS.10 | Consolidation of findings | Synthesize findings and identify implications for the C3Atlas typology. |

Investigations CS.1 and CS.2 should precede the substantially larger investigations. They provide opportunities to establish consistent investigative practices, documentation conventions, and assessment criteria.

The sequence is provisional. Additional resources and investigations may be identified as the work progresses.

## 8. Relationship to the Overall Typology Development Process

The external investigations should complement, rather than replace, the conceptual and empirical work already undertaken in C3Atlas typology development.

Five complementary directions of investigation are envisioned.

| Direction | Basis |
|---|---|
| Bottom-up investigation | Examination of actual clinical computational capabilities |
| Top-down investigation | General theoretical accounts of computation and information |
| External comparative investigation | Established computational problem and operation taxonomies |
| Empirical computational investigation | Extensive inventories of implemented computational functionality |
| Iterative validation | Application of the emerging typology to independent examples |

Together, these approaches should provide a stronger intellectual and empirical foundation than any single approach could provide independently.

The external investigations should be incorporated into the typology development roadmap without necessarily interrupting investigations already underway. They should be undertaken sufficiently early to inform the stabilization of the first operational C3Atlas typology.

## 9. Guiding Principles for the Investigations

### 9.1. Independence from Computational Methods

The investigations must preserve the distinction between what a computational capability computes and how it computes it.

Different computational methods may produce informationally equivalent results. Conversely, the same general computational method may be employed to produce informationally different results.

Neither correspondence should automatically determine C3Atlas typological classification.

### 9.2. Independence from External Classifications

An external classification should not be adopted merely because it is established, widely used, comprehensive, or formally rigorous.

Its purpose, organizing principles, scope, and level of abstraction must be considered in relation to those of C3Atlas.

### 9.3. Respect for Established Terminology

Where established computer science terminology is appropriate for C3Atlas, its use should be seriously considered.

Where established terminology has multiple meanings, or where its customary meaning differs from the intended meaning in C3Atlas, these differences should be documented and addressed explicitly.

### 9.4. Descriptive Rather Than Prescriptive Orientation

C3Atlas seeks to reflect what gets computed for clinical practice and clinically oriented research.

It is not the role of C3Atlas to prescribe what can or cannot constitute a computational result, or to restrict clinically meaningful results to those accommodated by a pre-existing typology.

Evidence of an inadequately accommodated result should prompt examination of the typology rather than presumptive rejection of the result.

### 9.5. Evaluative Neutrality

Checking the typology must not become an exercise in judging the clinical value, scientific validity, methodological quality, or practical desirability of individual computational capabilities.

The principal question is whether the typology adequately characterizes the computational results and other relevant aspects of computational capabilities within the scope of C3Atlas.

### 9.6. Distinction Between Coverage and Completeness

Successful examination of the identified resources would provide evidence of broad typological coverage.

It would not establish that the typology is exhaustive or that every possible clinically relevant computational result has been anticipated.

New computational capabilities, new informational purposes, and new distinctions may emerge as computation in healthcare continues to evolve.

The typology should remain amenable to extension and refinement.

## 10. Documentation and Preservation of Findings

The findings of the external investigations should be retained as source materials supporting C3Atlas typology development.

Documentation should preserve:

- The resources examined, including versions or access dates where appropriate.
- The portions of each resource examined.
- The investigative methods employed.
- Computational examples and their proposed interpretations.
- Identified gaps, ambiguities, redundancies, and abstraction problems.
- Proposed typological changes and their rationales.
- Unresolved questions.
- Decisions made in response to the findings.

Preserving these materials will support reproducibility, transparency, continuity across successive typology releases, and independent evaluation of the typology development process.

The findings should be incorporated into subsequent cumulative typology reports and associated source materials.

## 11. A Potential Broader Research Opportunity

Computer science has devoted substantial attention to classifying computational problems, methods, operations, complexity, and representations.

A preliminary observation arising from C3Atlas typology development is that comparatively less attention may have been devoted to developing a comprehensive, domain-independent typology organized explicitly around the informational meaning of computational results.

This observation is a research hypothesis, not an established finding.

The external investigations described here provide an opportunity to examine that hypothesis systematically. They may reveal existing bodies of work addressing this subject, identify limitations in existing approaches, or establish a clearer understanding of the distinctive contribution of the C3Atlas typology.

Although C3Atlas is oriented toward computation in healthcare, findings arising from this work may have implications for the characterization of computational capabilities more generally.

## 12. Consolidated Resource Inventory

| Resource | Principal Relevance | Priority |
|---|---|---|
| [Computational Problem Classifications — NUS Introductory Resource](https://nus-cs1010-2526-s2.github.io/website/notes/02-algo.html) | Foundational computational problem distinctions | Very high |
| [NIST Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/) | Computational terminology, problems, operations, and methods | Very high |
| [DADS Alphabetical Index](https://xlinux.nist.gov/dads/terms.html) | Systematic examination of computational terminology | Very high |
| [NIST Publication Describing DADS](https://www.nist.gov/publications/dads-line-dictionary-algorithms-and-data-structures) | Background and purpose of DADS | Supporting |
| [Stony Brook Algorithm Repository](https://algorist.com/algorist.html) | Catalog of important algorithmic problems | Very high |
| [The Algorithm Design Manual](https://researchconnect.stonybrook.edu/en/publications/the-algorithm-design-manual-third-edition/) | Context and characterization of algorithmic problems | Very high |
| [NIST Guide to Available Mathematical Software](https://gams.nist.gov/) | Mathematical computational problem taxonomy | Very high |
| [Wolfram Language Documentation Center](https://reference.wolfram.com/language/) | Extensive implemented computational functionality | Exceptionally high |
| [Wolfram Language Overview](https://reference.wolfram.com/language/guide/LanguageOverview) | Organization and scope of computational functionality | Exceptionally high |
| [Wolfram Language Knowledgebase](https://www.wolfram.com/language/core-areas/knowledgebase/) | Knowledge-oriented and domain-related computation | High |
| [EDAM Ontology](https://edamontology.org/page_1.2.html) | Bioinformatics computational operations and related concepts | Very high |
| [EDAM Technical Documentation](https://github.com/edamontology/edamontologyDocs/blob/main/technical_details.rst) | Ontological structure and design | High |
| [EDAM Ontology Repository](https://github.com/edamontology/edamontology) | Ontology source materials | High |
| [Operations in the Relational Data Model](https://asc.harvard.edu/mta_days/mta_db/pgsql/doc/html/relmodel-oper.html) | Elementary and composable computational operations | High |
| [A Compendium of NP Optimization Problems](https://www.csc.kth.se/tcs/compendium/) | Computational optimization problems | High |
| [ACM Computing Classification System](https://www.acm.org/publications/class-2012) | Broad disciplinary coverage | Moderate |
| [ACM Computing Classification System — Hierarchical Listing](https://cran.r-project.org/web/classifications/ACM-2012.html) | Accessible hierarchical disciplinary coverage check | Moderate |

Additional foundational and specialized literature should be identified during the investigations themselves.

## 13. Anticipated Outcomes

The systematic examination of these resources is expected to contribute to:

- Broader coverage of clinically relevant computational results.
- Greater clarity about the organizing principles of the C3Atlas typology.
- Better distinctions among computational results, computational operations, computational methods, and computational problems.
- Improved organization of GCRTs and other typological facets.
- More consistent and defensible terminology.
- Identification of previously unrecognized computational capability types.
- Stronger evidence supporting typological design decisions.
- A documented and reproducible approach to continued typology checking.
- Greater confidence in the applicability of the C3Atlas typology across diverse areas of clinical practice and clinically oriented research.

The external resources identified here should be treated as independent sources of evidence against which the C3Atlas typology is developed and checked, not as classifications from which it is simply derived.

The enduring objective is to develop a coherent, extensible, and sufficiently comprehensive typology that reflects the informational meaning and variety of computational capabilities in healthcare, independently of how those capabilities are implemented.
