# Governance gates, checklists and packs (for the Chief Architect and Board)

Contents: 1 How to use · 2 Phase gate checklists · 3 Compliance review checklist · 4 Dispensation request · 5 Board pack structure · 6 Architecture Contract checks · 7 Stage-boundary report (projects)

Status: gate questions are **my suggestion**, built from the outputs and steps in C220 Part 1, the deliverable contents in C220 Part 4 §4.2, and governance material in C220 Part 5 and G184. Cited items are from those sources. Tailor gates to scope; not every cycle needs every gate (C220 Part 1 §1.3).

## 1 How to use
For each gate: Decision (what the Board or sponsor is deciding), Evidence (what must be in front of them), Test questions, Red flags. Pair every gate with the nine-question approval test in chief-architect-governance.md §3 when the decision is to approve an architecture.

## 2 Phase gate checklists
**Preliminary gate: "Are we set up to do this?"**
- Decision: approve Organizational Model for EA, Tailored Framework, Architecture Principles, governance framework (C220 Part 1 §2.4).
- Evidence: capability and maturity assessment, sponsor and budget, tool strategy, repository structure.
- Test: Is scope of impacted organisations explicit (core, soft, extended)? Are principles traced to business principles? Are touch-points to portfolio, project, operations, change and procurement defined (C220 Part 1 §2.3.5)?
- Red flags: no sponsor; principles with no rationale or implications; tooling mandated before maturity justifies it.

**Phase A gate: "Do we agree what we are doing and why?"**
- Decision: approve the Statement of Architecture Work (C220 Part 1 §3.4).
- Evidence: Architecture Vision, stakeholder map, Capability Assessment with readiness ratings, business case and KPIs, risk list with initial and residual levels, Communications Plan.
- Test: Are scope dimensions explicit (breadth, depth, time, domains)? Do value propositions have measures? Is readiness rated and are mitigations planned (C220 Part 2 §7)? Is the Vision distinct from the Statement?
- Red flags: scope without exclusions; value stated as "faster", no measure; unresolved capability gaps that should loop back to the Preliminary Phase (C220 Part 1 §3.3.4).

**Phases B, C, D gate: "Is each domain architecture complete and defensible?"**
- Decision: accept baseline, target and gap analysis per domain; resolve alternatives (C220 Part 1 §4.3–8.3).
- Evidence: models and views for chosen viewpoints, gap analysis matrix, alternatives and trade-offs analysis, stakeholder review results, requirements traceability, draft ADD and ARS.
- Test: Are accidental omissions resolved (C220 Part 2 §5.2)? Were alternatives compared against stated criteria (C220 Part 2 §9)? Do constraints from B and C flow into D? Are building blocks documented and mapped to the repository (C220 Part 1 §4.3.8)?
- Red flags: only target, no baseline when baseline is disputed; one option presented; domains inconsistent in depth.

**Phases E and F gate: "Is the plan fundable and sequenced?"**
- Decision: approve the Architecture Roadmap and Implementation and Migration Plan; accept Transition Architectures (C220 Part 1 §9.4, §10.4).
- Evidence: Consolidated Gaps, Solutions, and Dependencies matrix, Implementation Factor catalog, Business Value and Risk matrix, work-package prioritisation, resource and cost estimates, interactions with portfolio management.
- Test: Does each work package have value and cost? Are dependencies validated? Is each Transition Architecture deliverable and valuable by itself (C220 Part 1 §9.3.10)? Is the plan aligned to the enterprise change portfolio (C220 Part 1 §10.1)?
- Red flags: big-bang with no transition states; value not assigned; plan owned by architects only.

**Phase G gate: "Is delivery conforming?"**
- Decision: sign Architecture Contracts; accept Compliance Assessments; grant or refuse dispensations (C220 Part 1 §11.4).
- Evidence: project impact analysis, signed contracts, compliance checklists, change requests.
- Test: Were reviews held when errors could still be fixed (C220 Part 5 §6.3.2)? Are non-compliances either corrected or covered by time-bound dispensations?
- Red flags: reviews only at go-live; dispensations with no end date.

**Phase H gate: "Update, new cycle, or leave alone?"**
- Decision: classify change and accept or reject Change Requests (C220 Part 1 §12.4, §12.5).
- Evidence: value-realisation data, monitoring results, impact assessment, requested change.
- Test: Does the change affect the EA or only be handled by normal change management (G248 §5)? Is it justified by business value (guard against "creeping elegance", C220 Part 1 §12.5)?

**Requirements gate: "Which requirements change, and what do we revisit?"**
- Decision: implement or defer new or changed requirements (C220 Part 1 §13.3).
- Evidence: Requirements Impact Assessment with phases to revisit, costs, timescales.

## 3 Compliance review checklist
- Review purposes and timing: C220 Part 5 §6.3. Roles: C220 Part 5 §6.4.
- Checklist categories in the Compliance Assessment deliverable: hardware and operating system, software services and middleware, applications, information management, security, system management, system engineering, methods and tools (C220 Part 4 §4.2.13). Tailor questions per category to your standards and principles (C220 Part 5 §6.5.1).
- Record: progress and status, project architecture overview, completed checklists, outcome (compliant, compliant with conditions, dispensation requested, rejected), actions with owners and dates (my suggestion for outcome states).

## 4 Dispensation request (fields; my suggestion built on C220 Part 5 §3.2.1.2)
Requester and sponsor · standard or principle affected · reason (business rationale) · alternatives considered · risk (initial and residual) · scope and criteria · end date and exit plan · owner · compliance impact on the Standards Library status · decision, conditions and review date. Expiry re-triggers the compliance process.

## 5 Board pack structure (my suggestion; agenda elements from C220 Part 5 §4.4)
1 Decisions needed (up front, one line each) · 2 Minutes and actions from last meeting · 3 Requests for change · 4 Dispensations · 5 Compliance assessments · 6 Architectures for approval (with the nine-question result) · 7 Dispute resolution/escalations · 8 Roadmap and KPI/maturity snapshot · 9 Risks accepted or proposed for acceptance · 10 Contracts status · 11 AOB and schedule.

## 6 Architecture Contract checks
Scope, deliverables and measures are explicit; conformance requirements and dispensation route are stated; roles, process and time windows agreed; sponsor and developer both sign (C220 Part 4 §4.2.2; C220 Part 5 §5). Business-user variant adds service architecture and SLA.

## 7 Stage-boundary report (architecture projects; G188 §3.5.2)
Summary of the stage vs time, cost, quality, scope, risk, benefit; impact on the project plan; plan for the next stage; decision requested (continue, change, terminate).
