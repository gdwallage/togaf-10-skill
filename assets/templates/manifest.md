# Template manifest

The Open Group's generic deliverable templates (version 2.0, July 2024), prepared under licence. Each template exists in three forms, all named by the slug in the first column:

- `<slug>.md`: the template text with obvious typos corrected and UK English prose (official TOGAF terms keep their published spelling: artifact, catalog, and the title "Organizational Model for Enterprise Architecture"). This is the source of truth.
- `source/<slug>.json`: the same content as a structured JSON content file read by `scripts/render_docx_portable.py` (`template: true`, `english: regional`). Copy it, set `template: false` and fill it in to produce a deliverable.
- `docx/<slug>.docx`: the blank unbranded Word template.

Deliverable titles and section headings use the official TOGAF wording and capitalisation. To render an unbranded Word file on any platform after editing a `.md` or `.json` file, run `python3 scripts/render_docx_portable.py <slug>.md --out <slug>.docx` (pass `--reference-doc house-style.docx` for custom styles).

| Slug | Official deliverable (C220 Part 4 §) | Produced in phase | Notes |
|---|---|---|---|
| architecture-building-blocks | Architecture Building Blocks (4.2.1) | B, C, D, F, H | |
| architecture-contract | Architecture Contract (4.2.2) | G | two contract forms |
| architecture-definition | Architecture Definition Document (4.2.3) | A–F | container for artifacts |
| architecture-principles | Architecture Principles (4.2.4) | Prelim, A–D | business, data, application and technology sets |
| architecture-repository | Architecture Repository (4.2.5) | Prelim, A–D | |
| architecture-requirements-specification | Architecture Requirements Specification (4.2.6) | B–F | companion to the ADD |
| architecture-roadmap | Architecture Roadmap (4.2.7) | B–F | |
| architecture-vision | Architecture Vision (4.2.8) | A, E | section 3 "Statement of Architecture" is not the Statement of Architecture Work |
| business-principles-goals-and-drivers | Business Principles, Goals, and Drivers (4.2.9) | Prelim, A, B | |
| capability-assessment | Capability Assessment (4.2.10) | A, E | business and IT parts |
| change-request | Change Request (4.2.11) | F, G, H | |
| communications-plan | Communications Plan (4.2.12) | A | |
| compliance-assessment | Compliance Assessment (4.2.13) | G | checklists |
| implementation-and-migration-plan | Implementation and Migration Plan (4.2.14) | E, F | |
| implementation-governance-model | Implementation Governance Model (4.2.15) | F | |
| organizational-model-for-enterprise-architecture | Organizational Model for Enterprise Architecture (4.2.16) | Prelim | official title keeps its published spelling |
| request-for-architecture-work | Request for Architecture Work (4.2.17) | Prelim, F, H | |
| requirements-impact-assessment | Requirements Impact Assessment (4.2.18) | Req Mgmt | |
| solution-building-blocks | Solution Building Blocks (4.2.19) | G | |
| statement-of-architecture-work | Statement of Architecture Work (4.2.20) | A (updated B–H) | |
| tailored-architecture-framework | Tailored Architecture Framework (4.2.21) | Prelim, A | |
| architecture-deliverables-phases-c-and-d | none (artifact summary, not a Part 4 deliverable) | C, D | |
