# Augmenting the skill offline

A skill is a folder of files. Edit it on your machine, validate it, then repackage it for your platform (see README.md, "Installing on different platforms"). Check the target platform's limits on skill size before uploading.

## Steps
1. Get the folder: unzip the packaged skill (a zip containing togaf-10/), or clone/copy the directory.
2. For a new or updated guide: `scripts/pdf_to_text.sh path/to/guide.pdf /tmp/guide.txt` (needs pdftotext; also handles text files saved with a .pdf extension).
3. Read the guide's preface, contents and main chapters. Write references/<topic>.md in your own words: contents list at the top, voices labelled, citations as "G### §Y", no long verbatim passages.
4. Create a skeleton with `python3 scripts/new_reference.py <topic-slug> "<Title>" G###` and fill it in.
5. Add one row to references/series-guides-index.md (category, status, depth, file) and one line to the reference map in SKILL.md.
6. Add one or two eval cases under evals/ (prompt.md, case.yaml, graders/) if you keep evals.
7. Run `python3 scripts/validate_skill.py` and fix what it reports.
8. Rebuild the single-file bundle: `python3 scripts/make_bundle.py`.
9. Update CHANGELOG.md and package: `cd .. && zip -r togaf-10.zip togaf-10 -x "*/evals/*" "*/__pycache__/*"` (rename to .skill where the platform expects it).

## Reference file template
```
# <Title> (G###)
Contents: 1 Purpose · 2 Key concepts · 3 Method · 4 ADM use · 5 Using it · 6 Limits
Status: guidance only ("G### suggests"). Depth: <full|substantial|partial|summary>.
## 1 Purpose (G### §1)
...
```

## Rules to keep
Do not cite G198. Label G175 as historical. State depth honestly. Full source text may be added as references/source/<G###>.txt under your Open Group licence; have SKILL.md search those files by section rather than load them whole.

## Templates
Edit `assets/templates/<slug>.md` (the source of truth), then render an unbranded Word file on any platform with:
- `python3 scripts/render_docx_portable.py assets/templates/<slug>.md --out <slug>.docx` (Python + pandoc; add `--reference-doc house-style.docx` for custom styles).
