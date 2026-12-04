#!/usr/bin/env python3
"""Checks: description length, SKILL.md size, references listed in SKILL.md, index G-numbers have files, no G198 citations as sources."""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
skill = (root / "SKILL.md").read_text()
problems = []
m = re.search(r"description: (.*)\n---", skill, re.S)
if not m or len(m.group(1)) > 1024:
    problems.append("description missing or over 1024 characters")
if skill.count("\n") > 500:
    problems.append("SKILL.md over 500 lines")
refs = sorted((root / "references").glob("*.md"))
for r in refs:
    name = r.name
    stem = name.replace(".md", "")
    covered = (name in skill) or (re.sub(r"-[a-z0-9-]+$", "", stem) + "-*" in skill) or stem.startswith("phase-")
    if not covered:
        problems.append(f"reference not mentioned in SKILL.md: {name}")
index = (root / "references" / "series-guides-index.md").read_text()
for row in re.findall(r"^\| (G[0-9A-F]{3}) \|", index, re.M):
    if row not in index.split("## 3")[0]:
        problems.append(f"index row issue: {row}")
    body = " ".join(p.read_text() for p in refs if p.name != "series-guides-index.md")
    if row not in body and row != "G198":
        problems.append(f"{row} is in the index but cited in no reference file")
for r in refs:
    for line in r.read_text().splitlines():
        if "G198" in line and not re.search(r"supersed|never cite|do not cite|Do not cite|older|stale|still cite", line, re.I):
            problems.append(f"G198 mention without supersession context: {r.name}: {line[:80]}")
for f in [root / "SKILL.md", root / "AGENTS.md", root / "README.md"]:
    t = f.read_text()
    if re.search(r"^name: togaf-10$", skill, re.M) is None:
        problems.append("SKILL.md frontmatter name must be exactly togaf-10")
    if f.name == "SKILL.md" and re.search(r"/mnt/|~/\.claude|mcp__", t):
        problems.append("SKILL.md contains a platform-specific path or tool name")
print("OK" if not problems else "\n".join(problems))
sys.exit(1 if problems else 0)
