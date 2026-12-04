# Chief Architect: governing the architecture (C220 Part 5, G249, G184, G188, G203, G152)

Contents: 1 Role and mandate · 2 Decision rights (who decides what) · 3 The approval test for an architecture (nine questions) · 4 Governance machinery: Board, contracts, compliance, dispensations, standards · 5 Governing across the lifecycle (phase hooks) · 6 Governing the capability: measures, maturity, readiness · 7 Governing architecture projects · 8 Risk and security oversight · 9 Operating rhythm (my suggestion) · 10 Pitfalls · 11 Where to go next

Voices: "TOGAF says" = C220; "G### suggests" = guidance; "My suggestion" = synthesis, not from a source.

## 1 Role and mandate
- G249 describes the Chief Architect as a special case of Enterprise Architect: senior, political, collaborative and strategic; creates executive and board consensus on the need for an effective Architecture Landscape; holds ultimate accountability for the landscape, its effect on business service delivery, and its governance (G249 §4.1).
- Prime responsibility (G249 §4.1): create the conditions for effective response to strategic change, leading Enterprise, Segment and Solution Architects and specialists.
- Typical activities (G249 §4.1): contribute to strategy; translate strategy into operating-model change; assess capabilities and needed changes; keep leaders current on the Architecture Roadmap; give the landscape its shape and ensure models carry principles; own the largest and riskiest landscape changes; communicate major constraints, principles and policies; mentor the architecture team; oversee governance of the changing landscape.
- Stakeholders (G249 §4.1): executives and board, senior business leaders, segment leaders, product owners, change/programme/portfolio managers, Segment and Solution Architects, specialists.
- KPI ideas (G249 §4.1): stakeholder satisfaction (3 of 5 or better), services delivered at planned service levels, external benchmarking quartiles for technology use, solutions delivered and signed off inside agreed time, resource and cost boundaries. Use as examples to tailor, not requirements.

## 2 Decision rights: who decides what
- G184 suggests a common failure is a governance board that believes it owns decision rights over the target architecture, change, relief and enforcement; those rights belong to the architecture's stakeholders even at the lowest (technology) tier. The EA governance board owns the process and a recommendation about completeness and confidence in the work behind the target architecture (G184 §6.2).
- There is no role for the board to debate or approve the content of the target architecture and its constraints; it approves the architecture for publication in the repository once stakeholders have approved the views (G184 §6.2).
- The related "death trap": confusing *supporting* a decision with *making* it, especially in IT-centric practices (G184 §5.4).
- TOGAF says: the Architecture Board is a cross-organisation body representing key stakeholders, responsible for decisions on governance strategy, compliance, dispensations, contracts and formal acceptance of architecture (C220 Part 5 §4.1–4.2). Read both together: the board runs a clear process and judges readiness; stakeholders own the choices. Say which model you apply and why.
- Decision-support vs governance needs differ by stakeholder (strategy, portfolio, project, solution): G184 Tables 5-1 and 5-2 rate relevance for CEO, Heads of Change, Operational Executives, CIO, project governance, programme management, finance, SMEs, Chief Risk and Chief Compliance Officers (G184 §5.3). Use them diagnostically to check the practice engages the right decision-makers.

## 3 The approval test for an architecture (G184 §6.2, nine questions)
Ask in order; a "no" may send you back up the tree.
1. Were the correct stakeholders identified? If not, direct engagement.
2. Did the architect respect constraints and guidance inherited from the architecture above this one? If not: change the higher architecture, grant relief, or enforce it.
3. Do subject-matter experts agree with the facts and their interpretation? If not, engage them or tell stakeholders to limit their confidence.
4. Do constraints and guidance reflect the views and underpinning models and analysis?
5. Do the views reflect stakeholder concerns and underpinning models?
6. Do stakeholders understand the value and the uncertainty in achieving it?
7. Do they understand the work needed and its uncertainty?
8. Do they understand limits on confidence in the target?
9. Have stakeholders approved the views? If yes, the board approves publication as the approved target architecture; if no, direct rework (often by adopting stakeholder preferences) or cancel the initiative.
Use this as the standard Board review script (Workflow J). It operationalises, but is not a substitute for, C220 Part 5 §6 compliance review.

## 4 Governance machinery (C220 Part 5 unless noted)
- **Framework**: governance spans policy management, compliance, dispensation, monitoring and reporting, business control and environment management (§3.2.1.2). Structure typically spans a global board, local boards, design authorities and working parties across develop, implement, deploy (§3.2.2).
- **Board set-up**: executive sponsor; four or five permanent members, no more than ten; rotation and staggered terms; mirror the organisation's structure (§4.3). Agenda items: minutes, requests for change, dispensations, compliance assessments, dispute resolution, strategy and direction, actions, contract management (§4.4).
- **Contracts**: Statement of Architecture Work (architects and sponsor), contracts with developers, and contracts with business users (§5.1–5.2). The Chief Architect ensures a signed Architecture Contract exists before Phase G delivery starts and tracks status (C220 Part 1 §11.3.3).
- **Compliance**: two processes, project architectures and a formal review; reviews at initiation, initial design, major design changes and ad hoc; tailor checklists; roles include Board, project leader, review coordinator and lead architect (§6.1–6.5).
- **Dispensations**: time-bound waivers granted for specific criteria; expiry re-triggers the compliance process (§3.2.1.2, §4.4.3.3).
- **Standards lifecycle**: Standards Library statuses proposed, provisional, standard, phasing out, retired; reassess landscape impact when a status changes (C220 Part 4 §7.4.3). *My suggestion*: use "provisional" with pilot conditions as the middle path between refusal and open-ended dispensation.
- **Principles**: written by architects with stakeholders and approved by the Architecture Board (C220 Part 2 §2.4).

