# Building blocks selection and architecture roles (G248, G249; guidance only)

Contents: 1 Standard's building block rules · 2 G248 change profiles · 3 G248 approach through the ADM · 4 G249 roles · 5 G249 skills and proficiency · 6 Superseded: G198

## 1 What the standard already says
ABB/SBB definitions, specification minimums and the ADM stages at which building blocks evolve are in C220 Part 4 §5 (see content-framework.md). G248 and G249 are guides layered on that.

## 2 G248 An Approach to Selecting Building Blocks
- Purpose: choose which Content Metamodel entities to treat as building blocks according to three "change profiles", with a checklist for judging deliverables; it does not cover other tailoring such as terminology (G248 §1; see G184 and G186 for that).
- Change profiles: Rapid (short, delivery-driven, simple components), Functional (capability-driven, bounded, fast cycles, e.g. agile techniques), Robust (risk- and architecture-driven, larger, often interoperable across enterprises, managed projects/programmes). Most large enterprises use all three; most transitions are Functional (G248 §2).
- Selection: Table 3-1 groups metamodel entities per profile. Rapid focuses on drivers, goals, objectives, actors, organisation units, locations, requirements, work packages, constraints, courses of action, business information and physical components. Functional adds gaps, principles, business capabilities, value streams, business services, service quality, measures, use cases/user stories, processes, products, roles, data entities, application and technology services. Robust adds assumptions, policies and standards, and further capability entities (G248 §3).
- Viewpoints are configured per profile and iterations of different profiles are reconciled (G248 §3.2–3.5).
- Uses the four abstraction levels why/what/how/with what (context, concept, logical, physical) from C220 Part 0 §3.7 (G248 §4).
- Phase H starts the change: if a change does not impact the EA, use ordinary change management; if it does, start an ADM cycle; if the cycle needs new capability, run the Preliminary Phase (G248 §5).
- Stages: establish context, outline concept, configure change, checklists and governance, realise physical and logical, assure conceptual realisation (G248 §6–11).
- Use when asked "which building blocks or artifacts do we need for this kind of change". Say "G248 suggests".

## 3 Where it fits
Phase A: choose profile and abstraction levels. Phases B–D: select ABB entity types for the profile. Phase E: SBBs. Phase H: classify change. Deliverables: ABB and SBB templates (assets/templates/architecture-building-blocks.md, solution-building-blocks.md).

## 4 G249 Architecture Roles and Skills
- Frames roles as a basis for an architecture practice, set up during the Preliminary Phase, illustrative not prescriptive; terms: job (position), role (expected activities and skills), assignment (piece of work) (G249 §1, §3, §4).
- Example roles: Chief Architect (special case of Enterprise Architect; strategic, political, collaborative), Enterprise Architect, Segment Architect (business and technical), Solution Architect; stakeholders and specialist roles are outside the standard's detail (G249 §4, §4.1–4.4).
- Minimum of three levels (chief/enterprise, segment, solution) to which more can be added to match governance levels (G249 §4).
- Benefits of defined roles and skills: clearer hiring, fair assignment, self-assessment, training investment, career paths, retention (G249 §3).

## 5 G249 skills and proficiency
- Skill categories: Application, Architecture, Business, Change, Data, Generic, Legal, Technology (G249 §5).
- Proficiency levels: 1 Background, 2 Aware, 3 Knowledgeable, 4 Expert; a matrix assigns levels per skill to enterprise, business, data, application, technology domain and solution architects (G249 Tables 5-1, 5-2). Quote the matrix by reference, do not reproduce it.
- Skills assessment also appears in the Capability Assessment's architecture maturity part (C220 Part 4 §4.2.10).

## 5a G249 extras added in v2
- Role KPIs: each of the four role entries lists stakeholders and example KPIs (stakeholder satisfaction 3 of 5 or better, service levels, benchmarking quartile, delivery within agreed boundaries); see chief-architect-governance.md §1 for the Chief Architect set (G249 §4.1–4.4).
- Skills matrix scale: 71 skills; totals across the six role columns 222 (Enterprise Architect), 194, 190, 185, 189, 186; Enterprise Architect mean 3.13 with 15 Level-4 skills; no Level-1 ratings (G249 Table 5-2 summary rows). Quote by reference, not reproduction.
- Segment and domain: a segment is a coherent grouping of capabilities managed as a portfolio or programme of change; the business, application, data and technology domains are four IS/IT-related segment viewpoints (G249 §4.3).
- Open Group Certified Architect (Open CA) programme: experience-based certification for Business, Digital, Enterprise and Solution/IT architecture, at three levels: Certified, Master Certified, Distinguished (G249 Appendix A).
- The Solution Architect also produces consolidated roadmaps through implementable Transition Architectures (G249 §4.4); responsibilities for the Chief, Enterprise and Segment roles are in roles-and-raci.md.

## 6 Superseded: G198
G249 states it supersedes G198 Architecture Skills Framework (G249 preface). C220 Part 0, C220 Part 5 and G217 still cite G198 by name. Never cite G198; if a user mentions it, say it has been superseded by G249 and answer from G249. G184 §9.3.2 also refers to a skills framework in general terms.
