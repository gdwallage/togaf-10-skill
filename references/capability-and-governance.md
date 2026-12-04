# Architecture Capability and governance (distilled; C220 Part 5 plus G184, guidance only where marked)

Contents: 1 Establishing the capability · 2 Governance framework · 3 Architecture Board · 4 Architecture Contracts · 5 Compliance reviews · 6 Maturity · 7 G184 Leader's guide (guide suggests) · 8 Gaps

## 1 Establishing an Architecture Capability (C220 Part 5 §2)
- Treat setting up the architecture practice as a capability to be architected with the ADM, with its own vision, principles, and four-domain architectures; it is an ongoing discipline, not a one-off project, and project change requests can trigger further cycles (§2.1).
- Phase focus: A defines the practice vision, stakeholders, principles and scope (§2.2); B defines the architecture ontology, process, viewpoints and views, framework, accountability matrix, performance metrics and governance framework (§2.3); C-Data is the practice's metamodel/repository structure (§2.4); C-Application is the modelling and publishing tooling (§2.5); D is its infrastructure (§2.6); E and F stress organisational change (§2.7–2.8); G focuses on adoption of disciplined practice (§2.9); H manages changes such as a new deliverable (§2.10).

## 2 Architecture Governance framework (C220 Part 5 §3)
- Meaning: the enterprise-wide discipline of directing and controlling architectures, made up of controls over creating and monitoring architecture, compliance with internal and external obligations, supporting processes, and accountability to identified stakeholders (§3.1.5.1). Phase G implementation governance is only one aspect (§3.1.5.3).
- Conceptual structure splits process, content and context, so new legal or standards content can enter without redesigning processes (§3.2.1.1).
- Key processes: policy management and take-on; compliance; dispensation (waiver), granted for a time and specific criteria, not indefinitely; monitoring and reporting; business control; environment management (§3.2.1.2).
- Organisational structure typically spans global governance board, local governance board, design authorities and working parties, covering Develop, Implement, Deploy (§3.2.2).
- Benefits: links IT to strategy, aligns with frameworks such as COBIT, protects assets, supports auditability, makes risk visible (§3.2.2.3).

## 3 Architecture Board (C220 Part 5 §4)
- Role: cross-organisation body representing key stakeholders, overseeing the governance strategy; typically at least local and global levels with defined responsibilities and authority limits (§4.1).
- Responsibilities include decision basis, consistency across sub-architectures, reuse targets, flexibility, compliance enforcement, maturity improvement, escalation, monitoring the Architecture Contract, dispensations, and the formal acceptance and publication of architecture (§4.2).
- Set-up: needs a top-level executive sponsor; four or five permanent members, no more than ten, with rotation and staggered terms for continuity; structure should mirror the organisation (§4.3).
- Operation: agenda with minutes, requests for change, dispensations, compliance assessments, dispute resolution, strategy and direction documentation, action tracker, contract documentation management, AOB, schedule (§4.4).
- Principles are approved by the Board (C220 Part 2 §2.4); in Phase H the Board decides handling of changes and dispensations (C220 Part 1 §12.3.6).

## 4 Architecture Contracts (C220 Part 5 §5)
- Joint agreements on deliverables, quality and fitness for purpose, delivered through governance (§5.1).
- Contracts can arise: the Statement of Architecture Work in Phase A acts as a contract between architects and sponsor; between architecture function and contracted developers; at the start of Phase G between architecture function and implementers (possibly one per implementation team); and after Phase F between the architecting function and business users who will build in the architected environment (§5.1).
- Contract kinds: Statement of Architecture Work; contract between design/development partners; contract between architecting function and business stakeholders (§5.2). Deliverable contents: deliverables-catalog.md §4.2.2 and §4.2.20.
- Make the Phase G contract effective with simple processes, people-centred authority, communication, escalation, supporting structures and status tracking (§5.3).

## 5 Architecture compliance (C220 Part 5 §6)
- Two complementary processes: project architectures (project-specific views of the EA, Phases A–F) and a formal compliance review process (§6.1).
- Levels of conformance and the phrase "in accordance with" (supports strategy, adheres to standards, provides the functionality, adheres to principles) (§6.2).
- Review purposes: catch errors early, apply best practice, show standards compliance, find standards needing change, find services to move to infrastructure, communicate readiness, shape procurement criteria (§6.3.1).
- Timing: at checkpoints for both ADM compliance (development of the architecture) and architecture compliance (implementation): initiation, initial design, major design changes, ad hoc; hold the review when requirements and EA are reasonably firm but there is time to fix errors (§6.3.2).
- Roles: Architecture Board, project leader, review coordinator, lead enterprise architect, architect, customer, business domain expert, project principals (§6.4.2). Steps run from request through scoping, tailoring checklists, interviews, analysis and report (§6.4.3). Drill-down diagrams and tool scripts can partly automate conformance checks (§6.4.1 note). Checklists should be tailored (§6.5.1).
- A rejected assessment leads to realignment or a time-bound dispensation (§3.2.1.2).

## 6 Maturity (what the sources say)
- Plan an EA/business-change maturity evaluation in the Preliminary Phase (C220 Part 1 §2.5.7) and set a capability maturity target (C220 Part 1 §2.1).
- The Capability Assessment deliverable includes an architecture maturity assessment (governance, skills, repository quality, reuse) (C220 Part 4 §4.2.10); readiness uses maturity levels per factor (C220 Part 2 §7).
- C220 Part 5 points to the Architecture Maturity Models guide (G203); its content is summarised in project-and-maturity-guides.md.

## 7 G184 The TOGAF Leader's Guide to Establishing and Evolving an EA Capability (guide suggests)
- Audience: the EA Capability Leader; it expands the Preliminary Phase rather than adding to the ADM and stresses there is no single right EA capability model; fit depends on enterprise context and purpose (G184 §1).
- It walks context (business and operating models, organisation, accountability and risk models, EA principles), business objectives for the capability (expectations, depth and breadth, organisation model, success measures), governance, alignment with other frameworks, tailoring of content and metamodel, the EA team's organisation model (roles, skills, capacity, scope), process touch-points with enterprise processes, a capability roadmap, and change management and sustaining (G184 §4–12).
- G184 §13 maps its topics to ADM phases (e.g. enterprise and EA context to a partial Phase B, objectives to Phase A, governance to partial Phase B), as an example "configuration" of the ADM for building the capability (G184 §13.1).
- Use G184 when a user asks how to start or revive an EA team; label advice "G184 suggests".

## 8 See also
Chief Architect governance: chief-architect-governance.md. Gate checklists and packs: governance-gates-and-checklists.md. Roles and RACI: roles-and-raci.md. Skills: building-blocks-and-roles.md. Maturity and project management: project-and-maturity-guides.md.
