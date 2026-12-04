# Deliverables catalog (distilled from C220 Part 4 §4; cite as C220 Part 4 §4.2.n)

Contents: 1 How to use this catalog · 2 Summary table (phase, template) · 3 Deliverable entries 4.2.1–4.2.21 · 4 Template quirks to know · 5 Extra file

## 1 How to use
- Deliverables are the contractual/formal work products; the standard's list is a typical baseline to tailor, not a set to follow to the letter, and it recommends referencing external documents rather than copying them in (e.g. cite strategic plan titles in a Request for Architecture Work) (C220 Part 4 §4.1, §4.2).
- "Not all content need be present, but each element should be considered; ignoring an input or output item may cause problems downstream" (paraphrase of C220 Part 4 §4.2).
- Template files live in assets/templates/ (see manifest.md there): .md text, source/ content JSON and branded Word files in docx/. Read the template before generating anything.

## 2 Summary table (Output from / Input to per C220 Part 4 Table 4-1)
| # | Deliverable | Produced in | Consumed in | Template file |
|---|---|---|---|---|
| 4.2.1 | Architecture Building Blocks | B, C, D, F, H | A–H | architecture-building-blocks.md |
| 4.2.2 | Architecture Contract | G | G, H | architecture-contract.md |
| 4.2.3 | Architecture Definition Document | A–F | B–H | architecture-definition.md |
| 4.2.4 | Architecture Principles | Prelim, A–D | Prelim, A–H | architecture-principles.md |
| 4.2.5 | Architecture Repository | Prelim, A–D, Req Mgmt | Prelim, A–H | architecture-repository.md |
| 4.2.6 | Architecture Requirements Specification | B–F, Req Mgmt | C, D, Req Mgmt | architecture-requirements-specification.md |
| 4.2.7 | Architecture Roadmap | B–F | B–F | architecture-roadmap.md |
| 4.2.8 | Architecture Vision | A, E | B–H, Req Mgmt | architecture-vision.md |
| 4.2.9 | Business Principles, Goals, and Drivers | Prelim, A, B | A, B | business-principles-goals-and-drivers.md |
| 4.2.10 | Capability Assessment | A, E | B–F | capability-assessment.md |
| 4.2.11 | Change Request | F, G, H | H | change-request.md |
| 4.2.12 | Communications Plan | A | B–F | communications-plan.md |
| 4.2.13 | Compliance Assessment | G | H | compliance-assessment.md |
| 4.2.14 | Implementation and Migration Plan | E, F | F | implementation-and-migration-plan.md |
| 4.2.15 | Implementation Governance Model | F | G, H | implementation-governance-model.md |
| 4.2.16 | Organizational Model for Enterprise Architecture | Prelim | Prelim, A–H, Req Mgmt | organizational-model-for-enterprise-architecture.md |
| 4.2.17 | Request for Architecture Work | Prelim, F, H | A, G | request-for-architecture-work.md |
| 4.2.18 | Requirements Impact Assessment | Req Mgmt | Req Mgmt | requirements-impact-assessment.md |
| 4.2.19 | Solution Building Blocks | G | A–G | solution-building-blocks.md |
| 4.2.20 | Statement of Architecture Work | A–H | B–H, Req Mgmt | statement-of-architecture-work.md |
| 4.2.21 | Tailored Architecture Framework | Prelim, A | Prelim, A–H, Req Mgmt | tailored-architecture-framework.md |

## 3 Entries (purpose and typical contents, own words)
**4.2.1 Architecture Building Blocks / 4.2.19 Solution Building Blocks.** Architecture and implementation-specific building-block documentation held in the Repository; specification content is in C220 Part 4 §5 (see content-framework.md). ABBs describe required capability; SBBs describe implementation choices realising ABBs. Template: separate files for each.

**4.2.2 Architecture Contract.** Joint agreement between development partners and sponsors on deliverables, quality and fitness for purpose, delivered through governance. Two typical forms: Architecture Design and Development Contract (background, nature of agreement, scope, principles/requirements, conformance, process and roles, target measures, phased deliverables, joint workplan, time windows, metrics) and Business Users' Architecture Contract (background, agreement, scope, strategic requirements, conformance, adopters, time window, business metrics, service architecture incl. SLA). Governance detail: capability-and-governance.md.

**4.2.3 Architecture Definition Document (ADD).** Container for the core artifacts, spanning all four domains and all states (Baseline, Transition, Target). Qualitative companion to the quantitative ARS: it communicates architect intent. Typical contents: scope; goals, objectives, constraints; Architecture Principles; Baseline Architecture; models per state and domain; rationale; mapping to the Repository (landscape, reference models, standards, reuse); gap analysis; impact assessment; Transition Architectures per domain. Linked artifacts: the catalogs, matrices and diagrams of Phases B–D (C220 Part 4 §3.6.4–3.6.7).

**4.2.4 Architecture Principles.** Enduring rules for the organisation's architecture work; contents are the business, data, application and technology principle sets defined with the technique in C220 Part 2 §2.

**4.2.5 Architecture Repository.** Holding area for all architecture work: manage deliverables, find reusable assets, publish. Contents per C220 Part 4 §7 (landscape, reference library, standards library, governance repository, requirements repository).

**4.2.6 Architecture Requirements Specification (ARS).** Quantitative statements of what implementation must do to comply; typically a major component of an implementation contract. Contents: success measures; requirements; business and application service contracts; implementation guidelines, specifications, standards; interoperability requirements; IT service management requirements; constraints; assumptions.

