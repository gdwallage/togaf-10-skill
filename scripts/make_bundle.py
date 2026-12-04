#!/usr/bin/env python3
"""Build single-file bundles of the skill for platforms with no file access (system prompt, custom GPT/Gem/Project instructions).

  python3 scripts/make_bundle.py            # writes dist/togaf-10-core.md and dist/togaf-10-full.md
  python3 scripts/make_bundle.py --stdout core

core = SKILL.md + the references needed for most questions (concepts, ADM, deliverables catalog, governance, guide index).
full = SKILL.md + every reference file (large: check the target platform's context limit).
Templates are not bundled; add assets/templates/<slug>.md for the one you need.
"""
import argparse, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CORE = ["core-concepts.md", "adm-overview.md", "applying-the-adm.md", "deliverables-catalog.md",
        "chief-architect-governance.md", "governance-gates-and-checklists.md", "series-guides-index.md"]

def build(profile):
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    skill = re.sub(r"^---\n.*?\n---\n", "", skill, count=1, flags=re.S)
    refs = sorted((ROOT / "references").glob("*.md"))
    if profile == "core": refs = [ROOT / "references" / n for n in CORE]
    parts = ["# TOGAF 10 skill (single-file bundle: %s)\n\nPaths below are bundle sections, not files you can open. References not included in this bundle are unavailable: say so rather than guessing.\n" % profile, skill]
    for r in refs:
        parts.append("\n\n---\n<!-- reference: references/%s -->\n\n%s" % (r.name, r.read_text(encoding="utf-8")))
    return "\n".join(parts)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--stdout", choices=["core", "full"])
    a = ap.parse_args()
    if a.stdout: sys.stdout.write(build(a.stdout)); sys.exit()
    (ROOT / "dist").mkdir(exist_ok=True)
    for p in ("core", "full"):
        t = build(p); (ROOT / "dist" / f"togaf-10-{p}.md").write_text(t, encoding="utf-8")
        print(f"dist/togaf-10-{p}.md  {len(t):,} chars (~{len(t)//4:,} tokens)")
