# Business Architecture guide set (guidance only; cite as G### §Y; the standard itself is C220)

Contents (§10 added in v2): 1 Map of the set · 2 G211 capabilities · 3 G178 value streams · 4 G190 information maps · 5 G18A business models · 6 G176 business scenarios · 7 G233 capability planning · 8 Cross-references and ADM phase feed · 9 Rules of thumb · 10 Missing: G206

Status: these are Series Guides, i.e. "guide suggests", never "the standard requires". The standard itself names capability, value stream, organization and information maps as the core business architecture views (C220 Part 1 §4.5.3–4.5.6; C220 Part 4 §3.6.4.26–29).

## 1 Map of the set
| Guide | Concern it answers | Key artifact | Main ADM use |
|---|---|---|---|
| G18A Business Models | Why and how the enterprise creates, delivers, captures value | Business Model diagram / canvas | Phase A input, frames Phase B |
| G176 Business Scenarios | What real problem and outcomes drive the work | Business Scenario document | Preliminary, A, B (also later) |
| G211 Business Capabilities | What the business can do | Capability map, heat maps | A (identify), B (assess gaps) |
| G178 Value Streams | How value reaches a stakeholder | Value stream map, stages | A, B; requirements in Req Mgmt |
| G190 Information Mapping | What the business must know | Information map | A, B; feeds C data |
| G233 Business Capability Planning | How to plan change over capability instances | Capability instances in value streams, gaps and plateaus | B, E, F |
| G206 Organization Mapping | Who has the capabilities | Organization map | A, B; see organization-and-readiness-guides.md |
Separate the concerns: what we do (capability), who does it (organisation), how value is achieved (value stream), how it runs operationally (process), what information is needed (G178 §1.4).

## 2 G211 Business Capabilities
- Idea: a capability is an ability or capacity the business holds or trades to reach a purpose; it states what is done, not how, why or where (G211 §2).
- Naming: noun-based on a single business object (e.g. Project Management); description "the ability to ..." in one or two precise sentences; do not copy department names because structures change while capabilities endure (G211 §2.1).
- Elements that realise a capability: people, processes, information, resources; the test that something is a capability and not a process, function or service (G211 §2.2).
- Mapping: top-down (about 20–30 level-1 capabilities, needs executive involvement), bottom-up, usually combined; sources are organisation structure, business model, strategic and financial plans; common mistake is transposing the org chart (G211 §3.1).
- Structure: stratification (tiers, e.g. strategic / customer-facing / supporting) and levelling (commonly three to six levels) (G211 §3.2).
- Analysis: heat mapping (maturity, effectiveness, performance, value/cost, coverage, criticality) and relationship mapping to organisation, value stream and process (G211 §5). Processes enable capabilities that deliver value in value streams (G211 §5.2.3).
- ADM: introduced in the Preliminary Phase, mapped in Phase A, gap detail and heat maps in Phase B (G211 §6).

## 3 G178 Value Streams
- A Business Architecture value stream is end-to-end value-adding activities creating a result for a customer, stakeholder or end user, seen from the stakeholder's viewpoint; unlike value chains (economic), value networks (participants) and lean value streams (process waste) (G178 §1.2–1.3).
- Value stream = name (verb-noun, active, initiating stakeholder's view), description, triggering stakeholder, value. Stage = name, description, participating stakeholders, entrance criteria, exit criteria, value item (G178 §2.1–2.2).
- Map capabilities to stages to find critical capabilities and capabilities contributing to no stream (G178 §2.3).
- Principles: clear triggering stakeholder; start with external value streams; value streams are not capabilities or capability components; keep it concise and do not drop to operational detail (G178 §3.1).
- Capability model and value stream map can be built in either order; drafting value streams first often shows results sooner (G178 §3).
- A stage can map to one or more processes; value streams are outside-in, processes inside-out (G178 §1.4).

## 4 G190 Information Mapping
- An Information Map groups information concepts and the links between them; the concepts are the business's own vocabulary (client, account, product) found by listening for nouns and testing whether anyone must know, store or manipulate the thing (G190 §2).
- Information concepts model the business, not an IT system; an information concept is not a data model, though the data architect uses the map as input to conceptual data (G190 §1, §5).
- Link information first to capabilities (capabilities use and establish information); value streams relate only indirectly, through capabilities; keep the map independent of the organisation map and trace to units through capabilities (G190 §4).
- ADM: Phase A find existing maps; Phase B build concepts and links; Phases C and D translate into data models and related elements; Phase E may update the map (G190 §6).

## 5 G18A Business Models
- A business model describes how an organisation creates, delivers and captures value; the guide illustrates the Business Model Canvas as one technique (G18A §1–2).
- Business model is the abstract alignment view; Business Architecture elaborates it into capabilities, value streams, organisation and information (G18A §4).
- Uses in the ADM: input to Phase A and B; identifies partners and stakeholders, validates goals and drivers, shows capability and value-stream gaps, scopes the Statement of Architecture Work, shapes principles and the value proposition (G18A §5).

## 6 G176 Business Scenarios
- Technique to validate, elaborate or change the premise of an architecture effort through iterations of planning, gathering, analysis, documentation and review until fit for purpose (G176 §1, §3.2).
- A scenario describes real problems, business and technology environment, value streams enabled by capabilities, desired outcomes, and the human and computing actors; outcomes should be SMART (G176 §1).
- Six steps: problem; business and technical environment; objectives; human actors; computer actors; fitness-for-purpose check (G176 §3.1, §7.2).
- Not use cases, business models, business cases or engineering specifications (G176 §1). Principally used in Preliminary, A and B phases (G176 §1).
- Document structure: executive summary, roadmap, scenario, business and technical environment, analysis, prioritised standardisation areas, next steps (G176 §4).

## 7 G233 Business Capability Planning
- Uses capabilities and value streams together, with homework first: mission and vision, org chart, financials and plans, application catalogue and information objects (G233 §1, §4).
- Recommends modelling in ArchiMate with a shared modelling tool (G233 §3).
- Capability instance: a capability mapped to the resources, applications and processes needed in a given value stream; modelling instances avoids bloating the capability catalog with specialisations (G233 §6.4).
- Four planning scenarios per instance: optimise, consolidate, create, retire; check other value streams before retiring or consolidating (G233 §7.1).
- Gaps (application, process, resource, role/stakeholder, information/data) are grouped into plateaus that keep the value stream working; work packages are left to project/programme management (G233 §7.1.1, §7.2).
- G233 supersedes white paper W16C (G233 preface).

## 8 Cross-references and phase feed
Business model (G18A) → Phase A vision and scope. Business scenario (G176) → Phase A/B requirements and ARS. Capability map (G211) + value stream map (G178) → Phase B baseline/target; heat map gaps → candidate roadmap components. Information map (G190) ↔ capabilities → Phase C data. Capability instances and gaps (G233) → Phases E and F work packages and plateaus (Transition Architectures). Requirements Management can source requirements from value streams and business scenarios (C220 Part 1 §13.3 step 1).

## 9 Rules of thumb for Workflow H
Start from capabilities and value streams; keep value streams at strategy level; do not decompose into processes; name capabilities noun-based and value streams verb-noun; use heat maps against a stated lens; link information to capabilities, not directly to value streams.

## 10 G206 Organization Mapping
Now covered in organization-and-readiness-guides.md: the map shows units, partners and stakeholder groups and their working relationships, differs from an organization chart, and is related to capabilities (many-to-many) and kept independent of the information map (G206 §2–5; C220 Part 1 §4.5.5).
