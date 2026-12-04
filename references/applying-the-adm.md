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