**4.2.7 Architecture Roadmap.** Work packages on a timeline from Baseline to Target with business value per stage and Transition Architectures as intermediate steps; built across Phases E and F from roadmap components of B–D. Contents: work package portfolio; Implementation Factor catalog (risks, issues, assumptions, dependencies, actions, inputs); Consolidated Gaps, Solutions, and Dependencies matrix; Transition Architectures; implementation recommendations (effectiveness measures, risks, SBBs).

**4.2.8 Architecture Vision.** Early summary of enterprise change from deploying the Target Architecture; gives stakeholders a formally agreed outcome and a summary of the full ADD. Contents: problem description (stakeholders and concerns, business scenarios, issues); objective of the Statement of Architecture Work; summary views (typically Value Chain and Solution Concept diagrams); mapped requirements; reference to the draft ADD.

**4.2.9 Business Principles, Goals, and Drivers.** Business context for architecture work; structure varies by organisation. Reference existing documents.

**4.2.10 Capability Assessment.** Baseline and target capability at several levels before detailed definition. Contents: Business Capability Assessment (capabilities, baseline/future performance, how each is realised, business impacts); IT Capability Assessment (change and operational process maturity, capacity, IT impacts); architecture maturity assessment (governance, skills, repository breadth/depth/quality, reuse potential); Business Transformation Readiness Assessment (factors, vision, current/target ratings, risks). Produced in A and E.

**4.2.11 Change Request.** Raised when implementation reveals the definition or requirements are insufficient, or when external factors open opportunities; can start a further architecture cycle. Contents: change description, rationale, impact assessment (specific requirements, stakeholder priority, phases to revisit, lead phase, revised priorities, recommendations), repository reference number.

**4.2.12 Communications Plan.** Plans targeted communication to the right stakeholders at the right time (a critical success factor). Contents: stakeholders grouped by communication need; needs, key messages in relation to the Vision, risks, CSFs; mechanisms; timetable.

**4.2.13 Compliance Assessment.** Periodic review of implementation projects against the architecture. Contents: progress and status, project architecture/design overview, completed checklists (hardware/OS, software services and middleware, applications, information management, security, system management, system engineering, methods and tools).

**4.2.14 Implementation and Migration Plan.** Schedule of projects realising the Target, grouped into portfolios and programmes; the Implementation and Migration Strategy is key. Contents: strategy (direction, sequencing); project and portfolio breakdown (work-package allocation, capabilities delivered, milestones, WBS, impact on existing portfolio); optional project charters.

**4.2.15 Implementation Governance Model.** Plans how the Transition Architecture is governed through implementation. Contents: processes, organisation structure, roles, checkpoints and success/failure criteria.

**4.2.16 Organizational Model for Enterprise Architecture.** Organisation, roles and responsibilities that let the framework work, especially boundaries between practitioners. Contents: scope of organisations impacted; maturity assessment, gaps, resolution; roles and responsibilities; constraints; budget; governance and support strategy.

**4.2.17 Request for Architecture Work.** High-level request from sponsor to architecture organisation that triggers a cycle; can come from the Preliminary Phase, approved Change Requests, or migration planning terms of reference. Contents: sponsors, mission, goals, strategic plans (by reference), time limits, environment changes, constraints (organisational, budget, external), current business and IT descriptions, developing organisation and its resources.

**4.2.18 Requirements Impact Assessment.** Assesses how new information invalidates or changes existing requirements. Contents: specific requirements, stakeholder priority, phases to revisit, lead phase, results and revised priorities, recommendations, repository reference.

**4.2.20 Statement of Architecture Work.** Defines scope and approach for a cycle; the yardstick for project success and possibly the basis of a contract. Contents: title; request and background; description and scope; overview of the Vision; change-of-scope procedures; roles, responsibilities, deliverables; acceptance criteria and procedures; plan and schedule; approvals.

**4.2.21 Tailored Architecture Framework.** Two-level tailoring: first to the enterprise (management frameworks, terminology, presentation styles, tools; formality fits culture and capability), then to the specific project (select deliverables and artifacts). Contents: tailored method; content; configured tools; interfaces to governance models and frameworks (business planning, EA, portfolio/programme/project management, systems development, operations).

## 4 Template quirks (observed in the Project's template files, not statements of the standard)
- Architecture Vision template: section 3 is titled "Statement of Architecture", which is the vision's architecture statement, not the Statement of Architecture Work deliverable. Do not conflate.
- Architecture Roadmap template: its candidate-component section pairs "Information Systems (Data and Application)" with a separate "Application" entry, a likely slip; keep Data and Application distinct in output.
- Numbering slips in the Architecture Building Blocks and Roadmap sources are gone from the Word files (headings are numbered automatically).
- Typos corrected in the sources: "Governance Organize Structure" is now "Governance Organisation Structure"; prose is UK English; official deliverable titles and headings are unchanged.
- Every template has a document-control front matter (version history, tracking, distribution list) and an "Output and Input" subsection; fill them.

## 5 Extra file
architecture-deliverables-phases-c-and-d.md is not a Part 4 deliverable. It summarises recommended artifacts per phase; the copy slip in its source tracking block is not carried into the Word file. Use only as an artifacts-by-phase aid and prefer C220 Part 4 §3.6.
