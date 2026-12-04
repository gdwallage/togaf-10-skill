# TOGAF® 10 Enterprise Architecture Skill (v4)

> **Author & Owner:** Gary Wallage · **Licence:** Proprietary — All Rights Reserved ([`LICENSE`](LICENSE)). Viewing and evaluation only; licensed use by Gary Wallage only. Prepared under Gary Wallage's licence from The Open Group.

A practitioner-grade AI assistant skill for **The TOGAF® Standard, 10th Edition**. Built from **C220 Parts 0–5**, **26 TOGAF Series Guides** (plus the historical G175), and **22 deliverable templates** in Markdown, structured JSON, and unbranded Word (`.docx`) formats. Plain Markdown, JSON, and Python — portable across any AI platform or harness.

```mermaid
flowchart LR
    REQ["Architecture Request"] --> MODE{"Decide Mode\n& ADM Phase"}
    MODE -->|Governance| GOV["Chief Architect Mode\n9-Question Approval Test\nBoard Packs · Gates · Dispensations"]
    MODE -->|Authoring| AUTH["Authoring Mode\nPlaybooks · 22 Templates\nCatalogs · Matrices · Diagrams"]
    AUTH --> OUT["Deliverables\nMarkdown (.md)\nStructured JSON (.json)\nUnbranded Word (.docx)"]
    GOV --> OUT
```

## 1. Quick start
1. Put this folder where your assistant loads skills (section 7), or paste a bundle into its instructions.
2. Ask in plain words. Name the deliverable or decision and give scope, stakeholders and baseline/target.
   - "Write the Architecture Vision for [programme], sponsor X, scope Y."
   - "Review this Compliance Assessment."
   - "Prepare a Board pack for the next architecture review."
   - "Tailor the ADM for a six-month ServiceNow transformation."
3. Check the opening lines of the reply. It states the ADM phase(s), deliverable(s) and mode it understood.

## 2. Two modes
| Mode | Who it serves | Trigger words | Starts from |
|---|---|---|---|
| **Governance** | Chief Architect, Board members | "approve", "Board", "KPI", "dispensation" | references/chief-architect-governance.md |
| **Authoring** | Enterprise, segment, solution and domain architects | "write", "draft", "model", "map" | authoring playbooks, then the phase file and template |

If the mode is unclear the assistant asks one question, and only when the answer would change the output.

## 3. What it can do (workflows A–L)
- **A. Teach a concept** at beginner, practitioner or executive level.
- **B. Plan an engagement and tailor the ADM:** phases, iterations, deliverable set, governance hooks, risks.
- **C. Create a deliverable from a template:** all 22 templates are held as markdown, content JSON and unbranded Word files. The assistant populates every section, flags assumptions and open questions, and produces a Word file (section 6).
- **D. Review a deliverable** against the template, C220 Part 4 and the phase gate, with Critical/Major/Minor findings and a fix for each.
- **E. Trace artifacts and requirements,** producing a traceability table.
- **F/J. Govern as Chief Architect:** the nine-question approval test, Board packs, compliance reviews, dispensations, principles and standards decisions, capability reviews, phase gates.
- **G. Map to ArchiMate and tooling,** as suggestions only.
- **H. Business Architecture analysis:** capability map → value stream → heat map → information map → organisation map → gaps → candidate roadmap.
- **I. Author catalogs, matrices and diagrams,** starting from the stakeholder question.
- **K. Stand up or evolve an EA capability:** roles, RACI, maturity, roadmap.
- **L. Manage an architecture project** (Phases A–F plus Requirements Management).

## 4. What it can't or won't do
- **No TOGAF 9.x knowledge.** For 9.x terms it says they are not in the 10th Edition sources.
- **Won't invent mandates.** If the standard doesn't specify something (a maturity score, a required tool) it says so and offers a labelled guide option.
- **Never cites G198;** it uses G249. G175 (TRM) is labelled historical.
- **Guide depth is uneven.** Full: G211, G178, G190, G203, G249. Substantial: G184, G233, G18A, G206, G212, G188. Partial: G186, G217, G20F, G210, G176, G152, G248. Summary only: G238, G21B, G234, G242, G21H, G21D, G21I, G175. For summary-level guides it gives the high-level view and says the guide must be opened for procedure.
- **Guides not held:** G174, G193, G201, G112 (title only), the III-RM, 9.x study material, ArchiMate 3.2 (C226), DPBoK and others (references/series-guides-index.md §3).
- **Won't tell a Board to debate architecture content.** Under G184 §6.2 the Board owns process and a readiness recommendation; stakeholders own the architecture decisions.
- **Known C220 gaps:** Part 2 has no standalone migration-planning or capability-based-planning technique; Part 3 barely covers security or agile; Part 5 has no maturity or skills chapter.
- **Template quirks:** the Vision template's "Statement of Architecture" section is not the Statement of Architecture Work; numbering slips in the Roadmap and ABB sources disappear in the Word files.
- **Not endorsed by The Open Group.** Outputs keep the TOGAF® mark and the line "TOGAF is a registered trademark of The Open Group".
- **Only Word versions of the templates exist.** There are no PowerPoint versions of the deliverable templates yet. Decks and registers are produced with the platform's own presentation or spreadsheet capability.
- **No evals are shipped in this package.**

