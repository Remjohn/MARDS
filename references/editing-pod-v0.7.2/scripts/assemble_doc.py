#!/usr/bin/env python3
"""Editing POD v0.7.2 — Gate 2: Deterministic Document Assembler.

Stitches auto-passthrough sections + Stage-2 rewritten drafts in exact original order:
- Verifies frozen source SHA-256 before writing.
- Refuses any output path overlapping the original source file (source safety guard).
- Fails closed if any expected REWRITE section draft (`drafts/sec_<id>.md`) is missing or empty.
- Preserves original LF/CRLF line endings byte-for-byte (no CRLF diff corruption).
- Routes auto-extracted L4 drawer sections cleanly to `output/<name>.drawer.md` (with at most
  ONE crisp companion-drawer pointer line if requested).
- Emits unified diff (`output/patch_diff_summary.unified.diff`) and exact `sc01/word_accounting.json`.

Zero external dependencies (Python 3.10+ stdlib only).

Usage:
    python scripts/assemble_doc.py --run-dir <run_dir> --out-name "<Name Without Ext>"
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


def _words(text: str) -> int:
    return len(re.findall(r"\b[\w'’-]+\b", text))


def _normalize_eol(text: str, eol: str) -> str:
    text = text.replace("\r\n", "\n")
    return text.replace("\n", "\r\n") if eol == "\r\n" else text


def assemble_document(
    run_dir: Path,
    out_name: str = "",
    verify_source: Path | None = None,
    emit_drawer_pointer: bool = True,
) -> dict[str, Any]:
    run_dir = run_dir.resolve()
    pre_split = json.loads((run_dir / "pre_split.json").read_text(encoding="utf-8"))
    manifest = json.loads((run_dir / "packet_manifest.json").read_text(encoding="utf-8"))

    orig_src = Path(pre_split["source_path"]).resolve()
    baseline_src = Path(pre_split["baseline_snapshot"]).resolve() if pre_split.get("baseline_snapshot") else orig_src
    expected_sha = pre_split["source_sha256"]
    eol = "\r\n" if pre_split.get("eol") == "\\r\\n" else "\n"

    check_path = verify_source.resolve() if verify_source else baseline_src
    if check_path.is_file():
        actual_sha = hashlib.sha256(check_path.read_bytes()).hexdigest()
        if actual_sha != expected_sha:
            raise ValueError(f"SOURCE_HASH_MISMATCH: expected {expected_sha}, got {actual_sha}")

    stem = out_name.strip() or orig_src.stem
    suffix = orig_src.suffix or ".md"
    out_dir = run_dir / "output"
    sc01_dir = run_dir / "sc01"
    out_dir.mkdir(parents=True, exist_ok=True)
    sc01_dir.mkdir(parents=True, exist_ok=True)

    cand_path = (out_dir / f"{stem}.candidate{suffix}").resolve()
    drawer_path = (out_dir / f"{stem}.drawer{suffix}").resolve()

    if cand_path == orig_src or drawer_path == orig_src:
        raise ValueError("SOURCE_SAFETY_VIOLATION: output path overlaps original source path!")

    secs_by_id = {s["sec_id"]: s for s in pre_split["sections"]}
    drafts_dir = run_dir / "drafts"

    out_chunks: list[str] = []
    drawer_chunks: list[str] = []
    missing_drafts: list[str] = []
    drawer_pointer_emitted = False

    for sp in manifest["sections"]:
        sid = sp["sec_id"]
        mode = sp["mode"]
        orig_sec = secs_by_id[sid]

        if mode == "CONTAINER_ONLY":
            out_chunks.append(orig_sec["raw_text"])
        elif mode == "DRAWER":
            drawer_chunks.append(orig_sec["raw_text"])
            if emit_drawer_pointer and not drawer_pointer_emitted and "routing" in (sp.get("reason") or "").lower():
                out_chunks.append(
                    _normalize_eol(
                        f"*{orig_sec['heading']}: preserved in `{drawer_path.name}`.*\n\n",
                        eol,
                    )
                )
                drawer_pointer_emitted = True
        elif mode in ("PASSTHROUGH", "REWRITE"):
            dpath = drafts_dir / f"sec_{sid}.md"
            if not dpath.is_file():
                missing_drafts.append(f"{sid} (missing {dpath})")
                continue
            dtxt = dpath.read_text(encoding="utf-8")
            if not dtxt.strip():
                missing_drafts.append(f"{sid} (empty draft {dpath})")
                continue
            if mode == "PASSTHROUGH" and dpath.read_bytes() == orig_sec["raw_text"].encode("utf-8"):
                out_chunks.append(orig_sec["raw_text"])
            else:
                # Preserve clean trailing blank-line separation from original section
                # (Also honors minimal post-lint acronym expansions applied directly to a PASSTHROUGH draft!)
                m_trail = re.search(r"(\r?\n)+$", orig_sec["raw_text"])
                trail = m_trail.group(0) if m_trail else (eol + eol)
                out_chunks.append(_normalize_eol(dtxt.rstrip("\r\n"), eol) + trail)

    if missing_drafts:
        raise RuntimeError(f"MISSING_SECTION_DRAFTS: {missing_drafts}")

    orig_full = "".join(s["raw_text"] for s in pre_split["sections"])
    cand_full = "".join(out_chunks)
    # Trim accidental extra blank lines at EOF while keeping single trailing EOL
    cand_full = cand_full.rstrip("\r\n") + eol

    cand_path.write_bytes(cand_full.encode("utf-8"))
    cand_sha = hashlib.sha256(cand_full.encode("utf-8")).hexdigest()

    drawer_words = 0
    if drawer_chunks:
        header = _normalize_eol("# Companion Drawer (Extracted Process & Reference Material)\n\n", eol)
        drawer_full = header + "".join(drawer_chunks).rstrip("\r\n") + eol
        drawer_path.write_bytes(drawer_full.encode("utf-8"))
        drawer_words = _words("".join(drawer_chunks))

    diff_text = "".join(difflib.unified_diff(
        orig_full.splitlines(keepends=True),
        cand_full.splitlines(keepends=True),
        fromfile="baseline/" + orig_src.name,
        tofile="output/" + cand_path.name,
        n=2,
    ))
    diff_path = out_dir / "patch_diff_summary.unified.diff"
    diff_path.write_text(diff_text, encoding="utf-8")

    src_words = _words(orig_full)
    out_words = _words(cand_full)
    body_src_words = pre_split["body_words"]
    word_accounting = {
        "chapter_body_source_words": src_words,
        "chapter_body_non_drawer_source_words": body_src_words,
        "chapter_body_output_words": out_words,
        "body_net_word_delta": out_words - body_src_words,
        "total_net_word_delta": out_words - src_words,
        "words_moved_to_companion": drawer_words,
        "companion_file_words_added": drawer_words,
    }
    (sc01_dir / "word_accounting.json").write_text(json.dumps(word_accounting, indent=2), encoding="utf-8")

    return {
        "source_sha256": expected_sha,
        "output_sha256": cand_sha,
        "candidate_path": str(cand_path),
        "drawer_path": str(drawer_path) if drawer_chunks else None,
        "diff_path": str(diff_path),
        "word_accounting_sc01": word_accounting,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministically assemble passthrough + rewritten section drafts into candidate.md.")
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--out-name", default="", help="Output filename stem without extension")
    ap.add_argument("--verify-source", default="", help="Optional original source path to re-verify SHA-256")
    ap.add_argument("--no-drawer-pointer", action="store_true")
    args = ap.parse_args()

    res = assemble_document(
        run_dir=Path(args.run_dir),
        out_name=args.out_name,
        verify_source=Path(args.verify_source) if args.verify_source else None,
        emit_drawer_pointer=not args.no_drawer_pointer,
    )
    wa = res["word_accounting_sc01"]
    print(
        f"Assembled -> {res['candidate_path']} | words: {wa['chapter_body_source_words']} -> "
        f"{wa['chapter_body_output_words']} (body_delta={wa['body_net_word_delta']:+d}, "
        f"moved_to_drawer={wa['words_moved_to_companion']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
