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
