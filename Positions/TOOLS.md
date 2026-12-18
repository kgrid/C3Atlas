# C3Atlas: Software Tools — Starting Position

Position identifier: https://c3atlas.org/position/tools

## 1. Purpose and scope

C3Atlas develops software tools to help people create, curate, examine, and independently utilize C3Atlas information artifacts. These artifacts include the vocabulary, JSON-LD contexts, Capability Record templates, and Capability Records.

The [Independent Utilization position](INDEPENDENT.md) establishes that people and organizations should be able to acquire and use C3Atlas content without continued access to C3Atlas-operated services. This position extends that commitment to the software tools C3Atlas distributes.

Two forms of independence matter. People should be able to use C3Atlas information artifacts with software of their own choosing. They should also be able to obtain and use C3Atlas tools in their own environments.

This position applies to user-facing tools developed by C3Atlas. It places no requirements on independently developed software that uses C3Atlas content.

## 2. Tool development and distribution principles

### 2.1 Browser-based utilization principle

C3Atlas provides custom browser-based tools for people who develop, curate, and utilize its information artifacts.

Users should be able to perform all intended tasks through an ordinary web browser without installing application-specific software, configuring a development environment, compiling code, or issuing commands.

### 2.2 Independent utilization of tools principle

People and organizations should be able to obtain, retain, and use a particular release of a C3Atlas tool independently of the continued operation of the C3Atlas website.

A tool should support local use of the information artifacts it requires. When those artifacts are available locally, the corresponding functions should remain available without a network connection. Tools should identify functions that require access to a remote resource and explain how its unavailability affects use.

For example, a person with a local copy of the Template Viewer and the applicable template, context, and vocabulary should be able to examine the template and export a human-readable representation while offline. Retrieving a newly published template requires access to its publication location.

### 2.3 Standalone application principle

C3Atlas tools are initially developed and distributed as standalone applications. Users should be able to complete each tool’s intended tasks without opening the C3Atlas prototype or another tool.

Common branding, visual conventions, and information artifacts provide consistency across applications. Integration among applications may be introduced in response to demonstrated user needs.

### 2.4 Single-file distribution principle

Wherever practicable, C3Atlas should distribute each browser-based tool as a single, self-contained HTML file that a person can download, retain, and open directly in a browser.

The file should incorporate the application code, software dependencies, styles, and graphical resources required for local operation. Opening the tool should require neither a companion directory nor a local web server.

This principle governs the distributed application. Developers may maintain source code in multiple files and manage common resources centrally. The build process incorporates those resources into each distributable file.

C3Atlas information artifacts remain independently obtainable and separately versioned. If a tool includes a copy of an information artifact, it should identify the copy's source and version and allow users to supply other compatible artifacts.

When single-file distribution is impracticable, the tool specification should explain the constraint and identify the additional resources users need.

### 2.5 Information artifact authority principle

C3Atlas information artifacts and their governing specifications establish the meanings, relationships, and requirements that tools interpret and present.

Tools should distinguish information supplied by an artifact from information derived by the software. They should preserve access to source identifiers and supporting documentation and make missing or uninterpretable information apparent.

For example, the Template Viewer may derive a required or optional designation from a supplied cardinality. It should display the cardinality and identify the designation as derived. If the cardinality is absent or ambiguous, the viewer should leave requiredness undetermined.

### 2.6 Implementation independence principle

C3Atlas tools should use the same published information artifacts and documented conventions available to independent developers. A third party should be able to interpret and use an artifact without examining C3Atlas application code or relying on unpublished knowledge.

Tools should accommodate compatible changes in information content without requiring software modification. For example, a template viewer should discover information elements and their requirements from the supplied template.

Consistent with the [Computational Capability Identity position](IDENTITY.md), tools that describe a capability should preserve the distinction between what can be computed from what and how a particular implementation performs the computation.

### 2.7 Architectural simplicity principle

C3Atlas should choose the simplest architecture that supports faithful interpretation, accessible interaction, and reliable operation. Additional dependencies and infrastructure should address demonstrated needs.

Simplicity includes the effort required to maintain a tool and to use it independently. For example, incorporating a standards-conforming JSON-LD processor into a distributed application can simplify maintenance and improve semantic accuracy while preserving offline use.

### 2.8 Independent software versioning principle

C3Atlas versions each tool independently of the information artifacts it uses and the terminology releases it supports.

Each tool should display its software version and document the information models and representation conventions it supports. When a tool presents a versioned artifact, users should be able to distinguish the artifact's version from the tool's version.

### 2.9 Co-evolution principle

C3Atlas develops its tools and information architecture together. Practical use of a tool can reveal ambiguity, missing information, unnecessary complexity, or undocumented assumptions in an information model.

Developers should document such findings with examples and refer proposed changes to the maintainers of the affected artifacts. Until a change is adopted, tools should disclose consequential uncertainties in interpretation.

## 3. Application to individual tools

Each tool specification should describe the tasks the tool supports, the information artifacts it uses, its distribution format, and any circumstances in which it depends on network access. Its acceptance criteria should make these commitments testable.

For a tool distributed as a single HTML file, verification should include opening the file in an otherwise empty directory with network access disabled, supplying compatible local information artifacts, and completing the intended local tasks. Testing the hosted application alone leaves independent utilization unverified.

The [common user interface and user experience specification](../Tools/UIUX.md) establishes shared interaction and presentation requirements. The [tools directory](../Tools/README.md) documents development and deployment arrangements. The [Namespace position](NAMESPACE.md) distinguishes public application access paths from persistent semantic identifiers.

## 4. Foundational position

C3Atlas should make its information artifacts usable without its tools and its tools usable without continued access to its services.