## 5. Rules it always follows
1. Places the request first: ADM phase(s), deliverable(s), mode.
2. Three voices, always labelled: "TOGAF says" (C220, normative), "G### suggests" (guidance), "my suggestion".
3. Treats TOGAF as iterative and tailored, never a waterfall.
4. Cites as "C220 Part X §Y" or "G### §Y" and uses exact terminology (Building Block vs Artifact vs Deliverable; ADD vs ARS; baseline vs "as-is").
5. Starts Business Architecture from capabilities and value streams.
6. Uses official TOGAF deliverable titles; prose in UK English; official terms keep published spelling (artifact, catalog).
7. Keeps answers proportionate: short for simple questions.

Source hierarchy: C220 core standard is normative and wins; deliverable templates are recommended formats; Series Guides are guidance only.

## 6. Producing Word deliverables
The .md templates in assets/templates/ are the source of truth. Pick the route that fits the environment:

| Route | Needs | Output |
|---|---|---|
| Portable: `python3 scripts/render_docx_portable.py <file>.json --out <file>.docx` (or a populated `.md`) | Python 3, pandoc | Unbranded Word with contents field and TOGAF® line. Add `--reference-doc house.docx` to apply your own styles |
| No shell | nothing | Populated markdown; convert later |

Workflow: copy assets/templates/source/<slug>.json, set `"template": false`, populate every section (use "not applicable: reason" rather than deleting one), list assumptions and open questions, then render.

## 7. Installing on different platforms
The folder follows the common Agent Skills layout: `togaf-10/SKILL.md` with `name` and `description` frontmatter, plus references/, assets/ and scripts/. Platform menus and paths change, so confirm against the current documentation of your tool.

| Platform / harness | How |
|---|---|
| **Claude (web, desktop, mobile)** | Zip the folder (so the zip contains `togaf-10/`) and upload it under the skills/capabilities settings. |
| **Claude Code** | Copy the folder to `~/.claude/skills/togaf-10/` (personal) or `<repo>/.claude/skills/togaf-10/` (project). |
| **Claude API / Agent SDK** | Upload the folder as a custom skill through the skills interface, or load it from a skills directory in your agent configuration. |
| **Other harnesses that read Agent Skills folders** (for example OpenAI Codex CLI, GitHub Copilot in VS Code, Cursor and similar) | Copy the folder into that tool's skills directory (commonly under a dot-folder such as `.agents/skills/`, `.github/skills/` or the tool's own name). |
| **Harnesses that read `AGENTS.md`** | Keep the folder at `./togaf-10/` in the repository; the supplied AGENTS.md tells the agent when and how to read it. For tools that read `CLAUDE.md`, add the line `@AGENTS.md` to it. |
| **No file access** (custom GPTs, Gems, Projects, system prompts, chat-only tools) | Build a bundle with `python3 scripts/make_bundle.py`, then paste or attach `dist/togaf-10-core.md` (about 18k tokens) or `dist/togaf-10-full.md` (about 45k tokens, if the context window allows). Attach a single template .md when drafting that deliverable. |
| **RAG or knowledge-base tools** | Index `references/*.md` and `assets/templates/*.md` as documents. Keep SKILL.md as the system prompt, because it carries the behaviours and routing. |

Portability notes:
- Nothing in SKILL.md depends on a specific model, product or tool name. Branding, presentation and spreadsheet skills are optional; the assistant falls back to portable routes.
- The assistant reads only the files a workflow names, using relative paths from this folder, so it works with any file-reading tool.
- If the harness cannot ask questions interactively, the assistant states its assumption and continues.
- Use and distribution of TOGAF® materials remain subject to The Open Group's applicable licence terms (`LICENSE-NOTE.md`) and Gary Wallage's proprietary repository licence (`LICENSE`).

## 8. Folder map
| Path | Contents |
|---|---|
| SKILL.md | Entry point: behaviours, decision tree, workflows A–L, reference map, environment notes |
| AGENTS.md | Short pointer for harnesses that read AGENTS.md |
| references/ | Distilled C220 and Series Guide content, playbooks, governance checklists, series-guides-index.md |
| assets/templates/ | 22 deliverable templates: `<slug>.md`, `source/<slug>.json`, `docx/<slug>.docx`, manifest.md |
| scripts/ | `render_docx_portable.py`, `make_bundle.py`, `validate_skill.py`, `new_reference.py`, `pdf_to_text.sh` |
| dist/ | Generated single-file bundles (rebuild with make_bundle.py) |
| AUGMENT.md | Adding guides and editing templates offline |
| CHANGELOG.md, LICENSE-NOTE.md | History and licence terms |

## 9. Maintaining it
- **Add or update a guide:** follow AUGMENT.md (extract text, write a reference file in your own words, add an index row and a SKILL.md reference-map line).
- **Edit a template:** change `assets/templates/<slug>.md`, then regenerate with `python3 scripts/render_docx_portable.py`.
- **Check the package:** `python3 scripts/validate_skill.py`, then `python3 scripts/make_bundle.py` to refresh `dist/`.

## 10. Licence & Ownership

**Copyright © 2026 Gary Wallage. All Rights Reserved.**

This repository and all of its contents are **proprietary** and **not open-source or freeware**. Publication on GitHub is for viewing and evaluation only. Any operational, commercial, organisational, or derivative use requires an express written licence from **Gary Wallage**. See [`LICENSE`](LICENSE) and [`LICENSE-NOTE.md`](LICENSE-NOTE.md) for full terms.

TOGAF® is a registered trademark of The Open Group. Prepared under Gary Wallage's licence from The Open Group. Not endorsed by The Open Group.
