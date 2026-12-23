#!/usr/bin/env python3
"""Editing POD v0.7.2 — Gate 3: Dual Final Audit & Residual CRA Validator.

Enforces two non-negotiable closure gates over Stage 3 outputs:
1. 100% Protected Contribution Survival (`verification_report.json` + deterministic high-signal
   number/threshold sweep across `required_facts` in candidate + drawer).
2. Zero Residual Unjustified Cross-Section Redundancy (`cra_final.jsonl` must prove
   `residual_unjustified == 0`; any failing section ID is printed for single-section re-run).
3. `final_user_review` must remain `"pending"` (never self-approved).

Zero external dependencies (Python 3.10+ stdlib only).

Usage:
    python scripts/validate_audit.py --run-dir <run_dir> --candidate <candidate.md> [--drawer <drawer.md>]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HIGH_SIGNAL_TOKEN_RE = re.compile(
    r"(?:\$\d[\d,.]*(?:/[a-zA-Z]+)?|\b\d+(?:[.,]\d+)?%|\b\d{3,}\b|\b(?:OP\d+|ASI\d+|TTT-\d+|HG-\d+|COG-\d+|INV-[A-Z0-9-]+|pass\^k|pass@1|501\(c\)\(6\))\b)"
)


def _norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u2013", "-").replace("\u2014", "-")
    text = text.replace(r"\$", "$").replace(r"\.", ".")
    return re.sub(r"\s+", " ", text).lower()


def validate_dual_audit(
    run_dir: Path,
    candidate_path: Path,
    drawer_path: Path | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    failing_sections: set[str] = set()

    tree_p = run_dir / "object_tree.compiled.json"
    ver_p = run_dir / "verification_report.json"
    cra_p = run_dir / "cra_final.jsonl"

    for req_p in (tree_p, ver_p, cra_p, candidate_path):
        if not req_p.is_file():
            errors.append(f"Missing required artifact: {req_p}")
    if errors:
        return {"status": "AUDIT_FAILED", "errors": errors, "warnings": warnings, "failing_sections": []}

    tree = json.loads(tree_p.read_text(encoding="utf-8"))
    ver = json.loads(ver_p.read_text(encoding="utf-8"))
    cra_lines = [json.loads(ln) for ln in cra_p.read_text(encoding="utf-8").splitlines() if ln.strip()]

    # 1. Validate verification_report.json
    if ver.get("schema_version") != "0.7":
        errors.append(f"verification_report.schema_version must be '0.7', got {ver.get('schema_version')!r}")
    if ver.get("final_user_review") != "pending":
        errors.append(f"verification_report.final_user_review must be 'pending', got {ver.get('final_user_review')!r}")
    if ver.get("all_protected_survive") is not True:
        errors.append("verification_report.all_protected_survive is not true")

    protected_ids = {c["contribution_id"] for c in tree["contributions"] if c.get("protected", True)}
    per_con = {row.get("contribution_id"): row for row in (ver.get("per_contribution") or [])}
    for cid in sorted(protected_ids):
        row = per_con.get(cid)
        if not row:
            errors.append(f"verification_report missing protected contribution '{cid}'")
        elif row.get("survives") is not True:
            errors.append(f"PROTECTED_CONTRIBUTION_LOST: '{cid}' marked survives={row.get('survives')!r}")
            if row.get("section"):
                failing_sections.add(str(row["section"]))

    # 2. Deterministic high-signal token sweep + surface hygiene guards on candidate
    cand_raw = candidate_path.read_text(encoding="utf-8")
    raw_slugs = re.findall(r"§[a-z][a-z0-9]*(?:-[a-z0-9]+)+", cand_raw)
    if raw_slugs:
        errors.append(
            f"RAW_SLUG_LEAK_DETECTED: candidate contains raw internal section slug(s) {sorted(set(raw_slugs))}; "
            "replace with human-readable section titles/numbers (e.g., '§1.5, Target 1')."
        )
    dup_parens = re.findall(r"(\([^()\n]{12,}\))\s*\1", cand_raw)
    if dup_parens:
        errors.append(
            f"DUPLICATE_PARENTHETICAL_EXPANSION: repeated adjacent parenthetical detected in candidate: {dup_parens[0][:80]!r}"
        )

    def _check_directive_balance(label: str, txt: str) -> None:
        # Count titled openings too (e.g. ':::axiom title="..."'), matching doc_lint.py's
        # canonical directive counting (^:::(?!\s*$)\w+); a bare regex '$' anchor misses them.
        opens = sum(1 for ln in txt.splitlines() if re.match(r"^:::(?!\s*$)\w+", ln.strip()))
        closes = sum(1 for ln in txt.splitlines() if ln.strip() == ":::")
        if opens != closes:
            errors.append(f"UNBALANCED_DIRECTIVES ({label}): {opens} opening ':::name' vs {closes} closing ':::'")

    _check_directive_balance("candidate", cand_raw)
    if drawer_path and drawer_path.is_file():
        _check_directive_balance("drawer", drawer_path.read_text(encoding="utf-8"))

    combined_text = cand_raw
    if drawer_path and drawer_path.is_file():
        combined_text += "\n" + drawer_path.read_text(encoding="utf-8")
    norm_combined = _norm(combined_text)

    for c in tree["contributions"]:
        if not c.get("protected", True):
            continue
        home_sec = c["canonical_home"]["home_section"]
        for fact in c.get("required_facts") or []:
            for tok in HIGH_SIGNAL_TOKEN_RE.findall(fact):
                ntok = _norm(tok)
                if ntok not in norm_combined:
                    # Also check comma-stripped number (e.g., "1,000" vs "1000")
                    if ntok.replace(",", "") not in norm_combined.replace(",", ""):
                        errors.append(
                            f"MISSING_REQUIRED_FACT_TOKEN: {c['contribution_id']} (home §{home_sec}) "
                            f"token '{tok}' from required_fact '{fact}' not found in candidate/drawer"
                        )
                        failing_sections.add(home_sec)

    # 3. Validate cra_final.jsonl (HARD GATE: residual_unjustified == 0)
    residual_count = 0
    for idx, rec in enumerate(cra_lines):
        if "contribution_id" not in rec or "residual_unjustified" not in rec:
            errors.append(f"cra_final[{idx}]: missing contribution_id or residual_unjustified")
            continue
        if rec.get("residual_unjustified") is True:
            residual_count += 1
            bad_secs = rec.get("failing_sections") or rec.get("sections_present") or []
            for bs in bad_secs:
                failing_sections.add(str(bs))
            errors.append(
                f"RESIDUAL_REDUNDANCY_FAILED: {rec['contribution_id']} still has unjustified cross-section repetition "
                f"in {bad_secs}: {rec.get('reason', '')}"
            )
        # Also catch 5x NO accidentally marked residual_unjustified=false
        tests = rec.get("incremental_tests")
        if isinstance(tests, dict) and tests and all(v == "NO" for v in tests.values()) and rec.get("residual_unjustified") is False:
            residual_count += 1
            errors.append(
                f"RESIDUAL_CRA_CONTRADICTION: cra_final[{idx}] ({rec['contribution_id']}) scored 5x NO yet set residual_unjustified=false"
            )

    status = "AUDIT_PASSED" if not errors else "AUDIT_FAILED"
    return {
        "status": status,
        "protected_checked": len(protected_ids),
        "cra_final_entries": len(cra_lines),
        "residual_unjustified_count": residual_count,
        "failing_sections": sorted(failing_sections),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate Stage 3 Dual Audit (100% protected survival + residual CRA == 0).")
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--drawer", default="")
    args = ap.parse_args()

    res = validate_dual_audit(
        run_dir=Path(args.run_dir),
        candidate_path=Path(args.candidate),
        drawer_path=Path(args.drawer) if args.drawer else None,
    )
    if res["status"] != "AUDIT_PASSED":
        print(f"AUDIT_FAILED ({len(res['errors'])} errors) | Re-run ONLY sections: {res['failing_sections']}", file=sys.stderr)
        for e in res["errors"]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"AUDIT_PASSED: {res['protected_checked']}/{res['protected_checked']} protected contributions verified, "
        f"cra_final entries={res['cra_final_entries']}, residual_unjustified=0, final_user_review=pending"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
