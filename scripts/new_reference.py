#!/usr/bin/env python3
"""Create a skeleton reference file: new_reference.py <slug> "<Title>" G###"""
import sys, pathlib
slug, title, gid = sys.argv[1], sys.argv[2], sys.argv[3]
p = pathlib.Path(__file__).resolve().parent.parent / "references" / f"{slug}.md"
if p.exists():
    sys.exit(f"{p} exists")
p.write_text(f"""# {title} ({gid})

Contents: 1 Purpose · 2 Key concepts · 3 Method · 4 ADM use · 5 Using it · 6 Limits

Status: guidance only ("{gid} suggests"). Depth: <full|substantial|partial|summary>.

## 1 Purpose ({gid} §1)

## 2 Key concepts

## 3 Method

## 4 ADM use

## 5 Using it

## 6 Limits
""")
print("created", p)
