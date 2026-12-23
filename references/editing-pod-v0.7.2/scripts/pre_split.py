#!/usr/bin/env python3
"""Editing POD v0.7.2 — Stage 0 Deterministic Pre-Split & Structural Detector.

Pure mechanical pipe (zero semantic judgment):
- Freezes an unmodified byte-identical baseline copy + SHA-256 + exact LF/CRLF EOL.
- Splits the document cleanly into logical sections (handling standard Markdown headings
  AND bold/escaped headings like `### **1.1 Title**` or `## **1\\. Title**`).
- Detects purely structural L4 Drawers (Appendices, Verification Receipts, >6-item
  out-of-scope routing catalogs) so they are routed out of body modeling automatically.
- Detects L2 Visuals (Markdown tables, fenced Mermaid diagrams, and both fenced and
  unfenced ASCII/Unicode box diagrams like `+---+`, `\+---+`, `┌───┐`).
- Exempts preamble epigraphs from L0 frame word caps.
- Emits `pre_split.json` and a lightweight line-numbered `source_numbered.md` (`L0001: ...`)
  with ZERO paragraph block IDs so Stage 1 models concepts top-down instead of 1-to-1.

Zero external dependencies (Python 3.10+ stdlib only).

Usage:
    python scripts/pre_split.py <source.md> --run-dir <run_dir>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

APPENDIX_HEADING_RE = re.compile(
    r"\b(appendix|verification receipt|source reading|verification ledger|audit receipt|changelog)\b",
    re.IGNORECASE,
)
ROUTING_HEADING_RE = re.compile(
    r"\b(what we are not covering|out of scope|not covering here|chapter routing)\b|^\s*(?:scope\s+)?exclusions\b",
    re.IGNORECASE,
)
DIRECTIVE_OPEN_RE = re.compile(r"^:::[a-zA-Z0-9_-]+\s*$")
TEACHING_DIRECTIVE_RE = re.compile(r"^:::(?:axiom|story)\b", re.MULTILINE | re.IGNORECASE)
BOX_BORDER_RE = re.compile(r"^\s*(?:\\?\+[-=]{3,}|[┌╔├╠└╚][─═]{3,})")
BOX_ROW_RE = re.compile(r"^\s*(?:\|.*\|.*|│.*│.*|║.*║.*)$")
MD_TABLE_SEP_RE = re.compile(r"^\s*\|[\s:|-]+\|\s*$")


def _words(text: str) -> int:
    return len(re.findall(r"\b[\w'’-]+\b", text))


def _detect_eol(raw_bytes: bytes) -> str:
    return "\r\n" if b"\r\n" in raw_bytes else "\n"


def _clean_heading(raw_title: str) -> str:
    t = raw_title.strip()
    t = re.sub(r"^\*\*|\*\*$", "", t).strip()
    t = t.replace(r"\.", ".").replace(r"\[", "[").replace(r"\]", "]").replace(r"\!", "!")
    t = re.sub(r"\*+", "", t).strip()
    return t


def _make_sec_id(clean_title: str, level: int, parent_num: str, seen: set[str]) -> str:
    # 1. Explicit dotted section number: "1.1 ...", "10.3 ..."
    m_dot = re.match(r"^(\d+(?:\.\d+)+)\b", clean_title)
    if m_dot:
        base = m_dot.group(1)
    else:
        # 2. Leading single integer: "1. Outcome over Outputs" or "1. Executive Thesis"
        m_num = re.match(r"^(\d+)\.\s+", clean_title)
        if m_num:
            n = m_num.group(1)
            base = f"{parent_num}.{n}" if (level >= 3 and parent_num) else n
        else:
            slug = re.sub(r"[^a-z0-9]+", "-", clean_title.lower()).strip("-")
            base = slug[:36] or "section"

    cand = base
    k = 2
    while cand in seen:
        cand = f"{base}-{k}"
        k += 1
    seen.add(cand)
    return cand


def _list_item_count(text: str) -> int:
    return sum(1 for ln in text.splitlines() if re.match(r"^\s*(?:[-*]|\d+\.)\s+", ln))


def _detect_visuals(sec_lines: list[str], line_start: int) -> list[dict[str, Any]]:
    """Detect Markdown tables, Mermaid diagrams, and fenced/unfenced ASCII/Unicode boxes."""
    visuals: list[dict[str, Any]] = []
    n = len(sec_lines)
    i = 0
    while i < n:
        ln = sec_lines[i]
        s = ln.strip()

        # Fenced block (mermaid or ASCII box)
        if re.match(r"^(`{3,}|~{3,})", s):
            fence = s[:3]
            start_i = i
            is_mermaid = "mermaid" in s.lower()
            i += 1
            body = []
            while i < n:
                if sec_lines[i].strip().startswith(fence):
                    i += 1
                    break
                body.append(sec_lines[i])
                i += 1
            box_lines = sum(1 for b in body if BOX_BORDER_RE.match(b) or BOX_ROW_RE.match(b))
            if is_mermaid:
                visuals.append({
                    "kind": "mermaid_diagram",
                    "line_start": line_start + start_i,
                    "line_end": line_start + i - 1,
                })
            elif box_lines >= 3:
                visuals.append({
                    "kind": "ascii_box_diagram",
                    "line_start": line_start + start_i,
                    "line_end": line_start + i - 1,
                })
            continue

        # Unfenced ASCII/Unicode box diagram
        if BOX_BORDER_RE.match(s):
            start_i = i
            i += 1
            while i < n and (BOX_BORDER_RE.match(sec_lines[i]) or BOX_ROW_RE.match(sec_lines[i])):
                i += 1
            if i - start_i >= 3:
                visuals.append({
                    "kind": "ascii_box_diagram",
                    "line_start": line_start + start_i,
                    "line_end": line_start + i - 1,
                })
            continue

        # Markdown pipe table
        if s.startswith("|") and s.endswith("|") and i + 1 < n and MD_TABLE_SEP_RE.match(sec_lines[i + 1]):
            start_i = i
            i += 2
            while i < n and sec_lines[i].strip().startswith("|") and sec_lines[i].strip().endswith("|"):
                i += 1
            visuals.append({
                "kind": "markdown_table",
                "line_start": line_start + start_i,
                "line_end": line_start + i - 1,
            })
            continue

        i += 1
    return visuals


def pre_split_document(source_path: Path, run_dir: Path | None = None) -> dict[str, Any]:
    source_path = source_path.resolve()
    raw_bytes = source_path.read_bytes()
    source_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    eol = _detect_eol(raw_bytes)
    text = raw_bytes.decode("utf-8")
    raw_lines = text.splitlines(keepends=True)
    total_lines = len(raw_lines)

    # Identify top-level / section headings (ignoring lines inside fenced code blocks)
    heading_positions: list[tuple[int, int, str]] = []  # (0-based idx, level, clean_title)
    in_fence = False
    fence_marker = ""
    for idx, ln in enumerate(raw_lines):
        s = ln.strip()
        if not in_fence and re.match(r"^(`{3,}|~{3,})", s):
            in_fence = True
            fence_marker = s[:3]
            continue
        elif in_fence:
            if s.startswith(fence_marker):
                in_fence = False
                fence_marker = ""
            continue
        hm = re.match(r"^(#{1,4})\s+(.+)$", s)
        if hm:
            lvl = len(hm.group(1))
            ctitle = _clean_heading(hm.group(2))
            heading_positions.append((idx, lvl, ctitle))

    # Detect optional YAML frontmatter block at top of file so H1 offset is measured AFTER frontmatter
    fm_end = 0
    if raw_lines and raw_lines[0].strip() == "---":
        for fm_i in range(1, min(len(raw_lines), 60)):
            if raw_lines[fm_i].strip() == "---":
                fm_end = fm_i + 1
                break

    # Determine where the first real content section starts (skip # Title and top-of-doc metadata/subtitle)
    split_points: list[tuple[int, int, str]] = []
    seen_first_h2_or_h3 = False
    for pos, lvl, ctitle in heading_positions:
        if lvl == 1 and pos <= fm_end + 5:
            continue
        # Keep top subtitle right under H1 inside preamble if it has no numbered section & immediately follows H1
        if not seen_first_h2_or_h3 and pos <= fm_end + 5 and lvl == 2 and not re.match(r"^(?:\d|overview\b)", ctitle, re.I):
            continue
        seen_first_h2_or_h3 = True
        # Bind any immediately preceding opening `:::<directive>` fence (e.g., `:::receipt` right above heading)
        # so pre_split NEVER strands an opening directive at the bottom of the previous section!
        eff_pos = pos
        k = pos - 1
        while k >= 0 and raw_lines[k].strip() == "":
            k -= 1
        if k >= 0 and DIRECTIVE_OPEN_RE.match(raw_lines[k].strip()):
            prev_end = split_points[-1][0] if split_points else 0
            if k >= prev_end:
                eff_pos = k
        split_points.append((eff_pos, lvl, ctitle))

    sections: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    # Build preamble if content exists before first split point
    first_split = split_points[0][0] if split_points else total_lines
    if first_split > 0:
        p_lines = raw_lines[:first_split]
        p_raw = "".join(p_lines)
        has_epigraph = any(ln.lstrip().startswith(">") for ln in p_lines)
        seen_ids.add("preamble")
        sections.append({
            "sec_id": "preamble",
            "heading": "(preamble)",
            "heading_level": 0,
            "line_start": 1,
            "line_end": first_split,
            "word_count": _words(p_raw),
            "is_container_only": False,
            "is_drawer": False,
            "drawer_reason": None,
            "has_epigraph": has_epigraph,
            "visuals": _detect_visuals(p_lines, 1),
            "raw_text": p_raw,
        })

    # Build all remaining sections
    in_appendix = False
    cur_h2_num = ""
    for s_idx, (start_pos, lvl, ctitle) in enumerate(split_points):
        end_pos = split_points[s_idx + 1][0] if s_idx + 1 < len(split_points) else total_lines
        s_lines = raw_lines[start_pos:end_pos]
        s_raw = "".join(s_lines)
        # Locate actual heading line index inside s_lines (may be >0 if preceded by bound :::directive)
        h_rel_idx = next((ri for ri, sl in enumerate(s_lines) if re.match(r"^#{1,4}\s+", sl.strip())), 0)
        body_after_heading = "".join(s_lines[h_rel_idx + 1 :]).strip()
        is_container_only = (body_after_heading == "" or body_after_heading == "---")

        if lvl == 2:
            m_h2 = re.match(r"^(\d+(?:\.\d+)*)\b", ctitle)
            cur_h2_num = m_h2.group(1) if m_h2 else ""
            if APPENDIX_HEADING_RE.search(ctitle):
                in_appendix = True
            else:
                in_appendix = False

        sec_id = _make_sec_id(ctitle, lvl, cur_h2_num, seen_ids)
        wc = _words(s_raw)
        list_items = _list_item_count(body_after_heading)
        is_numbered_teaching = bool(re.match(r"^\d+(?:\.\d+)*\.?\s+", ctitle))
        has_teaching_directive = bool(TEACHING_DIRECTIVE_RE.search(body_after_heading))

        is_drawer = False
        drawer_reason = None
        if in_appendix or APPENDIX_HEADING_RE.search(ctitle):
            is_drawer = True
            drawer_reason = "Appendix / verification receipt / source reading ledger"
        elif (
            ROUTING_HEADING_RE.search(ctitle)
            and not is_numbered_teaching
            and not has_teaching_directive
            and list_items >= 6
        ):
            is_drawer = True
            drawer_reason = f"Out-of-scope routing catalog ({list_items} items, {wc}w)"

        sections.append({
            "sec_id": sec_id,
            "heading": ctitle,
            "heading_level": lvl,
            "line_start": start_pos + 1,
            "line_end": end_pos,
            "word_count": wc,
            "is_container_only": is_container_only,
            "is_drawer": is_drawer,
            "drawer_reason": drawer_reason,
            "has_epigraph": False,
            "visuals": _detect_visuals(s_lines, start_pos + 1),
            "raw_text": s_raw,
        })

    # Verify byte-for-byte roundtrip integrity
    if hashlib.sha256("".join(s["raw_text"] for s in sections).encode("utf-8")).hexdigest() != source_sha256:
        raise RuntimeError("INTERNAL ERROR: pre_split roundtrip hash mismatch!")

    # Build lightweight line-numbered view (body only; drawers stubbed cleanly)
    numbered_lines: list[str] = []
    for sec in sections:
        if sec["is_drawer"]:
            numbered_lines.append(
                f"[DRAWER EXTRACTED AUTOMATICALLY — sec_id={sec['sec_id']} ({sec['line_start']}..{sec['line_end']}, {sec['word_count']}w): {sec['drawer_reason']}]\n"
            )
            continue
        numbered_lines.append(f"=== SECTION sec_id={sec['sec_id']} | heading={sec['heading']} | lines={sec['line_start']}..{sec['line_end']} ===\n")
        sec_lines = sec["raw_text"].splitlines()
        for offset, content in enumerate(sec_lines):
            lno = sec["line_start"] + offset
            numbered_lines.append(f"L{lno:04d}: {content}\n")

    numbered_text = "".join(numbered_lines)

    baseline_path_str = ""
    if run_dir is not None:
        run_dir = run_dir.resolve()
        (run_dir / "baseline").mkdir(parents=True, exist_ok=True)
        baseline_copy = run_dir / "baseline" / source_path.name
        shutil.copy2(source_path, baseline_copy)
        baseline_path_str = str(baseline_copy)

    result = {
        "schema_version": "0.7",
        "source_path": str(source_path),
        "baseline_snapshot": baseline_path_str,
        "source_sha256": source_sha256,
        "eol": "\\r\\n" if eol == "\r\n" else "\\n",
        "total_lines": total_lines,
        "total_words": _words(text),
        "drawer_words": sum(s["word_count"] for s in sections if s["is_drawer"]),
        "body_words": sum(s["word_count"] for s in sections if not s["is_drawer"]),
        "sections_total": len(sections),
        "drawer_sections": [s["sec_id"] for s in sections if s["is_drawer"]],
        "visuals_total": sum(len(s["visuals"]) for s in sections if not s["is_drawer"]),
        "sections": sections,
    }

    if run_dir is not None:
        (run_dir / "pre_split.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        (run_dir / "source_numbered.md").write_text(numbered_text, encoding="utf-8")

    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Stage-0 Pre-Split: freeze baseline, detect drawers/visuals, emit line-numbered body.")
    ap.add_argument("source_md", help="Path to original Markdown document (read-only)")
    ap.add_argument("--run-dir", required=True, help="Output run directory")
    args = ap.parse_args()

    res = pre_split_document(Path(args.source_md), Path(args.run_dir))
    print(
        f"Pre-split complete: {res['sections_total']} sections ({res['total_words']}w total: "
        f"{res['body_words']}w body + {res['drawer_words']}w auto-drawer), "
        f"{res['visuals_total']} L2 visuals detected, eol={res['eol']} -> {args.run_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