## 5 Governing across the lifecycle (phase hooks)
| Phase | Governance decision | Evidence to ask for |
|---|---|---|
| Preliminary | Approve Organizational Model, Tailored Framework, principles, governance framework | Capability and maturity assessment, sponsor, tool strategy (C220 Part 1 §2.3–2.4) |
| A | Approve Statement of Architecture Work; accept scope and risks | Stakeholder map, Capability Assessment, readiness rating, business case (§3.3–3.4) |
| B–D | Check completeness against principles and requirements; resolve alternatives | Gap analysis, alternatives and trade-offs, stakeholder review results (§4.3–8.3) |
| E–F | Approve roadmap and Implementation and Migration Plan; accept transition architectures | Consolidated gaps and dependencies, value and risk matrix, prioritisation (§9.3–10.3) |
| G | Sign contracts; run compliance reviews; decide dispensations | Compliance Assessments, Change Requests (§11.3) |
| H | Decide update vs new cycle; accept or refuse change | Value realisation, monitoring, Change Requests (§12.3) |
| Requirements Mgmt | Accept impact assessments; decide implement/defer | Requirements Impact Assessment (§13.3) |
Detailed per-phase gate checklists: governance-gates-and-checklists.md.

## 6 Governing the capability itself
- **Is the practice fit for its purpose?** G184 §5.3–5.4: test whether it delivers recommendations before decisions are taken, supports governing follow-on work, and covers the decisions the enterprise needs. Define success measures from the enterprise's objectives; not every objective is measurable, so validate and classify objectives before converting them to measures; do not add unvalidated team ideas to the objective list.
- **Value focus**: G184 suggests teams that deliver key transformations succeed more often than teams focused on standards, reference architectures and governance structures; publish point-of-view documents when no direct engagement exists; franchise repeatable work such as impact-assessment questions (G184 §12.3).
- **Maturity**: use an assessment model to set and track the target. G203 explains maturity models and illustrates the US DoC model: six levels (None, Initial, Under development, Defined, Managed, Measured) across nine elements (process, development, business linkage, senior management involvement, operating-unit participation, communication, IT security, governance, IT investment and acquisition strategy), scored by a weighted mean and by percentage at each level (G203 §2). Also summarises CMMI views and the SCAMPI appraisal method (G203 §3). Choose your own model; G203 does not mandate one.
- **Readiness for change** (digital): G212 groups 15 factors as foundational (vision, sponsorship and direction, IT capability, culture, scope and scale, business rationale, implementation approach), impact (business model adaptability, skills and competence, technology maturity, ecosystem, governance and compliance) and sustaining (value realisation, policy and regulations, funding and resources); four steps: select adoption approach, assess readiness, identify factors needing attention, address shortcomings (G212 §4–5). Start the assessment at Phase A (G212 §6).
- **Skills and roles**: G249 role and skill model for staffing the practice (see building-blocks-and-roles.md).
- **Style of practice**: function-, strategy- or IT-centric; each needs different balance of people types (G184 §12.5).

## 7 Governing architecture projects (G188)
- An architecture project covers Phases A–F and Requirements Management; it excludes the Preliminary Phase, Phase G and Phase H (G188 §2.1).
- Architecture projects face two kinds of oversight: architecture governance (Board) and project governance (sponsor or steering committee); decide whether one body can perform both (G188 §3.1.6).
- At each stage boundary, expect a report on performance against time, cost, quality, scope, risk and benefit, project plan impact and the next-stage plan; the oversight body decides to continue, change or terminate (G188 §3.5.2).
- G188 maps the ADM to PRINCE2 and PMBOK so a PMO can govern in familiar terms (G188 §4–5). See project-and-maturity-guides.md.

## 8 Risk and security oversight
- Accept or reject residual risk at the board; the architect identifies and mitigates (C220 Part 2 §8.1). Initial vs residual risk, effect by frequency (C220 Part 2 §8).
- Security as a cross-cutting concern with audit in Phase G and ERM plus governance in Phase H (G152 §4, §5.8–5.9).
- Business-transformation readiness risks go in the Capability Assessment (C220 Part 1 §3.3.5).

## 9 Operating rhythm (my suggestion)
Monthly: Board with compliance assessments, dispensations, change requests, actions. Quarterly: roadmap review against portfolio, KPI and maturity update, principles review, standards-status review. Per cycle: stage-boundary and phase-gate reviews. Annually: capability re-assessment against target maturity, skills matrix, charter check with sponsor.

## 10 Pitfalls
Board debating content (G184 §6.2); governance without a sponsor (C220 Part 5 §4.3); dispensations with no expiry (C220 Part 5 §3.2.1.2); compliance reviews too late to fix errors (C220 Part 5 §6.3.2); standards and governance structures with no transformation to show (G184 §12.3); measuring what is easy, not what the sponsor values (G184 §5.4).

## 11 Where to go next
Gate checklists: governance-gates-and-checklists.md. Board pack and dispensation templates: workflow J in SKILL.md. Authoring any product: authoring-playbook-deliverables.md, authoring-playbook-artifacts.md. Source detail for Part 5: capability-and-governance.md.
