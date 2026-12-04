# Authoring playbook: catalogs, matrices and diagrams (how to produce each artifact)

Contents: 1 How to author any artifact · 2 Preliminary and Phase A · 3 Phase B Business · 4 Phase C Data · 5 Phase C Application · 6 Phase D Technology · 7 Phases E, F and Requirements Management · 8 Choosing artifacts

Sources: artifact names and purposes from C220 Part 4 §3.6; entity types from C220 Part 4 §2; business-architecture techniques from G211, G178, G190, G206 where marked. "Tip" entries are **my suggestions**. Artifacts are recommended, not mandatory; choose per the Tailored Framework (C220 Part 4 §3.6).

## 1 How to author any artifact
1. Name the stakeholder question it answers (C220 Part 2 §3.3 step 4: choose artifacts each group must validate).
2. Identify the metamodel entities involved (C220 Part 4 §2); catalogs list one or two entity types, matrices cross two, diagrams show structure or flow.
3. Build catalogs first (the definitive lists), then matrices (relationships), then diagrams (communication); reuse the same names throughout.
4. Source from the Repository before creating new content; record gaps (C220 Part 1 §1.1.1).
5. Validate with the audience, version and store in the Repository.

## 2 Preliminary and Phase A
| Artifact | Type | Purpose and build | Tip |
|---|---|---|---|
| Principles catalog | catalog | List business and architecture principles used to judge options and govern change | Include rationale and implications; Board approves (C220 Part 2 §2.4) |
| Stakeholder catalog | catalog | Stakeholders, influence and concerns; feeds the stakeholder map and Communications Plan | Keep sensitive details outside the shared repository (C220 Part 4 §3.6.3.1) |
| Value Chain diagram | diagram | Orientation view of the enterprise and its environment; presentational | One page, executive audience |
| Solution Concept diagram | diagram | "Pencil sketch" of the envisaged solution | Label as concept, not design |
| Business Model diagram | diagram | How value is created, delivered, captured (G18A) | Use the canvas or equivalent; keep it abstract |
| Business Capability map | diagram | Capabilities needed to meet purpose (G211) | Noun-based names; 20–30 level-1 items; see G211 §3 |
| Value Stream map | diagram | End-to-end value-adding activities for a stakeholder (G178) | Verb-noun names; triggering stakeholder; strategy level |

## 3 Phase B Business
Catalogs
| Artifact | Purpose and build | Tip |
|---|---|---|
| Organization/Actor | Definitive list of participants that interact with IT | Use for requirement completeness checks |
| Driver/Goal/Objective | How drivers become goals, objectives, measures | Publish one cross-organisation version |
| Role | Authorisation levels or zones | Align with security design |
| Business Service/Function | Functional decomposition in queryable form | Supports capability identification |
| Location | Where operations and architecturally relevant assets sit | Maintain one list |
| Process/Event/Control/Product | Hierarchy of processes, triggering events, outputs and controls | Do not over-detail when working at strategy level (G178 §3.1) |
| Contract/Measure | Master list of service contracts and measures | Link to SLAs |
| Business Capabilities | List of capabilities (G211) | Define each with "the ability to…" |
| Value Stream | List of value streams (G178) | One entry per triggering stakeholder outcome |
| Value Stream Stages | Stages with entrance/exit criteria and value items (G178 §2.2) | Link each stage to capabilities |
| Business Glossary | Unambiguous names and definitions of EA elements | Start from existing glossary (G190 §3) |
Matrices
| Business Interaction | Interactions between organisations and functions; shows dependencies |
| Actor/Role | Which actors perform which roles; drives security and training needs |
| Value Stream/Capability | Capabilities needed by each stage (G178 §2.3) |
| Strategy/Capability | Capabilities needed by each strategy statement |
| Capability/Organization | Organisation elements that implement each capability; reveals duplication (G211 §5.2.1) |
Diagrams
| Business Footprint | Links goals, organisation units, functions and services to technical components; shows traceability |
| Business Service/Information | Information consumed or produced by each service |
| Functional Decomposition | One-page view of organisational capabilities relevant to the architecture |
| Product Lifecycle | State transitions of a business product |
| Goal/Objective/Business Service | How services contribute to vision and strategy |
| Business Use-Case | Relationships between consumers and providers of services |
| Organization Decomposition | Actors, roles and locations in an organisation tree |
| Process Flow | Sequential flow of control among activities, optionally swim-lanes |
| Business Event | Events and the processes they trigger |
| Business Capability map | See §2; add heat maps with a stated lens (G211 §5.1) |
| Value Stream map | See §2; map stages to capabilities (G178 §2.3) |
| Organization map | Units, partners, stakeholder groups and their working relationships (G206 §2) |
| Information map | Information concepts and relationships; link to capabilities (G190 §4) |
Build order (my suggestion): glossary → capability and value stream catalogs → maps → matrices → footprint and decomposition diagrams → process-level diagrams only if scope needs them.

