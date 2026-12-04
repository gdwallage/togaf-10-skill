# Architecture project management (G188) and maturity models (G203)

Contents: 1 G188 scope and definitions · 2 G188 lifecycle and procedures · 3 G188 mappings to PRINCE2 and PMBOK · 4 Using G188 · 5 G203 purpose and models · 6 Using G203 · 7 Limits

All content is guidance ("G### suggests"). G188 supersedes white paper W16B; G203 still cites the superseded G198 and the TRM (use G249 for skills).

## 1 G188 Architecture Project Management
- Purpose: show how PRINCE2 or PMBOK processes and tools can be applied alongside the ADM to plan, monitor and control architecture projects; it is not a project-management method book and points to those standards for technique detail (G188 §1.1).
- Definition: an Architecture Project covers Phases A to F and Requirements Management; it starts with a Request for Architecture Work and delivers an Architecture Definition, Roadmap and Implementation Plan, ending at hand-over for implementation. It excludes the Preliminary Phase, Phase G and Phase H (G188 §2.1).
- It can cover one or several domains and normally one level (Strategic, Segment or Capability); strategic projects feed segment projects, which feed capability projects (G188 §2.1).
- Stand-alone vs part of a larger effort: stand-alone projects are often strategic or segment level; embedded ones are often capability level and may be a work stream, not a recognised project (G188 §2.1).

## 2 G188 lifecycle and procedures
- A project runs in stages, usually planned in detail just before each starts; iterations can be treated as stages. Stages normally do not equal single ADM phases (G188 §2.2).
- **Start-up** (§3.1): appoint the executive and project manager; capture lessons; prepare the outline business case; select approach (resources, planning approach, method, EA framework); design the project management team (governance, PM support, delivery team); assemble the project brief; define the management approach (risk, quality, stakeholder and communication, controls).
- **Planning** (§3.2): define scope; define the final product and its acceptance; define deliverables; define exclusions, constraints and assumptions; detail scope; create the work breakdown structure; build the plan and schedule (define, sequence, estimate, schedule activities); consolidate the Statement of Architecture Work and secure approval.
- **Planning a stage** (§3.3): decide stage boundaries; plan each stage; adjust the plan.
- **Execute, monitor, control** (§3.4): authorise work packages; review status; review completed work; review stage status; capture issues and risks; report highlights; escalate; take corrective action.
- **End a stage** (§3.5): hand off and approve stage deliverables; manage the stage boundary (report to oversight body; decide continue, change or terminate).
- **Close** (§3.6): hand over products; recommend closure; evaluate and document lessons learned.

## 3 G188 mappings
Chapters 4 and 5 map ADM Phase A and Phases B–F to PRINCE2 and PMBOK processes at high and detailed levels, including where deliverables correspond (G188 §4–5). Use to brief a PMO.

## 4 Using G188
Chief Architect: use the dual-governance advice and stage-boundary report (chief-architect-governance.md §7). Practitioner: use start-up and planning steps when drafting the Statement of Architecture Work (authoring-playbook-deliverables.md entry 20). Phase mapping: A (initiation and planning), B–F (execution and control), F (closing).

## 5 G203 Architecture Maturity Models
- Objective: introduce architecture capability maturity models, techniques to evaluate and quantify an organisation's EA maturity, including a public example framework that organisations can adapt (G203 §1.1).
- Why: capability maturity models describe practices, give a yardstick for periodic measurement, a framework for managing improvement, and levels representing increased control (G203 §1.2).
- Example model (US Department of Commerce ACMM): six levels 0 None, 1 Initial, 2 Under development, 3 Defined, 4 Managed, 5 Measured; nine elements: architecture process, development, business linkage, senior management involvement, operating-unit participation, communication, IT security, governance, IT investment and acquisition strategy; characteristics are given per level per element; ratings via weighted mean and via percentage achieved at each level (G203 §2).
- Other models: CMMI views (development, services, supplier management), People CMM, Data Management Maturity model, and the SCAMPI appraisal method (G203 §3).
- The guide notes future versions may include a model for measuring TOGAF adoption itself (G203 conclusion).

## 6 Using G203
Pick or adapt a model in the Preliminary Phase; record the baseline and target in the Capability Assessment (C220 Part 4 §4.2.10); reassess on a cycle; link improvements to the Organizational Model and governance. Chief Architect KPI use: chief-architect-governance.md §6. *My suggestion*: reuse the ACMM nine elements as a lightweight self-assessment checklist and state clearly that it is an example.

## 7 Limits
Neither guide is normative. G203's model is a US-government example; do not present levels as "TOGAF requires". G188 does not replace PRINCE2 or PMBOK manuals.
