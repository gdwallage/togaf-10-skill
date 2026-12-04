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
