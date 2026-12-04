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
