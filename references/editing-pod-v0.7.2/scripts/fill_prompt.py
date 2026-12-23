#!/usr/bin/env python3
"""Fill a prompt template. Refuses to run if any slot is empty.

    python fill_prompt.py TEMPLATE.md slots.json [--lenses L5,L6] [--out FILE]
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("template")
ap.add_argument("slots")
ap.add_argument("--lenses", default="")
ap.add_argument("--out", default="")
args = ap.parse_args()

tpl = Path(args.template)
text = tpl.read_text(encoding="utf-8")
meta = dict(re.findall(r"^(\w+): (.+)$", text.split("---")[1], flags=re.M))
fixed = re.search(r"## Fixed text\s*\n\s*```\n(.*?)\n```", text, flags=re.S).group(1)

slots = json.loads(Path(args.slots).read_text(encoding="utf-8"))
lens_ids = [l.strip() for l in args.lenses.split(",") if l.strip()]

if "{{lens_ids}}" in fixed:
    if not 2 <= len(lens_ids) <= 3:
        sys.exit("BLOCKER: this template needs 2 or 3 lenses (--lenses L5,L6).")
    lens_dir = tpl.parent / "lenses"
    blocks = []
    for lid in lens_ids:
        matches = list(lens_dir.glob(f"{lid}-*.md"))
        if len(matches) != 1:
            sys.exit(f"BLOCKER: lens {lid} not found in {lens_dir}.")
        blocks.append(re.search(r"## Paste text.*?```\n(.*?)\n```", matches[0].read_text(encoding="utf-8"), flags=re.S).group(1))
    slots["lens_ids"] = ", ".join(lens_ids)
    slots["lens_definitions"] = "\n".join(blocks)

needed = sorted(set(re.findall(r"\{\{(\w+)\}\}", fixed)))
empty = [n for n in needed if not str(slots.get(n, "")).strip()]
if empty:
    sys.exit("BLOCKER: empty slots: " + ", ".join(empty))

filled = fixed
for n in needed:
    filled = filled.replace("{{" + n + "}}", str(slots[n]))

if args.out:
    Path(args.out).write_text(filled, encoding="utf-8")
    record = {
        "template_id": meta.get("id"), "template_version": meta.get("version"),
        "lenses": lens_ids, "slots": {k: slots[k] for k in needed},
        "filled_prompt_sha256": hashlib.sha256(filled.encode()).hexdigest(),
    }
    Path(args.out + ".record.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(f"Wrote {args.out} and {args.out}.record.json")
else:
    print(filled)
