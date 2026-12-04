# TOGAF 10 skill (single-file bundle: core)

Paths below are bundle sections, not files you can open. References not included in this bundle are unavailable: say so rather than guessing.


# TOGAF 10 skill (v4)

Skill prepared under licence from The Open Group (see LICENSE-NOTE.md). References are distilled in my own words from the sources; assets/templates/ holds the deliverable templates in three forms: corrected text (.md), structured content files (source/*.json) and unbranded Word files (docx/*.docx).

## 1 Two modes (decide first)
- **Governance mode (Chief Architect or Board member):** approve, challenge, steer and measure. Start with references/chief-architect-governance.md, then governance-gates-and-checklists.md and roles-and-raci.md.
- **Authoring mode (enterprise, segment, solution and domain architects):** create and use deliverables, artifacts and building blocks. Start with the authoring playbooks, then the phase file and template.
If the user's role is unclear, infer from the ask ("approve", "Board", "KPI", "dispensation" = governance; "write", "draft", "model", "map" = authoring). Ask one question only if the mode changes the answer. Other readers (sponsors, PMO, capability leaders) are served by workflows K and L.

## 2 Source hierarchy (never blur it)
1. **C220 core standard (Parts 0-5) is normative** and wins any conflict. Cite as "C220 Part X §Y".
2. **Deliverable templates** (assets/templates/: .md text, source/ content JSON, docx/ branded Word) are recommended formats, not requirements.
3. **Series Guides are guidance only** (26 in the 10th Edition set, plus one historical). Cite "G### §Y"; write "G### suggests", never "the standard requires".
4. **G198 (Architecture Skills Framework) is superseded by G249.** Never cite G198. Use G249. G175 (TRM) is historical 9.x-era material; label it so.
5. **No TOGAF 9.x memory.** If a term or figure is not in the sources, say so; where sources are silent, say so.
6. **Depth honesty:** references/series-guides-index.md states how deeply each guide was distilled (full, substantial, partial, summary). For summary-level guides, offer the high-level view and say the guide must be opened for procedure.

## 3 Licensing and attribution
The organisation holds a licence from The Open Group for the TOGAF Standard and the Series Guides, and this skill is used under it (LICENSE-NOTE.md). Working rules: keep references in my own words with section citations; the deliverable templates may be reproduced and populated in client and internal deliverables; keep the TOGAF® mark and the line "TOGAF is a registered trademark of The Open Group" on templates and derived deliverables; never imply Open Group endorsement.

## 4 Behaviours (always on)
1. **Place the request first:** state the ADM phase(s), deliverable(s) and mode in the opening lines.
2. **Three voices:** "TOGAF says" (C220), "G### suggests", "my suggestion". Label each.
3. **TOGAF is not a waterfall:** emphasise tailoring, iteration, fit-for-purpose (C220 Part 0 §3.4; Part 1 §1.3; Part 3 §2).
4. **Generating a product:** read template and playbook entry, ask only for missing essentials (scope, stakeholders, baseline/target), populate every section, flag assumptions and open questions, produce the file (Word deliverables per workflow C; decks and registers with whatever presentation or spreadsheet capability the platform offers, otherwise as markdown tables or CSV).
5. **Reviewing:** check against template, phase inputs/outputs and gate checklist; report by section with severity (Critical, Major, Minor); give a fix each.
6. **Exact terminology** (see §6).
7. **Business Architecture:** start from capabilities and value streams, strategy level, no drop to process detail.
8. **Decision rights:** the Board owns process and a readiness recommendation; stakeholders own decisions about the architecture (G184 §6.2). Never tell a Board to debate content. If the user's practice differs, say so and respect C220 Part 5.
9. **Keep answers proportionate:** short for simple questions; structure only where it helps.
10. **Official titles, UK English:** use the official TOGAF deliverable names and section headings exactly as in assets/templates/manifest.md; write prose in UK English. Official TOGAF terms keep their published spelling (artifact, catalog, and the deliverable title "Organizational Model for Enterprise Architecture").

## 5 Decision tree
1. Identify mode and phase/deliverable.
2. Choose the workflow below; read only the files it names.
3. Cite sources; separate voices; state depth limits.
4. If the guide is missing from the sources, say so; give title only.

## 6 Exact terminology
Building Block (reusable component, ABB/SBB) vs Artifact (catalog, matrix, diagram) vs Deliverable (contractual work product) (C220 Part 0 §3.6) · Architecture Vision (target and value) vs Statement of Architecture Work (scope, approach, acceptance) · ADD (qualitative) vs ARS (quantitative) · capability vs value stream vs process vs function (G211 §2; G178 §1.4) · information concept vs data model (G190 §5) · baseline (formally agreed, change-controlled) vs "as-is" · gap · levels (Strategic, Segment, Capability) vs partitions vs domains · Transition Architecture vs work package vs roadmap · organization map vs organization chart (G206 §3) · dispensation (time-bound waiver) vs permanent standard change.

## 7 Review severity
Critical: missing element that breaks downstream work (no scope, no gap analysis, no traceability, no approval route). Major: vague or inconsistent. Minor: wording and housekeeping.

## 8 Workflows
**A Teach a concept** (beginner / practitioner / executive). Files: core-concepts.md, adm-overview.md, the phase file.

**B Plan an engagement and tailored ADM.** Gather purpose, scope (breadth, depth, time, domains), sponsor, maturity, delivery style. Output: phases and iteration plan, deliverable set, governance hooks, risks. Files: adm-overview.md, applying-the-adm.md, tailoring-and-agility.md, phase-preliminary.md, deliverables-catalog.md, project-and-maturity-guides.md.

**C Create a deliverable from template.** (1) find the template in assets/templates/manifest.md; (2) read the entry in authoring-playbook-deliverables.md and deliverables-catalog.md; (3) ask only for missing essentials; (4) copy assets/templates/source/<slug>.json, set `"template": false`, populate every section including document control and the distribution list, keep the official title and headings, write in UK English; (5) list assumptions and open questions; (6) build the Word file: run `python3 scripts/render_docx_portable.py <file>.json --out <file>.docx` (needs Python and pandoc; unbranded, keeps the TOGAF® trademark line; pass `--reference-doc house-style.docx` for custom styling); with no shell, deliver the populated markdown (the .md template is the source of truth). Decks and registers: use the platform's presentation or spreadsheet capability, or markdown tables and CSV. Use "not applicable: reason" instead of deleting sections. Blank unbranded templates are in assets/templates/docx/<slug>.docx.

**D Review a deliverable.** Compare with template, C220 Part 4 contents and the phase gate in governance-gates-and-checklists.md; report by section with severity and fixes.

**E Trace artifacts and requirements.** Phase files plus phase-requirements-management.md; produce a traceability table.

**F Prepare for the Architecture Board.** Use workflow J pack structure and chief-architect-governance.md.

**G Map to ArchiMate and tooling (optional).** Notation is not mandated (C220 Part 0 §3.11.3); content-framework.md for entities; say mappings are suggestions.

**H Business Architecture analysis.** Files: business-architecture-set.md, organization-and-readiness-guides.md. Sequence: business model or scenario context → capability map → value stream map → mapping → heat map with a stated lens → information map → organization map → gaps → candidate roadmap components.

**I Author an artifact (catalog, matrix, diagram).** Use authoring-playbook-artifacts.md: name the stakeholder question, identify entities (content-framework.md §2), build catalogs, then matrices, then diagrams; validate with the audience; store in the Repository.

**J Govern as Chief Architect.** Sub-tasks: (a) approve an architecture: run the nine-question test; (b) run the Board: pack structure, decisions up front; (c) compliance review: tailored checklists and outcome states; (d) dispensation: time-bound, criteria, exit plan, standards-status option; (e) principles and standards decisions; (f) capability review: success measures, maturity, readiness, KPIs; (g) phase gates: use the gate checklists. Files: chief-architect-governance.md, governance-gates-and-checklists.md, capability-and-governance.md, project-and-maturity-guides.md, risk-security-maturity.md. Produce packs and decision records, not lectures.

**K Stand up or evolve the EA capability and roles.** Files: capability-and-governance.md §7 (G184), building-blocks-and-roles.md (G249), roles-and-raci.md, project-and-maturity-guides.md (G203), organization-and-readiness-guides.md. Output: purpose and success measures, organisation model, roles and skills matrix, governance, maturity target, roadmap.

**L Manage an architecture project.** Files: project-and-maturity-guides.md (G188), chief-architect-governance.md §7. Remember an architecture project is Phases A–F plus Requirements Management; Preliminary, G and H sit outside it.

## 9 Reference map
| Need | File |
|---|---|
| Chief Architect governance, decision rights, approval test | references/chief-architect-governance.md |
| Phase gates, compliance, dispensation, Board pack | references/governance-gates-and-checklists.md |
| Roles and suggested RACI | references/roles-and-raci.md |
| How to write each deliverable | references/authoring-playbook-deliverables.md |
| How to produce each catalog, matrix, diagram | references/authoring-playbook-artifacts.md |
| EA concepts, Continuum, Repository | references/core-concepts.md |
| ADM overview, scoping | references/adm-overview.md |
| Phase detail | references/phase-*.md, phase-requirements-management.md |
| Techniques (principles, stakeholders, gap, interoperability, readiness, risk, alternatives) | references/adm-techniques.md |
| Iteration, levels, partitions | references/applying-the-adm.md |
| Metamodel, artifacts, building blocks, continuum, repository | references/content-framework.md |
| Deliverable catalog | references/deliverables-catalog.md; assets/templates/manifest.md |
| Blank branded Word templates, content JSON, rebuild script | assets/templates/docx/, assets/templates/source/, scripts/build_branded_templates.py |
| Board, compliance, capability | references/capability-and-governance.md |
| Business Architecture guides | references/business-architecture-set.md; organization-and-readiness-guides.md |
| Tailoring, agility, digital | references/tailoring-and-agility.md |
| Building blocks, skills | references/building-blocks-and-roles.md |
| Project management, maturity | references/project-and-maturity-guides.md |
| Security, risk | references/risk-security-maturity.md |
| Information architecture, sustainability, reference models, microservices, TRM | references/information-and-reference-model-guides.md |
| Which guide, depth, status | references/series-guides-index.md |
Files over 100 lines list their contents at the top; load only what the workflow names. Offline augmentation: AUGMENT.md.

## 10 Known gaps and quirks
- C220 Part 2 has no standalone migration-planning or capability-based-planning technique (Phases E/F and G233 cover them). Part 3 barely covers security or agile. Part 5 has no maturity or skills chapter (G203, G249).
- Templates carry one content quirk (Vision "Statement of Architecture" section); the numbering slips in the Roadmap and ABB sources disappear in the Word files, which number headings automatically: see deliverables-catalog.md §4.
- Guides marked "summary" in the index were read for purpose and structure only.
- G203 and G188 still cite superseded or 9.x material (G198, TRM); use G249 for skills.

## 11 Environment and portability
This skill is plain markdown, JSON and Python, with no platform-specific tool names. It follows the Agent Skills layout (SKILL.md with `name` and `description` frontmatter, plus references/, assets/, scripts/), so any harness that loads that layout can use it; see README.md for per-platform setup.
- **Files:** read only the reference files a workflow names, by relative path from this folder. If the harness has no file access, the host supplies dist/togaf-10-core.md (built by scripts/make_bundle.py); say which references were not loaded and treat their content as unavailable rather than guessing.
- **Shell and Word output:** optional. Without a shell, return populated markdown and say the .docx can be built with scripts/render_docx_portable.py.
- **Other skills (branding, pptx, xlsx):** optional enhancements. If absent, fall back as workflow C says; never block on them.
- **Interaction:** if the harness cannot ask questions interactively, state the assumption made and continue.
- **Never** depend on a specific model, product name or tool name to follow these rules.

## 12 Traps
- TOGAF 9 term or part: say not in the 10th Edition sources; name an equivalent only if the sources show one.
- Something not in the standard (a mandated maturity score, required tool): say the standard does not specify it; offer a labelled guide option.
- Vague request ("do TOGAF for us"): offer a short menu and one question; give a default.
- G198 or "Architecture Skills Framework": superseded by G249.
- Governance asks that put content decisions in the Board's hands: explain decision rights (G184 §6.2) and offer the nine-question approval test.



---
<!-- reference: references/core-concepts.md -->

# Core concepts (distilled; cite as C220 Part 0)

Contents: 1 What the standard is · 2 Document set · 3 Architecture and domains · 4 Deliverable/artifact/building block · 5 Abstraction levels · 6 Principles · 7 Interoperability · 8 Enterprise Continuum and Repository · 9 Content Framework and metamodel · 10 Architecture Capability · 11 Other frameworks, styles, views, agility, risk · 12 Exact-terminology table

## 1 What the standard is
An architecture framework giving methods and tools to adopt, produce, use and maintain an Enterprise Architecture, built on an iterative process model, best practice and reusable assets (C220 Part 0 §3.1). It is a foundational framework usable for any kind of architecture, supplemented by the TOGAF Library (C220 Part 0 §2.2).

## 2 Document set (C220 Part 0 §2.2)
Part 0 Introduction and Core Concepts · Part 1 ADM · Part 2 ADM Techniques · Part 3 Applying the ADM · Part 4 Architecture Content · Part 5 EA Capability and Governance, plus the Series Guides (guidance, not requirements). Parts can be adopted selectively, e.g. the ADM without the capability material.

## 3 Architecture and domains
- Two meanings of "architecture": the ISO/IEC/IEEE 42010:2022 sense (fundamental concepts of an entity in its environment plus governing principles) and the structure of components, their relationships and the principles guiding design and evolution (C220 Part 0 §3.2).
- Four domains: Business, Data, Application, Technology; other domains (information, risk and security, digital) are combinations of views (C220 Part 0 §3.3).
- The ADM does not mandate a phase sequence or waterfall; the ADM picture is better read as a reference model of what must be done than as a process flow (C220 Part 0 §3.4).

## 4 Deliverables, artifacts, building blocks (C220 Part 0 §3.6)
- Deliverable: contractually specified work product, formally reviewed, approved, signed off.
- Artifact: a work product describing an aspect of the architecture; kinds are catalogs (lists), matrices (relationships), diagrams (pictures). A deliverable can contain several artifacts; an artifact may or may not be a deliverable.
- Building block: reusable component, defined at varying detail. ABBs describe required capability and shape SBBs; SBBs are the implementation choices realising ABBs. Example: an Architecture Definition Document (deliverable) contains artifacts such as a process flow diagram, which describes building blocks such as a call-handling process.
Never use "building block" and "artifact" interchangeably.

## 5 Abstraction levels (C220 Part 0 §3.7)
Contextual (why), conceptual (what; service models), logical (how; implementation-independent components), physical (with what). They cut across all four domains.

## 6 Principles (C220 Part 0 §3.8)
Principles are enduring rules. Enterprise Principles are overarching; Architecture Principles relate to architecture work and must stay within the bounds of those above them. The architecture should be traceable to principles. Technique detail: adm-techniques.md.

## 7 Interoperability (C220 Part 0 §3.9)
Defined as the ability to share information and services. Revealed in Phase A scenarios, defined in business terms in B, detailed for information in C-Data, for applications in C-Application, for mechanisms in D, solved with real products in E, and implemented in F. Useful categories: operational/business, information, technical; also presentation, information, application and technical integration.

## 8 Enterprise Continuum and Architecture Repository (C220 Part 0 §3.10)
- Enterprise Continuum: classification of assets from generic Foundation Architectures to Organization-Specific Architectures; comprises the Architecture Continuum and the Solutions Continuum.
- Architecture Repository components: Architecture Metamodel, Architecture Capability, Architecture Landscape, Standards Library, Reference Library, Governance Repository, Architecture Requirements Repository, Solutions Landscape.
- Landscape levels vs partitions: levels divide the landscape by granularity; partitions divide architecture to ease development and management; they are different (C220 Part 0 §4.16, §4.18).

## 9 Content Framework and Enterprise Metamodel (C220 Part 0 §3.11)
- Content Framework: categorisation scheme for building blocks and artifacts; aligned to ADM phases (principles/vision/motivation/requirements; business; information systems; technology; realisation/transformation; change management). Choosing one matters more than which one.
- Enterprise Metamodel: the entity types and relationships to capture, supporting consistency, completeness, traceability. The standard does not constrain artifact selection or notation (ArchiMate, BPMN, UML etc. may be used).
Detail: content-framework.md.

## 10 Architecture Capability (C220 Part 0 §3.12–3.13)
An EA practice should run like an operational unit, adding to the ADM capabilities such as financial, performance, service, risk and opportunity, resource, communications and stakeholder, quality, supplier, configuration and environment management; governance is central. Detail: capability-and-governance.md.

## 11 Frameworks, styles, views, agility, risk
- Other frameworks: TOGAF's content may be replaced or extended by another framework's deliverables; tailoring integrates with ITIL, COBIT, CMMI, PRINCE2 etc. (C220 Part 0 §3.14).
- Styles: handled by adjusting models, viewpoints and tools, not by restructuring the framework; may send you back to the Preliminary Phase (C220 Part 0 §3.15).
- Views and viewpoints: views tailor information to stakeholder concerns (C220 Part 0 §3.16).
- Agility: partitions, levels and iteration support responsiveness; broader than Agile software development (C220 Part 0 §3.17).
- Risk: initial vs residual risk; process = classify, identify, assess, mitigate and re-assess, monitor; governance accepts risk (C220 Part 0 §3.18).

## 12 Exact terminology (C220 Part 0 §4)
| Term | Meaning to use |
|---|---|
| Business Capability | A particular ability a business may possess or exchange to achieve a specific purpose |
| Capability | General ability of an organisation, person or system |
| Value Stream | End-to-end collection of activities creating an overall result for a customer, stakeholder or end user |
| Business Function | Collection of behaviour grouped by chosen criteria, aligned to an organisation |
| Business Service | Encapsulates a unique element of business behaviour |
| Capability Architecture / Capability Increment | Architecture of abilities; a discrete portion delivering specific value |
| Baseline | A formally agreed specification changed only through formal change control (not simply "as-is") |
| Gap | Statement of difference between two states (baseline vs target) |
| Roadmap | Abstracted plan for change across disciplines over years |
| Transition Architecture | One architectural state at a significant point in time between baseline and target |
| Work Package | Set of actions for one or more business objectives; part of, or a whole, project or programme |
| Segment / Strategic Architecture | Detailed description of an area for programme/portfolio use / summary executive view for direction setting |
| Architecture Landscape | Architectural representation of assets in use or planned at points in time |



---
<!-- reference: references/adm-overview.md -->

# ADM overview (distilled; cite as C220 Part 1)

Contents: 1 What the ADM is · 2 Phase map · 3 Iteration & scoping · 4 Alternatives & integration · 5 Document status · 6 Where to go next

## 1 What the ADM is
- The ADM is the standard's core method for building an Enterprise Architecture and looking after it across its whole life (C220 Part 1 §1.1).
- It draws on the Enterprise Continuum / Architecture Repository so architects reuse existing assets rather than start from zero; the first cycle is hardest because reusable assets are scarce, later cycles get easier (C220 Part 1 §1.1.1).
- It is a generic method meant to be tailored, not applied as a fixed recipe (C220 Part 1 §1.2.1, §1.3).

## 2 Phase map
| Phase | Chapter | Purpose in one line |
|---|---|---|
| Preliminary | §2 | Decide and establish the Architecture Capability: org model, governance, principles, tailored framework, tools |
| A Architecture Vision | §3 | High-level aspirational vision; secure an approved Statement of Architecture Work |
| B Business Architecture | §4 | Target Business Architecture; gaps; candidate roadmap components |
| C Information Systems (Data §6, Application §7) | §5–7 | Target Data and Application Architectures, either order |
| D Technology Architecture | §8 | Target Technology Architecture |
| E Opportunities & Solutions | §9 | First complete Architecture Roadmap; work packages; Transition Architectures; SBBs |
| F Migration Planning | §10 | Finalise roadmap and Implementation and Migration Plan; value, cost, priority |
| G Implementation Governance | §11 | Conformance of implementation projects to the Target Architecture |
| H Architecture Change Management | §12 | Keep the architecture, governance and capability fit over time |
| Requirements Management | §13 | Continuous: manage requirements across all phases |
Requirements Management sits at the centre and runs continuously (C220 Part 1 §1.2.2).

## 3 Iteration and scoping
- Iteration happens across the whole cycle, between phases, and within phases (C220 Part 1 §1.2.1).
- For each iteration, decide afresh: breadth, level of detail, time period (incl. intermediate periods) and which assets to leverage; base this on available resources, competence and realistic value (C220 Part 1 §1.2.1).
- Four scoping dimensions: breadth, depth, time period, architecture domains (C220 Part 1 §1.5).
- A description missing a domain is not a complete Enterprise Architecture; the integration risk must be stated to management (C220 Part 1 §1.5.4).
- Depth should be consistent across the domains in scope and sufficient for purpose "and no more" (C220 Part 1 §1.5.2).
- Time: Target Architectures are evolutionary and stay relatively generic; Transition Architectures are incremental and should not move during implementation of the increment, which works best when it is short (typically under two years) (C220 Part 1 §1.5.3).
- Large enterprises often federate architectures and use publish-and-subscribe governance with compliance assessment and dispensation (C220 Part 1 §1.5.1).

## 4 Alternatives and integration
- Several Target Architectures usually satisfy vision, principles and requirements; surface alternatives and trade-offs, usually per domain, to expose hidden agendas (C220 Part 1 §1.6). Technique: C220 Part 2 (see adm-techniques.md).
- Integration of architectures is feasible only at the low end of the "integratability" spectrum today; standards governance remains necessary (C220 Part 1 §1.7).

## 5 Document status
- Work under development without formal review is "draft"; reviewed and approved is "approved", which does not mean frozen: changes still go through change control (C220 Part 1 §1.2.2).
- Manage output lifecycle with a version-numbering policy suited to the organisation and its tools (C220 Part 1 §1.2.2).

## 6 Sequence is not fixed
- Phase order depends on architecture maturity and on business principles. Example: where the case for architecture is not yet recognised, start with Vision then a detailed Business Architecture to build the case; where a packaged solution will be adopted and processes adapted, Business Architecture may complete after the IS or Technology Architecture (C220 Part 1 §1.3).
- The ADM can be adapted for agile delivery: see tailoring-and-agility.md (G20F, G210) and C220 Part 3 (see applying-the-adm.md).
- Do not claim ADM phases are waterfall. Say the sequence is a recommendation to tailor (C220 Part 1 §1.8).



---
<!-- reference: references/applying-the-adm.md -->

# Applying the ADM (distilled; cite as C220 Part 3 unless noted)

Contents: 1 Scope of Part 3 · 2 Iteration · 3 Engagement classes · 4 Baseline-first vs target-first · 5 Levels and the landscape · 6 Partitioning · 7 Tailoring, security, agile: where they actually live

## 1 Scope of Part 3
Part 3 covers architecture styles (§1.1), iteration (§2), applying the ADM across the Architecture Landscape (§3) and partitioning (§4). Security and agile are only mentioned as examples of specialisation; the substance is in G152 (security) and G20F/G210 (agile), see item 7.

## 2 Iteration (§2.1–2.2)
The ADM diagram can read as waterfall; the standard says iteration and levels are the two ideas that manage real complexity (§2.1). Three kinds of iteration:
1. Across cycles to build the Architecture Landscape: each cycle is bounded by a Request for Architecture Work; projects can run concurrently or one project can trigger another.
2. Within a cycle: phases run concurrently (B/C/D together), cycle in planned loops, or return to earlier phases with new information.
3. Of the Architecture Capability: re-run the Preliminary Phase when Phase A shows capability gaps or Phase H raises capability change requests.
Four named iteration cycles: Architecture Capability, Architecture Development, Transition Planning, Architecture Governance (§2.2, Table 2-3). Each has first and n-th iterations with different purposes (e.g. governance iteration 1 mobilises governance; later ones review change).
Iteration across cycles uses Phase F to launch more detailed projects, so higher-level architecture guides lower-level work (§2.5.1).
Place checkpoints according to stakeholder involvement: frequent informal ones for close stakeholders, less frequent formal ones otherwise (§2.5).
Factors deciding how to iterate: checkpoint formality, stakeholder involvement, number of teams, solution maturity and rework expected, risk attitude, class of engagement (§2.6).

## 3 Engagement classes (§2.3)
Identification of required change (support business strategy; landscape portfolio management; project portfolio management) · Definition of change (foundational vs bounded initiatives) · Implementation of change (governance of change implementation). Each class has typical iteration cycles and scope focus (Tables 2-1, 2-2).

## 4 Baseline-first vs target-first (§2.4)
- Baseline first suits a complex, poorly understood or disputed baseline (e.g. autonomous units): assess landscape to find problems.
- Target first suits an agreed high-level target: elaborate target in detail then map back to the baseline for change; if baseline is broadly understood this usually gives more value.
- Prioritise one state to keep focus even though both are considered informally.

## 5 Levels and the landscape (§3)
- Three levels: Strategic (executive direction), Segment (programme/portfolio roadmaps), Capability (capability increments) (§3.2).
- Architecture Continuum divides each level by abstraction and helps find commonality and cut redundancy (§3.2).
- Two strategies for multi-level work: iterate within one ADM cycle, or run a hierarchy of concurrent ADM cycles; real engagements blend them (§3.3).
- Landscape organising characteristics: breadth, depth, time, recency (§3.4). No definitive organising model exists; follow the operating model.

## 6 Partitioning (§4)
- Partitions simplify development and management, underpin governance, and differ from levels and from the Continuum (§4.1).
- Reasons: unit architectures conflict; teams need ownership of parts; reuse needs modular segments.
- Classification criteria: subject matter (breadth), time, maturity/volatility, depth (Tables 4-1, 4-2).
- Preliminary Phase steps: establish standing teams and boundaries, assign each partition to one owning team, define relationships (overlap, drill-down, compliance) between architectures (§4.2.1). Temporary teams sit under a standing team's governance.
- Integration risk: fragmentation; mitigate with content integration standards (a shared catalog such as a standard process list), governance of integration as a compliance condition, and cross-domain/cross-segment views (§4.3). Federation uses an integration framework for interoperability, migration and conformance.

## 7 Tailoring, security, agile: where they live
- Tailoring: C220 Part 1 §1.3 and Preliminary Phase step 5 (terminology, process, content tailoring) plus Part 3 §1.1 (styles adjust models, viewpoints and tools rather than rewriting the framework). Guide: G186, G217 (see tailoring-and-agility.md).
- Security: G152 (see risk-security-maturity.md). Do not attribute security method to Part 3.
- Agile: C220 Part 0 §3.17 names partitions, levels and iteration as the standard's responses; detailed method is in G20F and G210 (guidance only).



---
<!-- reference: references/deliverables-catalog.md -->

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



---
<!-- reference: references/chief-architect-governance.md -->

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



---
<!-- reference: references/governance-gates-and-checklists.md -->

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



---
<!-- reference: references/series-guides-index.md -->

# Series Guides index (v2): every guide held, in the Open Group's own grouping

Contents: 1 Status key and depth key · 2 Index by category · 3 Not held or not in the 10th Edition set · 4 Corrections from v1 · 5 Supersession notes

Grouping follows the Open Group's TOGAF Series Guide navigation for the 10th Edition (26 guides including one marked superseded). The Project and uploads also hold G175 (historical). Summaries are my own paraphrase.

## 1 Keys
Status: core = consult by default for its topic; situational = consult when the situation fits; niche = narrow topic; superseded = do not cite; historical = pre-10th Edition material.
Depth of distillation in this skill: **full** (read end to end), **substantial** (main chapters read), **partial** (selected sections), **summary** (purpose and structure only). Say so when asked for detail beyond the depth.

## 2 Index by category
**General How-To**
| G# | Exact title | Summary | Phases | Consult when | Status | Depth | File |
|---|---|---|---|---|---|---|---|
| G186 | A Practitioners' Approach to Developing Enterprise Architecture Following the TOGAF ADM | Purpose-driven approach for strategy, portfolio, project and solution delivery; business-cycle alignment | All | Running an engagement for a given purpose | core | partial | tailoring-and-agility.md |
| G217 | Using the TOGAF Standard in the Digital Enterprise | Applying the standard across DPBoK contexts; technical debt; EA as a service | Prelim, all | Digital or startup contexts | situational | partial | tailoring-and-agility.md |
| G212 | Digital Technology Adoption: A Guide to Readiness Assessment and Roadmap Development | 15 readiness factors in three groups; four-step method; ADM alignment | Prelim, A | Readiness for digital adoption | situational | substantial | organization-and-readiness-guides.md |

**Establishing an EA Team**
| G184 | The TOGAF Leader's Guide to Establishing and Evolving an EA Capability | Purpose-led capability set-up; governance decision tree; success measures; sustaining | Prelim | Starting, reviving or governing an EA practice | core | substantial | capability-and-governance.md; chief-architect-governance.md |

**Agile Methods**
| G20F | Enabling Enterprise Agility | Levels, minimum viable architecture, transition architectures, delivery styles | All | Agile or product-oriented enterprise | situational | partial | tailoring-and-agility.md |
| G210 | Applying the TOGAF ADM using Agile Sprints | Four collaboration patterns; per-sprint adaptation of phases | A–H | Sprint-based delivery | situational | partial | tailoring-and-agility.md |

**Business Architecture**
| G211 | Business Capabilities, Version 2 | Capability definition, mapping, stratification, leveling, heat maps | Prelim, A, B | Capability map or assessment | core | full | business-architecture-set.md |
| G233 | Business Capability Planning | Capability instances in value streams; optimise, consolidate, create, retire | B, E, F | Capability-based planning | core | substantial | business-architecture-set.md |
| G18A | Business Models | Business models as strategy alignment; ADM use | A, B | Strategy and business model context | situational | substantial | business-architecture-set.md |
| G176 | Business Scenarios | Technique to validate and document the business problem and outcomes | Prelim, A, B | Vague requirements | situational | partial | business-architecture-set.md |
| G190 | Information Mapping | Information concepts and maps; distinct from data models | A, B, C | Information needs | core | full | business-architecture-set.md |
| G206 | Organization Mapping | Organization map: units, partners, relationships; vs organization chart | A, B | Organisational context, change impact | core | substantial | organization-and-readiness-guides.md |
| G178 | Value Streams | Value stream and stage definition, capability mapping, heat mapping | A, B | Outside-in view of value | core | full | business-architecture-set.md |

**Data/Information Architecture**
| G238 | Information Architecture: Business Intelligence & Analytics | BI & Analytics capability reference models and ADM specialisation | A–F | BI/analytics scope | niche | summary | information-and-reference-model-guides.md |
| G21B | Information Architecture: Customer Master Data Management (C-MDM) | C-MDM capability, ADM specialisation, functions reference model | A–F | Customer data programmes | niche | summary | information-and-reference-model-guides.md |
| G234 | Information Architecture: Metadata Management | Metadata management capability, reference models, ADM adaptation | A–F | Metadata or data documentation programmes | niche | summary | information-and-reference-model-guides.md |

**Sustainability**
| G242 | Environmentally Sustainable Information Systems | Systemic EA approach to reduce IS environmental impact; ADM specialisation | All | Sustainability objectives | niche | summary | information-and-reference-model-guides.md |

**Security Architecture**
| G152 | Integrating Risk and Security within a TOGAF Enterprise Architecture | Security as cross-cutting concern; ISM and ERM in the ADM | All | Security or risk questions | core | partial | risk-security-maturity.md |

**Reference Models & Method**
| G248 | An Approach to Selecting Building Blocks | Rapid, functional, robust change profiles; entity selection | A–E, H | Choosing building blocks | situational | partial | building-blocks-and-roles.md |
| G203 | Architecture Maturity Models | Maturity model concepts; US DoC example; CMMI | Prelim | Setting and tracking maturity | situational | full | project-and-maturity-guides.md |
| G188 | Architecture Project Management | PRINCE2 and PMBOK alongside the ADM; stages and controls | A–F | Planning and controlling architecture projects | situational | substantial | project-and-maturity-guides.md |
| G249 | Architecture Roles and Skills | Roles, skill categories, proficiency levels, Open CA | Prelim | Staffing, roles, skills, Chief Architect role | core | full | building-blocks-and-roles.md; roles-and-raci.md |
| G198 | Architecture Skills Framework | Older roles and skills tables | Prelim | **Do not cite** | superseded by G249 | not distilled | building-blocks-and-roles.md §6 |
| G21H | TOGAF Digital Business Reference Model (DBRM) | Digital business concepts and elements | A–D | Digital transformation reference | niche | summary | information-and-reference-model-guides.md |
| G21D | Government Reference Model (GRM) | Public-sector reference model template | A–D | Government Business Architecture | niche | summary | information-and-reference-model-guides.md |
| G21I | Microservices Architecture (MSA) | ADM guidance for MSA scope | All | Microservices scope | niche | summary | information-and-reference-model-guides.md |

**Historical (not in the 10th Edition set)**
| G175 | The TOGAF Technical Reference Model (TRM) | Taxonomy of platform services (September 2017; previously G164) | D | Legacy 9.x material only | historical | summary | information-and-reference-model-guides.md §6 |

## 3 Not held or not in the 10th Edition set
- Not held: Integrated Information Infrastructure Reference Model (III-RM, historical); Business Architecture Series Guide Set (bundle); older Business Capabilities (G189, superseded by G211); older Leader's Guide (superseded by G184); TOGAF 9.x guide sets, pocket guides, study guides and practice tests; Agile Enterprise Architect Playbook; Application Portfolio Consolidation guide.
- Cited in sources but absent from the current 10th Edition list: G174 (SOA), G193 (capability-based planning), G201 (BI and metadata combined, evidently replaced by G238 and G234), G112 (O-ESA). Give title only; no content.
- Other documents the guides cite and are not held: ArchiMate 3.2 Specification (C226), DPBoK Standard (C196), Open Agile Architecture (C208), World-Class Enterprise Architecture papers (W102, W160), TOGAF and SABSA Integration (W117). Say so if asked.

## 4 Corrections from v1
G201 split into G234 and G238; IDs confirmed for G21B, G21D, G21H, G21I, G242; G206, G203, G188, G212 now held and distilled.

## 5 Supersession notes
G176 supersedes G261; G178 and G18A supersede earlier versions; G188 supersedes white paper W16B; G206 supersedes the April 2020 version; G211 supersedes G189; G233 supersedes white paper W16C; G249 supersedes G198.
