# C3Atlas: Computational Capability Identification and Labeling — Starting Position

## 1. Foundational distinction

Unlike LOINC, which largely addressed the need to map existing local identifiers to universal identifiers, C3Atlas addresses the need to explicitly identify clinical computational capabilities that have historically lacked standardized, or even local, capability-level identities.

The principal adoption activity for C3Atlas is therefore **identification and labeling**, rather than terminology mapping.

Identification involves recognizing distinct clinical computational capabilities within existing products, systems, services, and knowledge artifacts. Labeling involves associating those capabilities with C3Atlas identifiers.

Consistent with the C3Atlas computational capability identity position, identification requires establishing the essential semantic characteristics of both the computational inputs and the computational results of a capability, independently of the computational method employed.

Identifying the kind of computational result produced is insufficient on its own to establish capability identity. Distinct capabilities may produce the same or closely related kinds of computational results from meaningfully different kinds of input information.

Established biomedical terminology identifiers and semantic relationships can assist in characterizing computational inputs and results and identifying corresponding C3Atlas capabilities.

## 2. Locations of labeling

C3Atlas labeling need not entail modifications to executable software. Identifiers can be incorporated into:

- Product Profiles and product documentation.
- Computable knowledge artifact metadata.
- Software and service descriptions.
- API specifications.
- Computational activity records.
- Computational result metadata.

Initially, labeling through externally maintained metadata and Product Profiles may offer the least burdensome means of adoption.

**Identification and labeling of clinical computational capabilities should not require disclosure of proprietary computational methods. A product may be associated with a C3Atlas capability identifier by establishing that it supports the informational transformation specified by that identifier.**

This distinction makes computational capability transparency compatible with the protection of proprietary algorithms, executable source code, model parameters, and other intellectual property associated with computational methods and implementations.

C3Atlas labeling identifies what kinds of information a product can computationally produce from specified kinds of input information. It does not require disclosure of how the product transforms those inputs into results.

## 3. The incentive problem

C3Atlas should not presume that technology vendors will voluntarily undertake systematic identification and labeling of their clinical computational capabilities.

The costs of labeling may fall principally upon vendors, while many of its benefits accrue to purchasers, practitioners, researchers, and patients. Greater computational capability transparency may also expose product limitations that vendors have little incentive to disclose.

Consequently, terminology development must be accompanied by the cultivation of demand for standardized computational capability disclosure.

## 4. Cultivating demand through technology procurement

**A principal early adoption strategy for C3Atlas should be cultivating demand among prospective purchasers of healthcare technology for C3Atlas-coded descriptions of clinical computational capabilities.**

Particular attention should be given to Request for Information (RFI) and Request for Proposal (RFP) activities.

C3Atlas should actively engage healthcare organizations, healthcare technology procurement professionals, consultants, purchasing collaboratives, and other parties responsible for specifying and evaluating technology requirements.

The objective is to encourage prospective purchasers to incorporate requests such as the following into their RFI and RFP processes:

> Provide a machine-readable inventory of the clinical computational capabilities supported by your product, using C3Atlas identifiers wherever available. Distinguish capabilities supported natively from those requiring additional modules, configurations, services, or external computational resources.

As such requests become more widespread and recurrent, vendors may acquire an economic incentive to develop and maintain reusable C3Atlas Product Profiles rather than repeatedly prepare customized descriptions of their computational capabilities for individual prospective purchasers.

This could establish a recurring cost-reduction incentive for C3Atlas adoption analogous to, although substantively different from, the economic impetus that historically drove LOINC adoption.

Cultivating this demand should be an active undertaking of C3Atlas, not an anticipated consequence of terminology publication alone.

## 5. Independent labeling

Identification and labeling should not depend exclusively upon vendor participation.

Researchers, healthcare organizations, computable knowledge publishers, open-source developers, and other independent parties may identify and label documented clinical computational capabilities.

Independently established labeling assertions should distinguish their provenance, evidentiary basis, and vendor-confirmation status.

AI-assisted identification and labeling may help reduce the costs of these activities.

C3Atlas provides authoritative capability identities but does not certify assertions that particular products or implementations realize those capabilities.

## 6. Additional adoption mechanisms

Government policy, health IT certification, accreditation, professional standards, and emerging requirements for agentic interoperability may provide additional incentives for standardized capability labeling.

These opportunities warrant investigation. However, early C3Atlas adoption efforts should not depend upon obtaining government mandates or regulatory requirements.

Cultivating purchaser demand provides a potentially actionable starting strategy within existing healthcare technology procurement processes.

## 7. Starting strategy

Initial efforts should prioritize:

1. Developing practical guidance for identifying and labeling existing clinical computational capabilities.
2. Demonstrating C3Atlas labeling through representative products, services, and computable knowledge artifacts.
3. Developing reusable RFI and RFP language requesting C3Atlas-coded capability inventories.
4. Engaging prospective healthcare technology purchasers and procurement professionals.
5. Demonstrating the value of standardized Product Profiles in product evaluation and comparison.
6. Investigating the costs and benefits of labeling for purchasers and vendors.

The effectiveness of procurement-driven adoption should be investigated empirically.

## 8. Foundational position

C3Atlas must pursue both the development of a universal reference terminology and the cultivation of demand for its use in identifying clinical computational capabilities.

The existence of standardized identifiers does not, by itself, create sufficient incentives for their widespread adoption.

**C3Atlas should cultivate demand for standardized computational capability disclosure, beginning with those who purchase healthcare technology and have the authority to request such disclosure.**