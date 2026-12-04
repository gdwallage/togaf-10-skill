# Authoring playbook: the 21 deliverables (how to write each one)

Contents: 1 Method for any deliverable · 2 Order of authoring · 3 Entries 1–21 · 4 Quality checks that apply to all

Sources: contents and purpose from C220 Part 4 §4.2; phase steps from C220 Part 1; techniques from C220 Part 2; guides where marked. "Author" and "Approver" are **my suggestions** unless C220 says so (see roles-and-raci.md). Templates: assets/templates/ (see manifest.md). Read the template before writing.

## 1 Method for any deliverable
1. Confirm phase, purpose and audience; check the Tailored Framework says this deliverable is in scope (C220 Part 4 §4.2 says not all content is needed, but each element should be considered).
2. Collect inputs from the phase's input list and earlier deliverables; reference rather than copy (C220 Part 4 §4.2).
3. Fill the template section by section; use "not applicable: reason" rather than deleting sections; mark assumptions and open questions.
4. Link to artifacts (catalogs, matrices, diagrams) instead of re-describing them; see authoring-playbook-artifacts.md.
5. Run the quality checks in §4 and the deliverable's own checks.
6. Route for review and approval; record decisions in the Governance Repository (C220 Part 4 §7.5.2).

## 2 Order of authoring (typical, not mandatory)
Preliminary: Organizational Model, Tailored Framework, Principles, Business Principles/Goals/Drivers, Repository, Request for Architecture Work → Phase A: Statement of Architecture Work, Architecture Vision, Capability Assessment, Communications Plan → B–D: Architecture Definition Document, Architecture Requirements Specification, ABBs → E–F: Architecture Roadmap, Implementation and Migration Plan, Implementation Governance Model → G: Architecture Contract, SBBs, Compliance Assessments → H and Requirements Management: Change Requests, Requirements Impact Assessments.

## 3 Entries
**1 Architecture Building Blocks** (phases B, C, D, F, H; template architecture-building-blocks.md). Author: domain/segment architect. Inputs: requirements, principles, repository reference models. Steps: identify what must be reusable; define boundary and function; list interfaces and attributes (security, manageability); map to business entities and policies; record dependencies (C220 Part 4 §5.2.3). Checks: specified as capability, not product; interfaces published; relationships to SBBs traceable.

**2 Architecture Contract** (phase G). Author: solution architect with legal/PMO; signed by developer and sponsor (C220 Part 5 §5). Steps: choose form (design/development vs business users); state scope, principles and requirements, conformance, process and roles, measures, phased deliverables and time windows. Checks: measures verifiable; dispensation route stated; signatories have authority.

**3 Architecture Definition Document** (A–F). Author: enterprise/domain architects. Inputs: Vision, principles, Repository, requirements. Steps: record scope and goals; reuse principles; baseline then target (or the reverse, per C220 Part 3 §2.4) per domain; describe building blocks and views; do gap analysis; add rationale, impact and Transition Architectures. Checks: all in-scope domains covered; views map to stakeholder concerns; mapped to the Repository; consistent depth.

**4 Architecture Principles** (Prelim, A–D; Board approves per C220 Part 2 §2.4). Steps: gather business principles and drivers; draft statement, rationale, implications; test quality (understandable, robust, complete, consistent, stable) (C220 Part 2 §2.4.1); avoid technology names and vague words (C220 Part 2 §2.3); agree with stakeholders. Checks: each principle traces to a driver; implications state effect on business and IT.

**5 Architecture Repository** (Prelim onward). Author: EA lead/repository owner. Steps: define the eight components; metamodel; tooling; access and publishing; Standards Library statuses; governance repository contents (C220 Part 4 §7). Checks: findable, versioned, governed; retention for audit.

**6 Architecture Requirements Specification** (B–F, Req Mgmt). Steps: collect gap results and requirements per domain; state measurable success measures; add interoperability, ITSM requirements, constraints and assumptions (C220 Part 4 §4.2.6). Checks: each requirement testable; traceable to stakeholder and to the ADD.

