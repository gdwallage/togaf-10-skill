# TOGAF 10 skill (single-file bundle: full)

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
<!-- reference: references/adm-techniques.md -->

# ADM techniques (distilled; cite as C220 Part 2)

Contents: 1 Architecture Principles · 2 Stakeholder management · 3 Patterns · 4 Gap analysis · 5 Interoperability requirements · 6 Business transformation readiness · 7 Risk management · 8 Alternatives and trade-offs · 9 Migration planning and capability-based planning (where they actually live)

## 1 Architecture Principles (C220 Part 2 §2)
- Definition and hierarchy: Enterprise Principles overarch; Architecture Principles relate to architecture work, are informed and constrained by enterprise principles, and each should trace to business objectives and drivers (§2.1–2.2).
- Format: name, statement, rationale, implications. Names and statements should avoid naming technology platforms and ambiguous words (e.g. support, open, consider); rationale gives business benefit and relations to other principles; implications give the "how does this affect me" for business and IT (§2.3).
- Development: written by enterprise architects with key stakeholders and approved by the Architecture Board; influenced by mission and plans, strategic initiatives, external constraints, current systems and emerging trends (§2.4).
- Quality criteria: understandable, robust, complete, consistent, stable; few in number, future-oriented, championed by senior management (§2.4.1).
- Use: framework for decisions, evaluation criteria for solutions, drivers of functional requirements, compliance assessment input, backstop for dispensations. Principles are applied as a set and sometimes compete; document which wins and why (§2.5).
- The standard supplies an example set of 21: Business (9: primacy of principles, maximise benefit, information management is everybody's business, business continuity, common use applications, service orientation, compliance with law, IT responsibility, protection of IP), Data (6: data is an asset, shared, accessible, trustee, common vocabulary, data security), Application (2: technology independence, ease of use), Technology (4: requirements-based change, responsive change management, control technical diversity, interoperability) (§2.6). Treat them as examples to adapt, not requirements.
- Template: Architecture Principles deliverable (see deliverables-catalog.md).

## 2 Stakeholder management (C220 Part 2 §3)
- Purpose: identify powerful stakeholders early, win resources and support, anticipate reactions, surface conflicting objectives (§3.1).
- Start in Phase A and refresh through every phase as new stakeholders appear (§3.2).
- Steps: (1) identify stakeholders, including informal influencers and the "invisible team"; ask who gains, who loses, who decides, who controls resources; (2) classify positions: ability to disrupt, current vs required understanding and commitment, required support; (3) decide the approach using a power/interest grid; (4) tailor engagement deliverables, i.e. choose catalogs, matrices and diagrams each group must validate (§3.3).
- Key terms: concern, stakeholder, view, viewpoint. Outputs feed the Communications Plan and Statement of Architecture Work.

## 3 Architecture patterns (C220 Part 2 §4)
Patterns put building blocks into context: a reusable solution to a problem, including when, why and trade-offs. No single pattern format is standard; patterns link to the Architecture Continuum, views and business scenarios (§4.1).

## 4 Gap analysis (C220 Part 2 §5)
- Use: validate an architecture by exposing items deliberately omitted, accidentally omitted or not yet defined; stakeholder concerns not yet addressed are the most critical gap source (§5, §5.1).
- Method: matrix with Baseline ABBs on one axis and Target ABBs on the other, plus a "New" row and an "Eliminated" column; mark "Included" where a block persists; each Eliminated item is either correctly removed or an accidental omission to reinstate; each New item is a gap to build or buy (§5.2).
- Gap sources span business (people, process, tools, information, measurement, financial, facilities), data (currency, location, availability, creation, consumption, relationships), applications and technology (§5.1).

## 5 Interoperability requirements (C220 Part 2 §6)
- Define interoperability consistently for the enterprise and extended enterprise; categories business, information, technical (§6.1–6.2).
- Tie it to the enterprise operating model, i.e. the needed level of process integration and standardisation (§6.3).
- Refine with degrees: the standard cites four (unstructured exchange, structured exchange, seamless data sharing with sub-levels 3A–3D, seamless information sharing) and notes the matrix of needed degrees may be asymmetric (§6.4–6.5).
- Reconcile requirements with solutions in Phase E (§6.6; C220 Part 1 §9.3.5).

## 6 Business transformation readiness (C220 Part 2 §7)
- Use in Phase A (and revisit in E/F): determine factors, present them against maturity models, assess them, assess risks and improvement actions, and feed actions into the Implementation and Migration Plan (§7.1).
- Readiness factors named: vision; desire, willingness and resolve; need; business case; funding; sponsorship and leadership; governance; accountability; workable approach and execution model; IT capacity to execute; enterprise capacity to execute; ability to implement and operate (§7.2).
- Assess each factor with a current, target and intermediate maturity, plus rating by urgency, readiness status (low/fair/high) and difficulty to fix (§7.3–7.4). Results are recorded in the Capability Assessment.

## 7 Risk management (C220 Part 2 §8)
- Two levels: initial and residual risk; governance accepts risk, the architect identifies and mitigates (§8.1).
- Process: classify (e.g. time, cost, scope, or by domain) → identify (readiness and maturity assessments generate risks) → initial assessment by effect (catastrophic, critical, marginal, negligible) and frequency (frequent, likely, occasional, seldom, unlikely) combined into extremely high / high / moderate / low → mitigate → residual assessment → monitor in Phase G (§8.2–8.7).
- Check that mitigation truly lowers corporate impact rather than moving the risk to another equally severe cell (§8.6).
- Security-specific depth: see risk-security-maturity.md (G152).

## 8 Architecture alternatives and trade-offs (C220 Part 2 §9)
- Three parts: choose criteria (from vision, principles, requirements, stakeholder concerns); identify alternatives (overview criteria, describe, estimate gaps, assess landscape impacts); choose or combine, assemble, resolve landscape impacts, stakeholder review for decision and funding (§9.2).
- Typical alternative types: flexibility, time and cost incl. transition plateaus, benefit horizon, adherence to styles, delivery method (reuse/build/buy), minimal capability disruption, minimised risk (§9.2.1).
- Do the analysis in just enough detail to choose (§9.2.3). Works in any phase at any level.

## 9 Migration planning and capability-based planning: where they are
- C220 Part 2 (10th edition) has no standalone chapters on these. Migration planning is in C220 Part 1 Phases E and F (see phase-e and phase-f files); capability-based planning is covered by G233 (see business-architecture-set.md) and G193 is cited elsewhere but not in our Project. Say so rather than inventing Part 2 content.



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
<!-- reference: references/authoring-playbook-artifacts.md -->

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



---
<!-- reference: references/authoring-playbook-deliverables.md -->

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



---
<!-- reference: references/building-blocks-and-roles.md -->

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



---
<!-- reference: references/business-architecture-set.md -->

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



---
<!-- reference: references/capability-and-governance.md -->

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
<!-- reference: references/content-framework.md -->

# Content framework, metamodel, artifacts, building blocks, continuum, repository (distilled; cite as C220 Part 4)

Contents: 1 Content Framework and ADM · 2 Metamodel · 3 Building blocks, catalogs, matrices, diagrams · 4 Views and viewpoints · 5 Artifacts by ADM phase · 6 Building block specification · 7 Enterprise Continuum · 8 Architecture Repository

## 1 Content Framework and the ADM (C220 Part 4 §1.2–1.3)
- The Content Framework structures the Architecture Description, work products and models. The ADM says what to do; the Content Framework says what the architecture should look like when done (§1.3).
- Aims: detailed model of work products, consistent ADM outputs, a checklist of possible outputs, fewer gaps, mandated terminology (§1.2.4). Choose a content framework (TOGAF, Zachman, DoDAF, NAF...) and adapt it; choosing one matters more than which.
- Organised by ADM phase groups: principles/vision/motivation/requirements; business; information systems; technology; realisation/transformation; change management (§1.2.4).

## 2 Enterprise Metamodel (C220 Part 4 §2)
- A starter set of entity types and relationships to adapt into an Organization-Specific Metamodel in the Preliminary Phase; drop irrelevant entities, add new ones (§2.2). Supports consistency, completeness and traceability (§2.2.1).
- Entities named in the standard include: Actor, Application Service, Assumption, Business Capability, Business Information, Business Service, Capability, Constraint, Contract, Control, Course of Action, Data Entity, Driver, Event, Function, Gap, Goal, Location, Logical/Physical Application, Data and Technology components, Measure, Objective, Organization Unit, Principle, Process, Product, Requirement, Role, Service Quality, Technology Service, Value Stream, Work Package (Table 2-1; not an exhaustive reprint).
- Capability relationships worth knowing: a Business Capability uses Business Information, is influenced by Courses of Action, is delivered by Functions, is used by Organization Units, is operationalised by Processes, and enables Value Streams (§2.6).

## 3 Building blocks, catalogs, matrices, diagrams (C220 Part 4 §3.6.1)
- Building blocks are metamodel entities carrying metadata. Catalogs list building blocks of a type for reference or governance. Matrices show relationships (list-like, e.g. CRUD). Diagrams are graphical renderings; the same diagram can be produced several times in styles suited to different stakeholders.
- Most stakeholders do not need the metamodel; give them targeted catalogs, matrices and diagrams. Ad hoc queries of a tool-backed repository can generate these.

## 4 Views and viewpoints (C220 Part 4 §3)
Viewpoints define the perspective and conventions; views are what stakeholders see, created to address their concerns. Create views by choosing from a viewpoint library or defining new ones (§3.2). The standard stresses a common language and interoperable tools (§3.4.3). Use C220 Part 2 §3 (see adm-techniques.md) to decide which stakeholders need which views.

## 5 Artifacts by ADM phase (C220 Part 4 §3.6.2–3.6.10)
Recommended, not mandatory; select per tailored framework.
- **Preliminary**: Principles catalog.
- **A Vision**: Stakeholder catalog; Value Chain diagram; Solution Concept diagram; Business Model diagram; Business Capability map; Value Stream map. (Stakeholder catalog uses informal methods and no metamodel entities, partly because stakeholder data is sensitive.)
- **B Business**: catalogs: Organization/Actor; Driver/Goal/Objective; Role; Business Service/Function; Location; Process/Event/Control/Product; Contract/Measure; Business Capabilities; Value Stream; Value Stream Stages; Business Glossary. Matrices: Business Interaction; Actor/Role; Value Stream/Capability; Strategy/Capability; Capability/Organization. Diagrams: Business Footprint; Business Service/Information; Functional Decomposition; Product Lifecycle; Goal/Objective/Business Service; Business Use-Case; Organization Decomposition; Process Flow; Business Event; Business Capability map; Value Stream map; Organization map; Information map.
- **C Data**: catalog Data Entity/Data Component; matrices Data Entity/Business Function, Application/Data; diagrams Conceptual Data, Logical Data, Data Dissemination, Data Security, Data Migration, Data Lifecycle.
- **C Application**: catalogs Application Portfolio, Interface; matrices Application/Organization, Role/Application, Application/Function, Application Interaction; diagrams Application Communication, Application and User Location, Application Use-Case, Enterprise Manageability, Process/Application Realization, Software Engineering, Application Migration, Software Distribution.
- **D Technology**: catalogs Technology Standards, Technology Portfolio; matrix Application/Technology; diagrams Environments and Locations, Platform Decomposition, Processing, Networked Computing/Hardware, Network and Communications.
- **E**: Project Context diagram; Benefits diagram; Implementation Factor catalog; Consolidated Gaps, Solutions, and Dependencies matrix; Architecture Definition Increments table.
- **F**: Transition Architecture State Evolution table; Business Value and Risk matrix.
- **Requirements Management**: Requirements catalog.
Definitions to quote exactly: Business Capability map = diagram of capabilities an enterprise needs, with sub-capabilities; Value Stream map = end-to-end value-adding activities for a customer/stakeholder; Organization map = relationships between primary entities, partners and stakeholders; Information map = information concepts and relationships, reflecting business vocabulary (§3.6.3, §3.6.4.26–29). The Value Stream map and Value Stream Stages catalog include the entities Business Capability and Value Stream.

## 6 Building block specification (C220 Part 4 §5)
- Generic traits: a package of functionality with a defined boundary, typed per the metamodel, ideally reusable, replaceable and well specified; boundary loosely coupled to implementation; interfaces published and reasonably stable; level of detail follows the architecture's objectives (§5.2.2).
- ABBs capture architecture requirements and guide SBB development; minimum specification: fundamental functionality and attributes (incl. security and manageability), interfaces, interoperability, dependent building blocks, mapping to business entities and policies (§5.2.3).
- SBBs are product- or vendor-aware, define implementation, fulfil business requirements; minimum specification: specific functionality, implemented interfaces, required SBBs, mapping to IT topology and operational policies, shared attributes (security, manageability, localisability, scalability), performance and configurability, design drivers and constraints, relationships to ABBs (§5.2.4).
- Design guidance: include only building blocks relevant to the problem; classify as reuse, develop or buy; use desired integration level to bind functions (legacy can be one large block) (§5.3.1). Definition grows mostly across Phases A–D, evolving ABBs into SBBs iteratively (§5.3.2). Selection approach: G248.

## 7 Enterprise Continuum (C220 Part 4 §6)
- Two parts: Architecture Continuum and Solutions Continuum, each running Foundation → Common Systems → Industry → Organization-Specific (§6.4). Used to find and reuse assets and place work between generic and specific (§6.2, §6.5).
- Levels of the landscape (Strategic, Segment, Capability) divide the landscape; the Continuum divides each level by abstraction (C220 Part 3 §3.2).

## 8 Architecture Repository (C220 Part 4 §7)
- Components: Architecture Metamodel, Architecture Capability, Architecture Landscape (strategic, segment, capability), Reference Library, Standards Library, Governance Repository, Architecture Requirements Repository, Solutions Landscape (§7.1–7.7). The wider Enterprise Repository holds development, operating-environment and configuration stores (§7.8).
- Standards Library: three classes (legal/regulatory, industry, organizational); lifecycle stages proposed → provisional → standard → phasing-out → retired; review periodically and assess landscape impact of status changes (§7.4.2–7.4.3).
- Governance Repository: decision log, compliance assessments, capability assessments, calendar, project portfolio, performance measurement (§7.5.2).
- Requirements Repository: strategic, segment and capability requirements; met requirements are archived for audit (§7.6.2).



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
<!-- reference: references/information-and-reference-model-guides.md -->

# Information architecture, sustainability and reference-model guides (G234, G238, G21B, G242, G21D, G21H, G21I, G175)

Contents: 1 When to use these · 2 Information Architecture series (G238, G234, G21B) · 3 Sustainability (G242) · 4 Reference models (G21H, G21D) · 5 Microservices (G21I) · 6 Historical: TRM (G175) · 7 Cross-cutting points

Depth: **summary level**. These guides were read for purpose, structure and main concepts; open the guide before giving detailed procedures from it. All content is guidance ("G### suggests"), not the standard. Quote exact titles only.

## 1 When to use these
Consult when the architecture scope is a data or BI capability (G238, G234, G21B), reducing the environmental impact of information systems (G242), digital business or public-sector reference models (G21H, G21D), or microservices (G21I). The TRM (G175) is historical.

## 2 Information Architecture series
Shared pattern across the three guides: an architecture capability definition, an ADM specialisation for the topic, guidance for the Architecture Vision and roadmap, reference models for business functions and application functions, written using ArchiMate notation; best practices generalised from project experience (G234 preface; G238 §1; G21B §1).
- **G238 Information Architecture: Business Intelligence & Analytics**: reference models for assessing and designing BI & Analytics capabilities (high-level model, business functions, application functions) and an ADM specialisation including reference roadmap steps for Phase F (G238 §2–3). Aims to speed delivery, train data architects, and give data professionals a common language (G238 §1).
- **G234 Information Architecture: Metadata Management**: framework for metadata management capability, with high-level reference model, business functions and application view; TOGAF adaptation, guidelines for a business and for information (G234 §3–4). Emphasises the benefits and effort of data documentation.
- **G21B Information Architecture: Customer Master Data Management (C-MDM)**: capability definition, ADM specialisation, guidelines for the Architecture Vision, architecture principles, reference roadmap steps, kernel customer data scope, detailed functions reference model, and integration of C-MDM systems (G21B §1–6).
- ADM hooks: Vision (capability scope, principles), B/C (functions and applications), E/F (roadmap steps). Pair with G190 (information concepts) and G211 (capabilities).

## 3 G242 Environmentally Sustainable Information Systems
- Proposes a systemic Enterprise Architecture approach to reduce the environmental impact of information systems and support the Paris Agreement goals; opens with ICT growth and emissions, metals, e-waste and water (G242 §1).
- Capabilities (§3): purpose of a digital sustainability capability, deploying a sustainable IS policy, culture, developing and rolling out, architecting and building, measuring impact, engaging customers/providers/partners, operating, and governing the transition.
- ADM specialisation by phase, Preliminary to Requirements Management (G242 §4); reference model with business function descriptions (G242 §5); integration methodologies and standardisation (G242 §6).
- Use: add sustainability principles to the Architecture Principles deliverable, measures to the Capability Assessment, and impact criteria to alternatives and trade-offs.

## 4 Reference models
- **G21H TOGAF Digital Business Reference Model (DBRM)**: context and scope for digital transformation; extensive key-concepts glossary (for example business ecosystem, customer journey, digital platform, digital product); DBRM elements in detail; digital architecture development; TOGAF adoption (G21H §1–6).
- **G21D Government Reference Model (GRM)**: a reference-model template to describe any public-sector business so architects can use common building blocks; organised by government areas including international affairs and trade, defence and security, general government and local services, young people and education, health and community wellbeing, justice and home affairs, financial, growth/housing/environment, policy/performance/population/innovation, shared services, transport and operations (G21D §1–12). Objective: standard template to support collaboration and the Business Architecture profession (G21D §1.1).
- Use: as a starting point for the Business Architecture catalogs and capability map in the relevant industry; adapt, do not adopt wholesale.

## 5 G21I Microservices Architecture (MSA)
- Guidance on using the TOGAF Standard to develop, manage and govern MSA, or architectures where MSA is in scope; MSA only, not SOA (G21I §1).
- Fourteen chapters: definition of MSA, enterprise architecture in a distributed world, using the framework for MSA, then each ADM phase from Preliminary to H, and a summary (G21I §2–14). Phase 5 covers maturity and readiness and governance for MSA.
- Use: when scope includes distributed service-based solutions; pair with G248 (building blocks), G20F/G210 (agile delivery), G152 (security).

## 6 G175 TOGAF Technical Reference Model (TRM): historical (September 2017)
- Defines the TOGAF TRM: motivations, concepts and role of the TRM, high-level breakdown, detailed platform service categories, application-platform taxonomy and detailed platform taxonomy (G175 §1–6). Previously published as G164.
- **Status**: from the TOGAF 9.2 era; it is not in the 10th Edition guide set. The Open Group marks it historical but applicable for compatibility. C220 mentions a TRM only as a gap-analysis example (C220 Part 2 §5.3). Label any use "historical, 9.x" and do not present it as part of the 10th Edition.

## 7 Cross-cutting points
The series guides share one contract: they supplement, never replace, C220 content. Use their reference models as inputs to catalogs and gap analysis, and record choices as "G### suggests". Missing detail: say "summary-level coverage; read the guide for procedure".



---
<!-- reference: references/organization-and-readiness-guides.md -->

# Organization mapping (G206) and digital technology adoption readiness (G212)

Contents: 1 G206 · 2 Building an organization map · 3 G206 in the ADM · 4 G212 · 5 G212 factors · 6 G212 steps and ADM alignment · 7 Using both

Guidance only. G206 supersedes the April 2020 version.

## 1 G206 Organization Mapping
- An organization map is one of the four core Business Architecture elements (with capability, value stream and information maps); it provides the organisational context: which units or third parties hold or use capabilities and take part in value streams (G206 §1).
- Definition: a blueprint showing the main organisational units, partners and stakeholder groups of the ecosystem and the working relationships, informal as well as formal, among them (G206 §2).
- Unit types and levels: level 0 enterprise (scope of the map), level 1 line of business, level 2 function or partner, level 3 collaborative team (G206 Table 2-1). The central entity denotes the scope of the map, not just the legal entity.
- Differs from an organization chart in scope (whole ecosystem vs internal), complexity (interactions, not reporting lines), explicitness (implicit relationships included) and lifecycle (changes with business model, not just restructuring), and in audience (analysts and architects vs management and HR) (G206 §3).
- Benefits: better understanding of impacted units, better strategic planning and investment analysis, context for deploying capabilities and solutions, communication and collaboration input, and change management support (G206 §4).

## 2 Building an organization map (G206 §5, summary)
Start with the scope entity and the organisation units directly beneath it; add partners and collaborative teams; relate units to business capabilities (many-to-many), which supports analysis of authority, investment, information flow and change management; keep the map independent of the information map and trace information to units through capabilities (G190 §4). Detailed artifacts that support it: business interaction matrix, role catalog, actor/role matrix (G206 §4).

## 3 G206 in the ADM
Phase A: identify impacted units for stakeholder analysis and the Communications Plan. Phase B: build the organization map and the capability/organization matrix. Phases E–F: use for roll-out and change impact. C220 describes the organization map as one of the Business Architecture techniques (C220 Part 1 §4.5.5; C220 Part 4 §3.6.4.28).

## 4 G212 Digital Technology Adoption: A Guide to Readiness Assessment and Roadmap Development
- Purpose: help business and technology leaders assess readiness to adopt digital technologies and build a roadmap; technology-neutral; focused on pre-adoption readiness, not post-adoption maturity (G212 §1).
- Enterprise Architects are expected to lead the assessment, administer the questionnaire, validate answers and align results to architecture development (G212 §1.2).
- Context chapters cover the problem statement, landscape, drivers and benefits of readiness (G212 §2–3).

## 5 G212 factors (Table 4-1)
- Foundational: vision; sponsorship and direction; IT capability; culture; scope and scale; business rationale; implementation approach.
- Impact: business model adaptability; skills and competence; technology maturity; ecosystem; governance and compliance.
- Sustaining: value realisation; policy and regulations; funding and resources.
Factors are interdependent; the guide supplies a dependency diagram and a short case for each (G212 §4).

## 6 G212 steps and ADM alignment
Four steps: select the adoption approach; perform the readiness assessment; identify factors needing management attention; address shortcomings and initiate adoption (G212 §5). Start the assessment at Phase A; revisit at the end of a cycle or at the next vision; Table 6-1 gives implications per ADM phase (G212 §6).

## 7 Using both
Chief Architect: use the readiness result in the Phase A gate and Capability Assessment (governance-gates-and-checklists.md §2). Practitioner: feed G212 ratings into the readiness section of the Capability Assessment (authoring-playbook-deliverables.md entry 10); feed G206 into the Communications Plan (entry 12). Complements C220 Part 2 §7 readiness technique (adm-techniques.md §6).



---
<!-- reference: references/phase-a-architecture-vision.md -->

# Phase A: Architecture Vision (C220 Part 1 §3)

## Objectives (§3.1)
- Set out, at a high level, the aspirational picture of what capabilities and business value the architecture should bring.
- Obtain approval of a Statement of Architecture Work for the programme of work to develop and deploy it.

## Inputs (§3.2)
Architecture reference materials; Request for Architecture Work; business principles-goals-drivers; Organizational Model for EA; Tailored Architecture Framework; populated Architecture Repository.

## Steps (§3.3)
1. Establish the architecture project: treat each ADM cycle normally as a project within the enterprise's project framework (§3.3.1).
2. Identify stakeholders, concerns and business requirements; the main product is a stakeholder map that also seeds the Communications Plan and roles in the Statement of Architecture Work (§3.3.2).
3. Confirm and elaborate business goals, drivers and constraints (§3.3.3).
4. Evaluate capabilities: the enterprise's capability to build/consume the architecture, and baseline vs target business capability; detailed capability-gap work belongs in Phase B; results go in a Capability Assessment (§3.3.4).
5. Assess readiness for business transformation (readiness factors in Part 2); add to the Capability Assessment (§3.3.5).
6. Define scope: breadth, detail, partitioning, domains, time period, assets to leverage (§3.3.6).
7. Confirm and elaborate Architecture Principles including business principles (§3.3.7).
8. Develop the Architecture Vision: high-level baseline and target views; a simple solution concept diagram is common; business scenarios are a useful technique (G176) (§3.3.8).
9. Define target value propositions and KPIs; build the business case (§3.3.9).
10. Identify business transformation risks and mitigations: initial vs residual risk levels (§3.3.10).
11. Develop the Statement of Architecture Work, incl. resources, roadmap, performance metrics and Communications Plan; secure sponsor approval (§3.3.11).

## Outputs (§3.4)
Approved Statement of Architecture Work; refined business principles/goals/drivers; Architecture Principles; Capability Assessment; Tailored Architecture Framework (engagement level); Architecture Vision (problem description, objective, summary views, optional business scenario, refined stakeholder requirements); draft Architecture Definition Document; Communications Plan; Repository content.
Multiple business scenarios may feed one Architecture Vision (§3.4 note).

## Watch-outs
- Architecture Vision vs Statement of Architecture Work are different deliverables: the Vision describes the target and value; the Statement is the agreed work contract (scope, plan, roles, metrics).
- Gaps in the Architecture Capability itself loop back to the Preliminary Phase (§3.3.4).
- Business Architecture detail is Phase B's job; Phase A stays at high level.
Related: business-architecture-set.md for capability/value stream use at vision level.



---
<!-- reference: references/phase-b-business-architecture.md -->

# Phase B: Business Architecture (C220 Part 1 §4)

## Objectives (§4.1)
- Develop the Target Business Architecture: how the enterprise must operate to meet business goals and the strategic drivers in the Architecture Vision.
- Identify candidate Architecture Roadmap components from baseline-to-target gaps.

## Inputs (§4.2)
Architecture reference materials; Request for Architecture Work; business principles-goals-drivers; Capability Assessment; Communications Plan; Organizational Model for EA; Tailored Architecture Framework; approved Statement of Architecture Work; Architecture Principles; Enterprise Continuum and Architecture Repository (reusable building blocks, reference models, standards); Architecture Vision; draft Architecture Definition Document.

## Steps (§4.3)
1. Select reference models, viewpoints and tools: overall modelling process; required catalogs, matrices, diagrams; kinds of requirement to collect (§4.3.1).
2. Develop the Baseline Business Architecture description, only as far as needed to support the target (§4.3.2).
3. Develop the Target Business Architecture description; consider alternatives with the Architecture Alternatives and Trade-offs technique (§4.3.3).
4. Perform gap analysis: check model consistency, validate against principles/objectives/constraints, test completeness against requirements, identify baseline-target gaps (§4.3.4).
5. Define candidate roadmap components (initial business roadmap) (§4.3.5).
6. Resolve impacts across the Architecture Landscape (§4.3.6).
7. Conduct formal stakeholder review (§4.3.7).
8. Finalise the Business Architecture: standards for building blocks, document each, cross-check against goals, requirements traceability, repository mapping (§4.3.8).
9. Create/update the Architecture Definition Document (§4.3.9).
Decide whether baseline or target is developed first for the situation (§4.3).

## Outputs (§4.4)
Refined Phase A deliverables; draft Architecture Definition Document with Baseline and Target Business Architecture, covering organisation structure, goals/objectives, functions, **business capabilities**, business services, products, processes, roles, business data model, and an organisation/function-to-capability matrix; views for the chosen viewpoints; draft Architecture Requirements Specification (gap results, technical requirements, updated business requirements); Business Architecture components of the Architecture Roadmap.

## Business Architecture techniques (§4.5.3–4.5.6)
- **Capabilities**: a capability map is a self-contained view independent of organisation, process and systems; map capabilities to organisation units, value streams, systems and strategic plans; use heat maps (maturity, effectiveness, performance, cost/value) for gap analysis tied to business need (§4.5.3; G211).
- **Value streams**: give context for *why* capabilities are needed; map stream stages to capabilities, then do capability gap analysis for a given stakeholder's value (§4.5.4; G178).
- **Organization map**: shows units, partners and stakeholder groups and their working relationships, unlike a hierarchy chart (§4.5.5; G206 is cited by the standard but is not in our Project).
- **Information maps**: begin with the business elements that matter, group them into information domains, relate domains, then build information-to-capability matrices before any data detail (§4.5.6; G190).
See business-architecture-set.md.



---
<!-- reference: references/phase-c-information-systems.md -->

# Phase C: Information Systems Architectures (C220 Part 1 §5–7)

Phase C combines Data Architecture (§6) and Application Architecture (§7), in either order; the standard notes both a data-driven and an application-driven school (§5.2).

## Objectives
- Overall: Target IS Architectures that enable the Business Architecture and Vision; candidate roadmap components from Data and Application gaps (§5.1).
- Data (§6.1): Target Data Architecture + roadmap components. Application (§7.1): Target Application Architecture + roadmap components.

## Inputs
- Data (§6.2): Tailored Architecture Framework; data principles if existing; Statement of Architecture Work; Architecture Vision; Repository (esp. current data definitions); draft ADD and ARS (incl. Business gap results); Business Architecture roadmap components.
- Application (§7.2): same pattern with application principles; gap results from Business and Data (if available); Business and Data roadmap components.

## Steps (both sub-phases follow the same nine-step pattern)
1 select reference models, viewpoints, tools · 2 baseline description · 3 target description · 4 gap analysis · 5 candidate roadmap components · 6 resolve impacts across the Architecture Landscape · 7 formal stakeholder review · 8 finalise · 9 create/update the Architecture Definition Document (§6.3, §7.3).

## Outputs
- Data (§6.4): validated/new data principles; Baseline and Target Data Architecture incl. business data model, logical data model, data management process models, Data Entity/Business Function matrix; draft ARS with data interoperability requirements and constraints on Technology Architecture; Data components of the roadmap.
- Application (§7.4): validated/new application principles; Baseline and Target Application Architecture; ARS items incl. applications interoperability requirements and constraints on Technology Architecture; Application components of the roadmap.

## Notes
- Data approach also covers data management, migration and governance considerations (§6.5.2).
- Information concept (business meaning, per G190 information mapping) differs from a data model (logical/physical structure): keep them distinct.
- Our Project also holds a template file "Architecture Deliverables Phases C and D" (artifact summary); it is not a Part 4 deliverable.



---
<!-- reference: references/phase-d-technology-architecture.md -->

# Phase D: Technology Architecture (C220 Part 1 §8)

## Objectives (§8.1)
- Develop the Target Technology Architecture so business, data and application building blocks are delivered through technology components and services.
- Identify candidate roadmap components from baseline-target technology gaps.

## Inputs (§8.2)
Tailored Architecture Framework; technology principles if existing; Statement of Architecture Work; Architecture Vision; Repository (reusable building blocks, reference models, standards); draft ADD and ARS (gap results from B, C); roadmap components from Business, Data and Application Architectures.

## Steps (§8.3)
Same nine-step pattern as Phases B and C: select models/viewpoints/tools; baseline; target; gap analysis; candidate roadmap components; resolve impacts across the landscape; formal stakeholder review; finalise; create/update the ADD.

## Outputs (§8.4)
Validated/new technology principles; Baseline and Target Technology Architecture including technology components and their relation to information systems, platforms and their decomposition ("stacks"), environments and locations, expected processing load and distribution, physical network communications, hardware and network specifications; views; draft ARS with technology requirements; Technology components of the roadmap.

## Notes
Phase D must use constraints passed down from Phase B and C. Selection of building blocks is helped by G248 (see building-blocks-and-roles.md); risk and security aspects by G152 (see risk-security-maturity.md).



---
<!-- reference: references/phase-e-opportunities-solutions.md -->

# Phase E: Opportunities & Solutions (C220 Part 1 §9)

## Objectives (§9.1)
- Produce the first complete Architecture Roadmap from the gaps and candidate components of Phases B, C, D.
- Decide whether an incremental approach is needed and, if so, identify Transition Architectures that keep delivering business value.
- Define the overall Solution Building Blocks (SBBs) that realise the target, based on the ABBs.

## Inputs (§9.2)
Reference materials and product information; Request for Architecture Work; Capability Assessment; Communications Plan; planning methodologies; Organizational Model for EA; governance models (business planning, EA, portfolio/programme/project, system development, operations); Tailored Framework; Statement of Architecture Work; Architecture Vision; Repository; draft ADD; draft ARS (requirements, gap results from all domains, IT service management requirements); Change Requests; candidate roadmap components from B, C, D.

## Steps (§9.3)
1. Determine/confirm key corporate change attributes; create the Implementation Factor catalog (§9.3.1).
2. Determine business constraints for implementation (§9.3.2).
3. Review and consolidate gap analysis from B–D into the Consolidated Gaps, Solutions, and Dependencies matrix (§9.3.3).
4. Review consolidated requirements across related business functions, looking for shared solutions (§9.3.4).
5. Consolidate and reconcile interoperability requirements: either add a translating building block or change a building block's specification (§9.3.5).
6. Refine and validate dependencies (basis for sequencing and most migration planning) (§9.3.6).
7. Confirm readiness and risk for business transformation, reusing the Phase A assessment (§9.3.7).
8. Formulate the Implementation and Migration Strategy: overall approach greenfield / revolutionary / evolutionary, then a delivery approach such as quick wins, achievable targets or the value chain method (§9.3.8).
9. Identify and group major work packages; mark each solution as new build, buy, or enhance; classify current systems as mainstream / contain / replace; group into portfolios and projects (§9.3.9).
10. Identify Transition Architectures where an incremental path is needed; each should deliver measurable value; defer the hardest items unless there is a reason not to (§9.3.10).
11. Create the Architecture Roadmap (draft) and Implementation and Migration Plan (draft); update Vision, ADD, ARS (§9.3.11).

## Outputs (§9.4)
Updated Architecture Vision (incl. interoperability types/degrees) and Statement of Architecture Work; draft ADD with Baseline/Target for all four domains plus Transition Architectures; draft ARS with the Consolidated Gaps, Solutions, and Dependencies Assessment; Business and IT Capability Assessments; Architecture Roadmap (work package portfolio, Transition Architectures, implementation recommendations incl. SBBs); draft Implementation and Migration Plan.

## Level-of-detail rule
Express the roadmap at about the same level of detail as the ADD from B–D; if much more detail is needed before implementation, the work likely moves to another level (see applying-the-adm.md) (§9.3.11).



---
<!-- reference: references/phase-f-migration-planning.md -->

# Phase F: Migration Planning (C220 Part 1 §10)

## Objectives (§10.1)
- Finalise the Architecture Roadmap and the Implementation and Migration Plan.
- Align that plan with how the enterprise manages its overall change portfolio.
- Make sure key stakeholders understand what each work package and Transition Architecture is worth and what it costs.

## Inputs (§10.2)
Largely those of Phase E plus the draft Architecture Roadmap, Capability Assessment and draft Implementation and Migration Plan.

## Steps (§10.3)
1. Confirm management framework interactions: coordinate with business planning, EA, project/portfolio management and operations management (§10.3.1).
2. Assign business value to each work package: performance and ROI criteria, critical success factors, measures of effectiveness, strategic fit; use the Business Value and Risk matrix (§10.3.2).
3. Estimate resources, timings and delivery vehicle; split capital vs run costs; look for offsets from decommissioning (§10.3.3).
4. Prioritise migration projects through cost/benefit and risk assessment; a project can rank high as an enabler even if its own benefit is small (§10.3.4).
5. Confirm the Architecture Roadmap and update the ADD; a Transition Architecture State Evolution table and Architecture Definition Increments table can be used (§10.3.5).
6. Complete the Implementation and Migration Plan; Transition Architectures act as portfolio milestones (§10.3.6).
7. Complete the cycle and document lessons learned; optionally produce an Implementation Governance Model (§10.3.7).

## Outputs (§10.4)
Approved Implementation and Migration Plan (strategy, project/portfolio breakdown, milestones, WBS, optional project charters); finalised ADD (incl. Transition Architectures), ARS and Architecture Roadmap; re-usable ABBs; Requests for Architecture Work for new iterations; Implementation Governance Model (if any); Change Requests for the Architecture Capability from lessons learned.



---
<!-- reference: references/phase-g-implementation-governance.md -->

# Phase G: Implementation Governance (C220 Part 1 §11)

## Objectives (§11.1)
- Ensure implementation projects conform to the Target Architecture.
- Run appropriate architecture governance for the solution and for implementation-driven Change Requests.

## Inputs (§11.2)
Reference materials; Request for Architecture Work; Capability Assessment; Organizational Model for EA; Tailored Framework; Statement of Architecture Work; Architecture Vision; Repository; Architecture Definition Document; Architecture Requirements Specification; Architecture Roadmap; Architecture Governance Framework and standard Architecture Contract (both C220 Part 5); Implementation Governance Model; Implementation and Migration Plan.

## Steps (§11.3)
1. Confirm scope and priorities for deployment with development management; review migration outputs; identify SBBs needed to fill solution-framework gaps (§11.3.1).
2. Identify deployment resources and skills; check development methods can feed back to architecture (§11.3.2).
3. Guide development of solution deployment: per-project impact analysis (scope, strategic requirements, change requests, conformance rules, timeline), sign the Architecture Contract with developing and sponsoring organisations, guide operating models (§11.3.3).
4. Perform Enterprise Architecture compliance reviews, incl. post-development reviews (§11.3.4).
5. Implement business and IT operations: service delivery, skills/training, communications; publish new baselines (§11.3.5).
6. Post-implementation review and close (§11.3.6).

## Outputs (§11.4)
Signed Architecture Contract; Compliance Assessments; Change Requests; architecture-compliant solutions deployed (system, populated repository, compliance recommendations and dispensations, service delivery and performance recommendations, SLAs, updated Vision and ADD, operating models, ABBs). The implemented system is actually a development output but is listed as an ADM output given its importance.

Compliance and contract detail: capability-and-governance.md.



---
<!-- reference: references/phase-h-change-management.md -->

# Phase H: Architecture Change Management (C220 Part 1 §12)

## Objectives (§12.1)
- Keep the architecture development cycle going; execute the Architecture Governance Framework; ensure the EA Capability meets current needs.

## Steps (§12.3)
1. Establish a value realisation process (§12.3.1).
2. Deploy monitoring tools: technology and business change, value tracking, capability maturity, asset management, quality of service, business continuity (§12.3.2).
3. Manage risks (§12.3.3).
4. Provide analysis for architecture change management: performance, SLA expectations, change-request assessment, EA gap analysis (§12.3.4).
5. Develop change requirements to meet performance targets (§12.3.5).
6. Manage the governance process: convene the Architecture Board for changes and dispensations (§12.3.6).
7. Activate the process to implement change: new Request for Architecture Work and investment request; update the repository (§12.3.7).

## Outputs (§12.4)
Architecture updates (maintenance changes); changes to framework and principles; new Request for Architecture Work (major changes); updated Statement of Architecture Work, Architecture Contract and Compliance Assessments.

## Approach points (§12.5)
- Governance must set criteria for whether a change merits an update or a new ADM cycle, and guard against "creeping elegance" by tying changes to business value.
- Monitor business growth/decline and capacity; the architecture may remain valid while the solutions no longer scale.
- A compliance report states whether a change complies; non-compliance may get an exemption with rationale.



---
<!-- reference: references/phase-preliminary.md -->

# Preliminary Phase (C220 Part 1 §2)

## Objectives (§2.1)
1. Determine the Architecture Capability the organisation wants: review context, scope affected organisations, identify intersecting frameworks/methods/processes, set a capability-maturity target.
2. Establish it: Organizational Model for EA, governance process and resources, tools, Architecture Principles.

## Inputs (§2.2)
- External: TOGAF Library, other frameworks if needed.
- Non-architectural: board/business/IT strategy, business principles-goals-drivers, major business frameworks (e.g. portfolio mgmt), governance and legal frameworks, existing architecture capability, partnership/contract agreements.
- Architectural: any existing Organizational Model for EA and any existing architecture framework (method, content, tools, principles, repository).

## Steps (§2.3)
1. Scope the impacted organisations: core, soft and extended enterprise units, communities, governance/legal/geography (§2.3.1).
2. Confirm governance and support frameworks; understand how architecture material is brought under governance and what repository characteristics are needed (§2.3.2).
3. Define and establish the EA team and organisation: capability and maturity assessment, gaps, roles, requests for change to existing programmes, constraints, sponsor/board agreement, budget (§2.3.3).
4. Identify and establish Architecture Principles (grounded in business principles) (§2.3.4).
5. Tailor the framework: terminology (consider an enterprise glossary), process (touch-points to portfolio, project lifecycle, operations handover, change/service management, procurement), content (§2.3.5).
6. Develop a tools and techniques strategy; the standard notes the trade-off between mandating one tool and matching tools to maturity (§2.3.6).

## Outputs (§2.4)
Organizational Model for EA; Tailored Architecture Framework; initial Architecture Repository; restated business principles/goals/drivers; Request for Architecture Work (optional); Architecture Governance Framework and Architecture of the EA Capability (both in C220 Part 5). Catalog/matrix/diagram outputs such as the Principles catalog may also appear.

## Approach notes (§2.5)
Context, enterprise scope, management frameworks and their relationships, and planning for a maturity evaluation are discussed. The depth of this phase follows the scope of the architecture effort.

## Related
Deliverables: Organizational Model for EA, Tailored Architecture Framework, Architecture Principles, Architecture Repository, Request for Architecture Work, Business Principles/Goals/Drivers (see deliverables-catalog.md). Governance detail: capability-and-governance.md.



---
<!-- reference: references/phase-requirements-management.md -->

# Requirements Management (C220 Part 1 §13)

## Objectives (§13.1)
Sustain the requirements process across all relevant phases, manage requirements identified in any cycle or phase, and make sure each phase has the relevant requirements when it runs.

## Inputs (§13.2)
Populated Architecture Repository; Organizational Model for EA; Tailored Framework; Statement of Architecture Work; Architecture Vision; requirements populating the Architecture Requirements Specification; Requirements Impact Assessment.

## Process (§13.3, ten steps)
1 identify requirements (e.g. from value streams, business scenarios, user experience, management information) · 2 baseline requirements with agreed priorities · 3 monitor the baseline · 4 identify new and changed requirements · 5 record priorities, manage conflicts, produce a Requirements Impact Assessment · 6 assess impact on current and previous phases, decide to implement or defer, issue the Assessment (version n+1) · 7 implement requirements arising from Phase H · 8 update the Requirements Repository with stakeholder views affected · 9 implement change in the current phase · 10 assess and revise gap analysis for past phases.
Gap requirement: something eliminated by accident (present in baseline, absent from target) that therefore needs a change to the Target Architecture (§13.3 step 10).

## Outputs (§13.4)
Requirements Impact Assessment (which phases to revisit; costs, timescales, business metrics) and, if needed, updated Architecture Requirements Specification. An enterprise may keep one Requirements Repository for everything including out-of-scope items (§1.2.2).

## Related
Tracing across phases (Workflow E): requirements enter in Phase A, are detailed per domain in the ARS, consolidated in Phase E, and change via Phase H.



---
<!-- reference: references/project-and-maturity-guides.md -->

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



---
<!-- reference: references/risk-security-maturity.md -->

# Risk, security and maturity (G152, G203, G212 and what the standard says)

Contents: 1 Standard's risk basis · 2 G152 summary · 3 G152 by ADM phase · 4 Maturity · 5 Missing guides

## 1 What the standard says (C220)
Risk in the standard is mainly architecture-project and transformation risk: initial vs residual risk, classification, assessment by effect and frequency, mitigation, monitoring in Phase G, risk acceptance by governance (C220 Part 2 §8; C220 Part 0 §3.18; C220 Part 1 §3.3.10, §12.3.3). A more rigorous quantitative approach is pointed to in the Open FAIR standards (C220 Part 0 §3.18). Details: adm-techniques.md.

## 2 G152 Integrating Risk and Security within a TOGAF Enterprise Architecture (guide suggests)
- Position: security is a cross-cutting concern that touches all four domains; integrate it early rather than bolting it on; security and enterprise architects need a common language (G152 §1, §4).
- Scope of risk is broader than the standard's architecture-project risk: it includes business, system, information, project, privacy, compliance and organisational change risk through Enterprise Risk Management (ERM), alongside Information Security Management (ISM) (G152 §1.2, §3).
- Not a controls checklist: controls are bundled into security services, each of which can be treated as an ABB; a Security Services Catalog describes building blocks that deliver protection and fills the logical layer of the SABSA framework developed in Phase C (G152 §1.3).
- Relates to ISO/IEC 27001, ISO 31000, national cybersecurity frameworks, COBIT, O-ESA, O-ISM3, Open FAIR and SABSA (G152 §2).
- Enterprise Security Architecture is business-driven, balances risk and opportunity, uses a systems-engineering lifecycle, and needs security measurement designed into Phases G and H (G152 §3).

## 3 G152 by ADM phase (G152 §5; only what was read is summarised)
- **Preliminary**: set security context: business drivers/objectives, security principles (a subset of the Architecture Principles deliverable), risk appetite, key risk areas and business impact analysis, security resource plan (§5.1).
- **B**: business-level trust, risk and controls, such as a Security Policy Architecture assigning ownership and accountability (§5.3).
- **C**: functional security services and classification; Security Services Catalog (§5.4).
- **D**: usually no separate artifacts; ensure the required controls are in the Technology Architecture; a security view may be requested by a security stakeholder (§5.5).
- **E**: evaluate security and risk when sequencing gaps; add security/risk value measures to work packages; security building blocks become SBBs (§5.6).
- **F**: secure the migration itself: risk mitigation plan, regression planning, security impact analysis (§5.7).
- **G**: security audit and testing against the Security Architecture; deviations must not create unacceptable risk (§5.8).
- **H**: no tangible artifacts; ERM and architecture governance keep the architecture aligned (§5.9).
- **Requirements Management**: continuous validation; the standard has no required requirements technique, SABSA offers one (§5.10).
- Also covers the Content Metamodel and ArchiMate use (§5.11–5.12). Phase A (§5.2) was not read in detail; read it before answering Phase A security questions.

## 4 Maturity (what the sources give)
- The Preliminary Phase sets a capability-maturity target and plans a maturity evaluation (C220 Part 1 §2.1, §2.5.7).
- Readiness factors are rated against maturity levels (current, target, intermediate) (C220 Part 2 §7.3–7.4).
- The Capability Assessment includes an architecture maturity assessment: governance, skills, repository breadth/depth/quality, standards and reference models, reuse (C220 Part 4 §4.2.10).
- Heat maps can show capability maturity as a stoplight against a target (G211 §5.1).
- Part 5 points to G203 Architecture Maturity Models for method (C220 Part 5 §2.2); see project-and-maturity-guides.md for its summary (US DoC six-level, nine-element example; CMMI).

## 5 Related guides now covered
G203 maturity models: project-and-maturity-guides.md. G212 digital readiness: organization-and-readiness-guides.md. Chief Architect oversight of risk and maturity: chief-architect-governance.md §6 and §8.



---
<!-- reference: references/roles-and-raci.md -->

# Roles, responsibilities and a suggested RACI

Contents: 1 Role definitions (G249) · 2 Other roles in the standard · 3 Suggested RACI for deliverables · 4 Using it

## 1 Role definitions (G249 §4; guidance)
- **Chief Architect**: strategic integrator across the landscape; accountable for landscape and governance; leads the other architects (G249 §4.1).
- **Enterprise Architect**: creates and leads significant change across the enterprise; roadmaps across segments; defines principles and policies; oversees governance of architectural change; leads Segment and Solution Architects (G249 §4.2).
- **Segment Architect (business and technical)**: responsible for the capabilities of one or more segments; shapes and governs systems and components; develops segment roadmaps; identifies segment policies and standards (G249 §4.3).
- **Solution Architect**: delivers new or changed capability; specifies systems and interoperability; places them in a roadmap of implementable Transition Architectures; risk-based governance of implementation (G249 §4.4).
- **Domain architects** (business, data, application, technology) appear as columns in the G249 skills matrix (G249 Table 5-2).
- Job, role and assignment are different things (G249 §4).
G198's older role list (Board members, Architecture Sponsor, Architecture Manager, programme managers, IT designer) is superseded; use G249.

## 2 Other roles named by the standard
Architecture Board and its chair/sponsor (C220 Part 5 §4); project leader, review coordinator and lead enterprise architect in compliance reviews (C220 Part 5 §6.4.2); sponsor as approver of the Statement of Architecture Work (C220 Part 1 §3.4); Architecture Capability Leader (G184 §3.1); project manager and executive in architecture projects (G188 §3.1).

## 3 Suggested RACI (my suggestion; C220 does not define one)
R = does the work, A = accountable, C = consulted, I = informed. CA = Chief Architect, EA = Enterprise Architect, SgA = Segment Architect, SoA = Solution Architect, Board = Architecture Board, Spon = sponsor.
| Deliverable | CA | EA | SgA | SoA | Board | Spon |
|---|---|---|---|---|---|---|
| Organizational Model for EA, Tailored Framework | A | R | C | C | C | I |
| Architecture Principles | A | R | C | C | A (approve) | C |
| Request for Architecture Work | I | C | C | I | I | A/R |
| Statement of Architecture Work | A | R | C | C | C | A (approve) |
| Architecture Vision | A | R | C | C | C | C |
| Capability Assessment | A | R | C | C | I | I |
| Communications Plan | A | R | C | C | I | I |
| Architecture Definition Document (domain content) | A | R | R | C | I | I |
| Architecture Requirements Specification | A | R | R | C | I | I |
| Architecture Building Blocks | I | C | R | C | I | I |
| Solution Building Blocks | I | I | C | R | I | I |
| Architecture Roadmap | A | R | R | C | C | C |
| Implementation and Migration Plan | A | R | C | C | I | A (approve) |
| Implementation Governance Model | A | R | C | R | C | I |
| Architecture Contract | A | C | C | R | C | A (sign) |
| Compliance Assessment | C | C | C | C | A | I |
| Change Request | I | R | R | R | A (decide) | I |
| Requirements Impact Assessment | A | R | R | C | I | I |
| Architecture Repository | A | R | R | R | I | I |
| Business Principles, Goals, Drivers | I | R | C | I | I | A |
Adjust to your operating model; where the chart conflicts with C220 (for example principle approval sits with the Board, C220 Part 2 §2.4), C220 wins.

## 4 Using it
Authoring mode: the "R" role follows authoring-playbook-deliverables.md. Governance mode: the "A" role follows chief-architect-governance.md. For skills needed per role, see building-blocks-and-roles.md.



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



---
<!-- reference: references/tailoring-and-agility.md -->

# Tailoring and agility guides (guidance only: G186, G20F, G210, G217)

Contents (§7 updated in v2): 1 What the standard says about tailoring · 2 G186 practitioner approach · 3 G20F enterprise agility · 4 G210 agile sprints · 5 G217 digital enterprise · 6 Choosing between them · 7 Missing: G188

All content here is "guide suggests". The normative base is C220 Part 1 §1.3 and §2.3.5 (tailoring), Part 3 (iteration, levels, partitioning) and Part 0 §3.17 (agility); see applying-the-adm.md.

## 1 What the standard says
Adapting the ADM is expected: review components for applicability and tailor terminology, process and content (C220 Part 1 §1.3, §2.3.5). The ADM may be adapted for agile delivery (C220 Part 1 §1.3). The ADM does not mandate order or waterfall (C220 Part 0 §3.4).

## 2 G186 A Practitioners' Approach to Developing Enterprise Architecture Following the TOGAF ADM
- Premise: use the same concepts as the standard, not necessarily the same technique, template or process; there is no single correct deliverable, model, view or technique; the right approach is specific to the purpose of the architecture initiative (G186 §1.1).
- Value arrives when architecture is used; align delivery to the enterprise's business cycle (budget planning, preparation, allocation, control) (G186 §1.1, §4).
- Four purposes with their own ADM plans: support strategy, portfolio, project, solution delivery, plus special cases (G186 Part 3; §5.2.4–5.2.7).
- Coordination across the EA landscape: what to expect from a well-run repository (landscape, reference library, standards library, architecture requirements, compliance assessments) and how ADM iteration works in practice, starting at Phase A, with essential outputs, and operating in the context of a superior architecture (G186 §5).
- Phase B–D approach and trade-off decisions are covered in G186 §6; walk-throughs for strategy, portfolio, project and solution delivery follow (G186 §7–10).
- Use for: "how do I actually run an architecture engagement for X purpose" and for scoping depth to the decision to be made. Phrase it "G186 suggests".

## 3 G20F Enabling Enterprise Agility
- Positions agility as broader than Agile software delivery: responsiveness, value-driven, experimentation, empowered teams, customer collaboration, continuous improvement (G20F §1.1).
- Levels of detail (Strategic, Segment, Capability) enable agility and must not be confused with the four domains; sprints most often deliver capability increments; strategic architecture must evolve as strategy does; feedback flows bottom-up and top-down (G20F §4.1).
- Transition Architectures relate to releases of business value and help manage risk (G20F §4.2). Phases need not run in sequence; segment and capability work can start as soon as the strategic architecture identifies them; teams use guardrails or runways (G20F §4.3).
- Minimum Viable Architecture and related definitions are in G20F §2; delivery styles: rapid (solution/iteration), agile (backlog/sprint), robust (project/stage or programme/project); agility is a balance, not just sprints (G20F §4.7).
- Section 5 covers agile product management techniques: establishing the capability, product development and architecture, delivery, artifacts, and ADM phases supporting product (G20F §5).

## 4 G210 Applying the TOGAF ADM using Agile Sprints
- Shows four collaboration patterns: EA development agility, solution collaboration, cross-development collaboration, cross-functional agility; it does not map a full sprint framework onto the ADM (G210 §1).
- Architecture is partitioned into minimum viable architectures (MVAs); slices cut across Phases B–E so agile teams get value; phases B–E need not be sequential (G210 §4.2).
- Phase A is evolutionary: confirm the vision quickly and let it evolve (G210 §4.1).
- Phases E and F are adapted per sprint: many steps (constraints, requirements review, interoperability, dependencies, readiness, strategy, work packages, transition architectures, backlog) are repeated each sprint, while framework interactions are settled before starting; Phase F's "lessons learned" is the retrospective (G210 §4.3).
- Phase G compliance becomes an ongoing, less formal process with early detection; Phase H change handling adapts accordingly (G210 §4.4–4.5).
- Other perspectives: purpose-based EA, sprints at different levels, sprint length, governance and sprints, demos and retrospectives (G210 §5).

## 5 G217 Using the TOGAF Standard in the Digital Enterprise
- Answers how EA and the TOGAF Standard enable a digital enterprise and when to apply which methods as the enterprise matures through the DPBoK emergence-model contexts (Individual/Founder, Team, Team of Teams, Enduring Enterprise) (G217 §1).
- Uses a "peek-ahead" approach and EA as a service; covers reactive and proactive management of technical debt, mature products and operational excellence, and terminology alignment between the two standards (G217 §1–3).
- Chapter 4 maps TOGAF principles, EA capabilities and services, artifacts and Series Guides to each context (G217 §4). Note it still cites G198; use G249 (see building-blocks-and-roles.md).
- Use for startups, product-centric or digital-transformation questions; the ADM is adapted to scale, culture and operation (G217 §1).

## 6 Choosing between them
Need a method for an engagement purpose → G186. Need sprint/backlog mechanics → G210. Need enterprise-level agility concepts (levels, MVA, delivery styles) → G20F. Small or growing digital organisation → G217. Always lead with the standard's tailoring sources and say these are options.

## 7 G188 Architecture Project Management
Now covered in project-and-maturity-guides.md. For engagement planning use it with C220 Part 1 Phase A step 1 (treat each cycle as a project in the enterprise's framework).