## 4 Phase C Data
| Artifact | Type | Purpose |
|---|---|---|
| Data Entity/Data Component | catalog | Lists data used across the enterprise and how entities are structured |
| Data Entity/Business Function | matrix | Which functions use which data entities |
| Application/Data | matrix | Which applications create, read, update or delete which entities (CRUD) |
| Conceptual Data | diagram | Relationships among critical entities for business stakeholders |
| Logical Data | diagram | Logical view for developers and database designers |
| Data Dissemination | diagram | How logical entities are realised by application components; sizing |
| Data Security | diagram | Access by roles, units, applications; compliance with privacy rules |
| Data Migration | diagram | Extract, transform, load from source to target |
| Data Lifecycle | diagram | State changes from creation to disposal |
Tip: start from the information map (G190 §6) and keep information concepts distinct from data models.

## 5 Phase C Application
| Artifact | Type | Purpose |
|---|---|---|
| Application Portfolio | catalog | All applications; scopes change and standard set |
| Interface | catalog | Interfaces between applications; early dependency scoping |
| Application/Organization | matrix | Applications supporting organisational units |
| Role/Application | matrix | Roles using applications |
| Application/Function | matrix | Applications supporting business functions |
| Application Interaction | matrix | Communications between applications |
| Application Communication | diagram | Components, interfaces, associated data and services |
| Application and User Location | diagram | Geographic distribution of applications and users |
| Application Use-Case | diagram | Consumers and providers of application services |
| Enterprise Manageability | diagram | Management software interactions (a filter on communication diagram) |
| Process/Application Realization | diagram | Sequence when several applications execute a process |
| Software Engineering | diagram | Packages, modules, services for development impact analysis |
| Application Migration | diagram | Baseline-to-target application moves and temporary components |
| Software Distribution | diagram | Distribution of software across the estate |

## 6 Phase D Technology
| Artifact | Type | Purpose |
|---|---|---|
| Technology Standards | catalog | Agreed technology standards, versions, lifecycles, refresh |
| Technology Portfolio | catalog | All technology in use; basis for standards |
| Application/Technology | matrix | Mapping of applications to platforms |
| Environments and Locations | diagram | Which locations host what; deployment environments |
| Platform Decomposition | diagram | Technology platform supporting the information systems architecture |
| Processing | diagram | Deployable units and how they are deployed |
| Networked Computing/Hardware | diagram | Deployment architecture, network zones |
| Network and Communications | diagram | Communication between assets in the technology architecture |

## 7 Phases E, F and Requirements Management
| Artifact | Phase | Purpose and tip |
|---|---|---|
| Project Context diagram | E | Scope of a work package: what it adds, removes or impacts |
| Benefits diagram | E | Opportunities classified by size, benefit and complexity for prioritisation |
| Implementation Factor catalog | E | Factors affecting the plan and the deductions drawn |
| Consolidated Gaps, Solutions, and Dependencies matrix | E | Group gaps; assess solutions and dependencies; plan work packages |
| Architecture Definition Increments table | E | Plan Transition Architectures and increments per project |
| Transition Architecture State Evolution table | F | Proposed state of architecture over time (use your taxonomy) |
| Business Value and Risk matrix | F | Value index vs risk index to prioritise |
| Requirements catalog | Req Mgmt | Things the enterprise must do; also a quality check on fitness for purpose |

## 8 Choosing artifacts
Tailor by decision: executives need maps and one-page views; designers need logical diagrams; governance needs catalogs and matrices that can be filtered. Artifacts with no consumer should not be produced (C220 Part 1 §1.5.2: depth sufficient for purpose "and no more"). G248 suggests which entities become building blocks by change profile; see building-blocks-and-roles.md.