**7 Architecture Roadmap** (B–F). Author: enterprise architect with planners. Steps: gather candidate components from B–D; consolidate gaps and dependencies; define work packages and Transition Architectures; add value per stage; produce the Implementation Factor catalog (C220 Part 1 §9.3). Checks: value and risk per package; dependencies validated; level of detail matches the ADD.

**8 Architecture Vision** (A, E). Steps: capture problem and stakeholders; state objective; draw value chain and solution concept views; map requirements; link to draft ADD (C220 Part 4 §4.2.8). Optional: business scenario (G176), business model (G18A), capability and value stream views (G211, G178). Checks: one-page stakeholders can sign; not a scope contract.

**9 Business Principles, Goals, and Drivers** (Prelim, A, B). Steps: reference existing strategy and plans; extract drivers, goals, objectives; reconcile conflicts. Checks: sources cited; measurable objectives.

**10 Capability Assessment** (A, E). Steps: assess business capability baseline vs target; assess IT capability; assess architecture maturity (G203 for model choice); rate transformation readiness (C220 Part 2 §7; G212 for digital). Checks: ratings have evidence; gaps become actions in the plan.

**11 Change Request** (F, G, H). Author: whoever finds the issue; Board decides. Steps: describe change and rationale; assess impact; list phases to revisit; recommend. Checks: linked requirement; decision recorded.

**12 Communications Plan** (A). Steps: group stakeholders by communication need (use organization map, G206); define messages tied to the Vision; choose mechanisms; set timetable and success measures. Checks: each stakeholder group has an owner and cadence.

**13 Compliance Assessment** (G). Author: review coordinator with lead architect. Steps: tailor checklists; interview; analyse; report outcome (C220 Part 5 §6.4.3). Checks: evidence per checklist item; outcome and actions.

**14 Implementation and Migration Plan** (E, F). Steps: formulate strategy; allocate work packages to projects and portfolios; set milestones and WBS; estimate resources; prioritise by value and risk (C220 Part 1 §10.3). Checks: Transition Architectures act as milestones; plan aligns to portfolio management.

**15 Implementation Governance Model** (F). Steps: define processes, organisation, roles, checkpoints and success/failure criteria for governing transition delivery. Checks: aligns with Board and PMO; checkpoints before costly rework.

**16 Organizational Model for EA** (Prelim). Steps: scope impacted organisations; assess maturity and gaps; define roles and responsibilities; constraints; budget; governance and support strategy. Use G184 §5.3 and G249 roles. Checks: sponsor named; roles match decision rights (chief-architect-governance.md §2).

**17 Request for Architecture Work** (Prelim, F, H). Author: sponsor with architect. Steps: sponsors, mission, goals, strategy references, time limits, constraints, current state summary, developing organisation. Checks: triggers a Phase A cycle; no scope creep before Statement of Architecture Work.

**18 Requirements Impact Assessment** (Req Mgmt). Steps: describe change; priority; phases to revisit and lead phase; cost, time and metrics; recommendation (C220 Part 1 §13.3). Checks: decision implement/defer recorded.

**19 Solution Building Blocks** (G). Author: solution architect. Steps: select product/vendor-aware solutions realising each ABB; define interfaces implemented, dependencies, performance, constraints (C220 Part 4 §5.2.4). Checks: each ABB maps to at least one SBB or a reason.

**20 Statement of Architecture Work** (A; updated B–H). Author: enterprise architect; sponsor approves. Steps: title; request and background; description and scope; Vision overview; change-of-scope procedure; roles, responsibilities, deliverables; acceptance criteria; plan and schedule; approvals (C220 Part 4 §4.2.20). For project planning detail use G188 §3.2. Checks: acceptance criteria measurable; exclusions stated.

**21 Tailored Architecture Framework** (Prelim, A). Steps: tailor to enterprise (frameworks, terminology, styles, tools), then to the project (deliverables and artifacts). Use G186 for purpose-based tailoring, G248 for building-block selection. Checks: every omission justified.

## 4 Quality checks that apply to all
Traceable to a stakeholder concern, principle or requirement · consistent terminology (Building Block vs Artifact, Vision vs Statement) · assumptions and open questions listed · versioned, reviewed and approved (C220 Part 1 §1.2.2) · stored in the Repository · no verbatim copying of source text.
