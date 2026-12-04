# Changelog

## v4
- Portability: SKILL.md uses no product or tool names and gains section 11 (environment and portability); branding, pptx and xlsx skills are optional with fallbacks.
- Added README.md (full guide to capabilities, limits, rules, install per platform), AGENTS.md, scripts/render_docx_portable.py (Python + pandoc Word output) and scripts/make_bundle.py (single-file bundles in dist/).
- AUGMENT.md and LICENSE-NOTE.md made platform-neutral; validate_skill.py checks for platform-specific names.

## v3
- Added Word versions of all 22 templates (`assets/templates/docx/`) and their structured content files (`assets/templates/source/`).
- Templates use official TOGAF deliverable titles and section headings; typos corrected ("Governance Organize Structure"; "Request For Architecture Work"); prose in UK English with official TOGAF terms kept as published.
- Word files carry a pre-filled contents field and ask Word to update all fields on opening.
- Licensing wording rewritten for licensed use (LICENSE-NOTE.md, SKILL.md section 3, AUGMENT.md); manifest.md rewritten; workflow C now builds from the branded content files.

## v2
- Added Chief Architect governance mode: chief-architect-governance.md, governance-gates-and-checklists.md, roles-and-raci.md.
- Added authoring mode playbooks: authoring-playbook-deliverables.md (21 deliverables), authoring-playbook-artifacts.md (all Part 4 catalogs, matrices, diagrams).
- Added guide coverage: project-and-maturity-guides.md (G188, G203), organization-and-readiness-guides.md (G206, G212), information-and-reference-model-guides.md (G234, G238, G21B, G242, G21D, G21H, G21I, G175).
- Rewrote series-guides-index.md: 27 guides in the Open Group's grouping, with depth of distillation and corrected IDs.
- SKILL.md: two modes, workflows I (author artifact), J (govern), K (capability and roles), L (architecture projects).
- Added AUGMENT.md and scripts/ for offline augmentation and validation.
- Updated G249 coverage (KPIs, Open CA, skills statistics) and removed "missing guide" notes for G188, G203, G206, G212.

## v1
Initial build: C220 Parts 0-5, phases, techniques, deliverables catalog, templates, 14 guides, 16 evals.
