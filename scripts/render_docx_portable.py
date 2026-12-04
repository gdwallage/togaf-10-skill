#!/usr/bin/env python3
"""Render a TOGAF deliverable to Word (.docx) using only Python and pandoc. Works on any platform with a shell.

Input : assets/templates/<slug>.md, or a content file (assets/templates/source/<slug>.json, populated or blank)
Output: an unbranded .docx with a title block, document-control table, contents field and the TOGAF trademark line.

Usage:
  python3 scripts/render_docx_portable.py assets/templates/source/architecture-vision.json --out vision.docx
  python3 scripts/render_docx_portable.py populated.md --out populated.docx [--reference-doc house-style.docx] [--no-toc]

--reference-doc lets you supply your own Word file whose styles (fonts, colours, headers) pandoc applies.
This is a platform-neutral, unbranded Word renderer.
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

TM = "TOGAF® is a registered trademark of The Open Group. Not endorsed by The Open Group."

def esc_cell(t):
    return str(t).replace("|", "\\|").replace("\n", " ").strip()

def table_md(header, rows):
    out = ["| " + " | ".join(esc_cell(h) for h in header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        r = list(r) + [""] * (len(header) - len(r))
        out.append("| " + " | ".join(esc_cell(c) for c in r[:len(header)]) + " |")
    return "\n".join(out)

def block_md(b):
    t = b.get("type")
    if t == "h2": return "### " + b["text"]
    if t == "h3": return "#### " + b["text"]
    if t == "p": return b["text"]
    if t == "guide": return "> *Guidance: " + b["text"] + "*"
    if t == "callout": return "> **" + b.get("label", "Note") + ":** " + b["text"]
    if t == "table": return table_md(b["header"], b["rows"])
    return b.get("text", "")

def json_to_md(d):
    m = d.get("meta", {})
    o = [f"% {m.get('title', 'Untitled')}", f"% {m.get('prepared_by', '')}", f"% {m.get('date', '')}", ""]
    if m.get("subtitle"): o += [f"*{m['subtitle']}*", ""]
    ctl = [("Report type", "report_type"), ("Prepared for", "prepared_for"), ("Prepared by", "prepared_by"),
           ("Version", "version"), ("Status", "status"), ("Owner", "owner"), ("Classification", "classification"),
           ("Client / project", "client")]
    o += ["## Document control", "", table_md(["Field", "Value"], [(l, m[k]) for l, k in ctl if m.get(k)]), ""]
    if m.get("version_history"):
        o += ["", "**Version history**", "", table_md(["Version", "Date", "Author", "Change"], m["version_history"]), ""]
    ap = d.get("options", {}).get("document_control", {}).get("approvals")
    if ap: o += ["", "**Approvals**", "", table_md(["Role", "Name", "Signature", "Date"], ap), ""]
    for s in d.get("sections", []):
        o += ["", "## " + s["heading"], ""]
        for b in s.get("blocks", []): o += [block_md(b), ""]
    o += ["", "---", "", TM, ""]
    return "\n".join(o)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src"); ap.add_argument("--out", required=True)
    ap.add_argument("--reference-doc"); ap.add_argument("--no-toc", action="store_true")
    a = ap.parse_args()
    if not shutil.which("pandoc"):
        sys.exit("pandoc not found. Install it (https://pandoc.org) or deliver the markdown source instead.")
    src = Path(a.src)
    if src.suffix.lower() == ".json":
        md = json_to_md(json.loads(src.read_text(encoding="utf-8")))
    else:
        md = src.read_text(encoding="utf-8")
        if TM.split(".")[0] not in md: md += "\n\n---\n\n" + TM + "\n"
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "in.md"; tmp.write_text(md, encoding="utf-8")
        cmd = ["pandoc", str(tmp), "-f", "markdown+pipe_tables+yaml_metadata_block", "-o", a.out]
        if not a.no_toc: cmd += ["--toc", "--toc-depth=3"]
        if a.reference_doc: cmd += ["--reference-doc", a.reference_doc]
        subprocess.run(cmd, check=True)
    print("wrote", a.out)

if __name__ == "__main__":
    main()
