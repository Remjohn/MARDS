#!/usr/bin/env python3
"""Validate MARDS bootstrap manifests and required files using stdlib only."""
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
        return None

module_files = sorted((ROOT / "modules").glob("M*/module.json"))
if len(module_files) != 22:
    errors.append(f"expected 22 module manifests, found {len(module_files)}")
for p in module_files:
    data = load_json(p)
    if data and (data.get("module_id") != p.parent.name or not data.get("canonical_name")):
        errors.append(f"{p.relative_to(ROOT)}: module identity/path mismatch")

for p in (ROOT / "schemas").glob("*.json"):
    load_json(p)
for p in (ROOT / "planning").glob("**/*.json"):
    load_json(p)
for p in (ROOT / "registries").glob("*.json"):
    load_json(p)

proto = ROOT / "apps/conscious-cuts/prototype/source/ConsciousCuts-Video-Editor-v7.html"
if not proto.exists() or proto.stat().st_size == 0:
    errors.append("preserved Conscious Cuts prototype snapshot is missing or empty")

if errors:
    print("MARDS PROJECT VALIDATION FAILED")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)
print(f"MARDS PROJECT VALIDATION PASSED: {len(module_files)} module manifests; JSON manifests parse; prototype present")
