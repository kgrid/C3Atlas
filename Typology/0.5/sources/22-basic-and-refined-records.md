# XXII · Basic and Refined records

## Implementing restraint

R4 and R11 define typological classification as optional, repeated intelligible text with cardinality 0..* and JSON-LD set semantics. An author or curator can revise it after inclusion. No new required element, sequence convention or technical schema is needed for the current investigation.

### Worked authoring example

Consider a hypothetical report of estimated change in a concentration six months after a specified regimen begins. A plausible capability name mentions the clinical target and horizon. The CIS identifies baseline information, regimen and other information actually required. The CRS states the target quantity, baseline reference, sign convention, time and exposure assumption. The evidence field must point to a real demonstration before inclusion.

If a curator cannot decide between forecast and change, retain the CRS and record the classification issue in research notes. If treatment comparison is absent, avoid calling the result a causal effect. If a separately documented category is returned, examine its threshold and independent meaning. This example is intentionally incomplete as an inclusion record.

### Refinement opportunities

A proposed interpretation element could state what follows from the result, what remains unestablished, intended comparator, uncertainty semantics, reference population and circumstances under which a direct interpretation changes. It should avoid general quality judgments. High-use identifier assignment, uncertainty, model construction and recurrent selection capabilities offer promising test cases.

The vocabulary could eventually use identifiers for qualified concepts, versioned definitions, broader relations and scope notes. A machine-readable scheme must be tested for independent utilization, compatibility with JSON-LD and preservation of relations. No commitment to a particular ontology language follows from this report. The Basic authoring process can continue in parallel.

## When information about a capability is missing

Separate missing patient inputs from missing documentation about a capability. In the latter case distinguish an unanswered documentation question, an absent category and two defensible categories. If identity remains clear, allow provisional typing or abstention. If the essential input or output meaning cannot be established, revisit inclusion [R3].

Possible future curation history includes whether sources were sought, which were checked, requests and dates, partial answers, refusal, access restrictions, conflicts and reasons for closure. A request without response does not establish intentional obstruction. Preserve the project lead’s concern about deliberate interference with discovery as a deferred governance question. Attribute evidence and separate observations from motive.

Possible assignment states such as unassigned, provisional, assigned and under review would apply to individual assignments. Keep them separate from Current or Archived and Basic or Refined. No change to the template is implied.
