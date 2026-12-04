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
