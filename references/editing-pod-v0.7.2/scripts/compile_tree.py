#!/usr/bin/env python3
"""Editing POD v0.7.2 — Gate 1: Contribution Tree Compiler, Quote Hydrator & Context Partitioner.

Pure structural & decision-table enforcement (zero semantic guessing):
1. Validates Stage 1 `object_tree.json` against `pre_split.json` and the frozen source:
   - Single `home_section` per Contribution (section-span ownership; multi-paragraph stories stay intact).
   - Rejects non-visual same-section continuation cuts (`SAME_SECTION_CONTINUATION_VIOLATION`).
   - Enforces non-compensatory 5-Test CRA disposition rules (a `5x NO` echo CANNOT silently become KEEP).
   - Verifies line spans (`clay_lines`, `line_span`) and optional `evidence_quote` verbatim in source.
2. Hydrates byte-perfect `verbatim_quote_cluster` directly inside each Contribution object
   in `object_tree.compiled.json` (zero LLM copy tokens, 100% Founder Voice fidelity).
3. Emits machine-verifiable `cra_initial.jsonl` and human-readable `tree_report.md`.
4. Physically partitions context into disjoint per-section Markdown packets (`packets/sec_<id>.md`):
   - Excises `DROP_ECHO` / `MERGE_INTO_HOME` / `POINTER` lines from secondary sections' clay so
     dropped tokens literally cannot enter the writer's attention window.
   - Routes `MERGE_INTO_HOME` verbatim clay into the canonical `home_section`'s packet.
   - **Auto-Passthrough:** Any section with zero outgoing drops/trims/collisions and zero incoming
     merges is copied byte-for-byte directly into `drafts/sec_<id>.md` (0 LLM tokens spent!).

Zero external dependencies (Python 3.10+ stdlib only).

Usage:
    python scripts/compile_tree.py <run_dir>/object_tree.json --run-dir <run_dir>
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CONTRIBUTION_KINDS = frozenset({
    "law", "rationale", "mechanism", "evidence", "exception",
    "instruction", "story", "boundary", "exclusion",
})
LAYERS = frozenset({
    "L0_FRAME", "L1_CANONICAL", "L2_VISUAL", "L3_ACTION", "L4_PROCESS_DRAWER",
})
ELEMENT_ROLES = frozenset({
    "canonical_owner", "progression_application", "mixed_nuance_carrier",
    "visual_mirror", "pure_echo", "contradiction",
})
DISPOSITIONS = frozenset({
    "KEEP_INTACT",
    "KEEP_DISTINCT_FUNCTION",
    "MERGE_INTO_HOME",
    "POINTER",
    "DROP_ECHO",
    "RESOLVE_VISUAL_COLLISION",
    "DEFER_CONTRADICTION",
    "DEFER_UNCERTAIN",
})
HIGH_SIGNAL_TOKEN_RE = re.compile(
    r"(?:\$\d[\d,.]*(?:/[a-zA-Z]+)?|\b\d+(?:[.,]\d+)?%|\b\d{3,}\b|\b(?:OP\d+|ASI\d+|TTT-\d+|HG-\d+|COG-\d+|INV-[A-Z0-9-]+|pass\^k|pass@1|501\(c\)\(6\))\b)"
)
L0_ORIENTATION_RE = re.compile(r"^\s*\*\*(?:Scan headline|Main message):\*\*", re.IGNORECASE | re.MULTILINE)
CRA_TESTS = ("novelty", "depth", "function", "dependency", "actionability")
CRA_VALUES = frozenset({"YES", "NO", "UNCERTAIN"})


def _norm(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", text).strip()


def _slice_lines(raw_lines: list[str], span: list[int]) -> str:
    """Slice 1-indexed inclusive [start, end] line span from raw_lines."""
    start, end = int(span[0]), int(span[1])
    return "".join(raw_lines[start - 1 : end]).rstrip("\r\n")


def _slice_multi_spans(raw_lines: list[str], spans: list[list[int]]) -> str:
    chunks = [_slice_lines(raw_lines, sp) for sp in spans]
    return "\n\n".join(c for c in chunks if c.strip())


def _normalize_facts(raw_facts: list[Any]) -> list[str]:
    out: list[str] = []
    for f in raw_facts or []:
        if isinstance(f, str) and f.strip():
            out.append(f.strip())
        elif isinstance(f, dict) and str(f.get("value", "")).strip():
            out.append(str(f["value"]).strip())
    return out


def _human_sec_ref(sec_id: str, secs_by_id: dict[str, dict[str, Any]]) -> str:
    """Return a clean human-readable section reference (never an ugly slug like §target-1-...)."""
    info = secs_by_id.get(sec_id) or {}
    heading = str(info.get("heading") or sec_id).strip()
    if re.match(r"^\d+(?:\.\d+)*$", sec_id):
        # Numbered section: e.g. §1.2 (1.2 Where SLOP Comes From...) -> strip duplicate leading number from heading
        short_h = re.sub(rf"^{re.escape(sec_id)}\.?\s*", "", heading).strip()
        return f"§{sec_id} ({short_h})" if short_h else f"§{sec_id}"
    return heading


def validate_and_compile_tree(
    tree: dict[str, Any],
    pre_split: dict[str, Any],
    source_text: str,
) -> dict[str, Any]:
    """Validate object_tree.json, enforce 5-Test CRA rules, hydrate verbatim_quote_cluster, and partition packets."""
    errors: list[str] = []
    raw_lines = source_text.splitlines(keepends=True)
    total_lines = len(raw_lines)
    norm_src = _norm(source_text)

    for k in ("schema_version", "document_id", "concepts", "contributions"):
        if k not in tree:
            errors.append(f"Missing top-level field '{k}'")
    if "elements" in tree:
        errors.append(
            "TOP_LEVEL_ELEMENTS_FORBIDDEN: 'elements' MUST NOT appear at the top level of object_tree.json; "
            "nest every CRA element inside its parent contribution's contributions[i]['elements'] array."
        )
    if "contradictions" in tree:
        errors.append(
            "TOP_LEVEL_CONTRADICTIONS_FORBIDDEN: 'contradictions' MUST NOT appear at the top level of object_tree.json; "
            "nest contradictions inside their parent contribution's contributions[i]['contradictions'] array."
        )
    if errors:
        return {"status": "SCHEMA_ERROR", "errors": errors}

    if tree.get("schema_version") != "0.7":
        errors.append(f"schema_version must be '0.7', got {tree.get('schema_version')!r}")

    secs_by_id = {s["sec_id"]: s for s in pre_split["sections"]}
    valid_body_secs = {s["sec_id"] for s in pre_split["sections"] if not s["is_drawer"] and not s["is_container_only"]}

    concept_ids: set[str] = set()
    for idx, c in enumerate(tree.get("concepts") or []):
        cid = c.get("concept_id")
        if not cid or cid in concept_ids:
            errors.append(f"concepts[{idx}]: invalid or duplicate concept_id {cid!r}")
        else:
            concept_ids.add(cid)

    contrib_ids: set[str] = set()
    compiled_contribs: list[dict[str, Any]] = []
    cra_records: list[dict[str, Any]] = []
    contradictions_all: list[dict[str, Any]] = []

    # Per-section routing tables for Context Partitioner
    sec_owned_contribs: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    sec_distinct_elems: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    sec_incoming_merges: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    sec_excised_spans: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    sec_visual_collisions: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    sec_deferred_notes: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}

    for idx, con in enumerate(tree.get("contributions") or []):
        con_id = con.get("contribution_id")
        if not con_id or con_id in contrib_ids:
            errors.append(f"contributions[{idx}]: invalid or duplicate contribution_id {con_id!r}")
            continue
        contrib_ids.add(con_id)

        if con.get("concept_id") not in concept_ids:
            errors.append(f"{con_id}: unknown concept_id {con.get('concept_id')!r}")
        if con.get("kind") not in CONTRIBUTION_KINDS:
            errors.append(f"{con_id}: invalid kind {con.get('kind')!r}")
        if not str(con.get("atomic_truth", "")).strip():
            errors.append(f"{con_id}: missing atomic_truth")

        home = con.get("canonical_home")
        if not isinstance(home, dict):
            errors.append(f"{con_id}: missing canonical_home object")
            continue
        home_sec = home.get("home_section")
        if home_sec not in valid_body_secs:
            errors.append(f"{con_id}: canonical_home.home_section {home_sec!r} is not a valid non-drawer body section ({sorted(valid_body_secs)})")
            continue

        clay_lines = home.get("clay_lines") or []
        if not isinstance(clay_lines, list) or not clay_lines:
            errors.append(f"{con_id}: canonical_home.clay_lines must be a non-empty list of [start, end] spans")
            continue

        home_s_info = secs_by_id[home_sec]
        bad_span = False
        for sp in clay_lines:
            if not (isinstance(sp, list) and len(sp) == 2 and isinstance(sp[0], int) and isinstance(sp[1], int)):
                errors.append(f"{con_id}: invalid clay_lines span {sp!r}")
                bad_span = True
                continue
            if sp[0] < 1 or sp[1] > total_lines or sp[0] > sp[1]:
                errors.append(f"{con_id}: clay_lines span {sp} out of bounds (1..{total_lines})")
                bad_span = True
            elif sp[0] < home_s_info["line_start"] or sp[1] > home_s_info["line_end"]:
                errors.append(
                    f"{con_id}: clay_lines {sp} falls outside home_section '{home_sec}' "
                    f"(L{home_s_info['line_start']}..L{home_s_info['line_end']})"
                )
                bad_span = True
        if bad_span:
            continue

        home_verbatim = _slice_multi_spans(raw_lines, clay_lines)
        norm_facts = _normalize_facts(con.get("required_facts") or [])
        protected = bool(con.get("protected", True))
        cluster_id = f"CRA-{con_id}"

        quote_cluster: list[dict[str, Any]] = [{
            "quote_id": f"Q-{con_id}-HOME",
            "section": home_sec,
            "line_spans": clay_lines,
            "role": "canonical_owner",
            "disposition": "CANONICAL_HOME",
            "owner_rank_reason": home.get("owner_rank_reason", ""),
            "verbatim_text": home_verbatim,
        }]

        # Register canonical owner in cra_initial.jsonl if this contribution has cross-section/visual elements
        elems = con.get("elements") or []
        if elems:
            cra_records.append({
                "schema_version": "0.7",
                "cluster_id": cluster_id,
                "contribution_id": con_id,
                "section": home_sec,
                "line_spans": clay_lines,
                "role": "canonical_owner",
                "canonical_owner": True,
                "overlap_with_owner": None,
                "unique_attributes": norm_facts,
                "incremental_tests": None,
                "disposition": "CANONICAL_HOME",
                "evidence_quote": home_verbatim[:240],
                "decision_reason": home.get("owner_rank_reason") or f"Canonical section owner ({home_sec}).",
            })

        # Validate & hydrate each non-canonical element
        hydrated_elems: list[dict[str, Any]] = []
        for e_idx, el in enumerate(elems, 1):
            eid = el.get("element_id") or f"EL-{con_id}-{e_idx}"
            esec = el.get("section")
            esp = el.get("line_span")
            layer = el.get("layer", "L1_CANONICAL")
            role = el.get("element_role")
            disp = el.get("disposition")
            tests = el.get("incremental_tests")
            uniq = [str(u).strip() for u in (el.get("unique_attributes") or []) if str(u).strip()]

            if esec not in valid_body_secs:
                errors.append(f"{con_id}/{eid}: invalid section {esec!r}")
                continue
            if not (isinstance(esp, list) and len(esp) == 2 and isinstance(esp[0], int) and isinstance(esp[1], int)):
                errors.append(f"{con_id}/{eid}: invalid line_span {esp!r}")
                continue
            if esp[0] < 1 or esp[1] > total_lines or esp[0] > esp[1]:
                errors.append(f"{con_id}/{eid}: line_span {esp} out of bounds (1..{total_lines})")
                continue
            es_info = secs_by_id[esec]
            if esp[0] < es_info["line_start"] or esp[1] > es_info["line_end"]:
                errors.append(
                    f"{con_id}/{eid}: line_span {esp} outside section '{esec}' "
                    f"(L{es_info['line_start']}..L{es_info['line_end']})"
                )
                continue
            if layer not in LAYERS:
                errors.append(f"{con_id}/{eid}: invalid layer {layer!r}")
                continue
            if role not in ELEMENT_ROLES:
                errors.append(f"{con_id}/{eid}: invalid element_role {role!r}")
                continue
            if disp not in DISPOSITIONS:
                errors.append(f"{con_id}/{eid}: invalid disposition {disp!r}")
                continue

            # Prevent v0.6.0's same-section continuation cutting bug
            if esec == home_sec and layer != "L2_VISUAL" and role != "visual_mirror" and disp in ("DROP_ECHO", "MERGE_INTO_HOME", "POINTER"):
                errors.append(
                    f"SAME_SECTION_CONTINUATION_VIOLATION: {con_id}/{eid} attempts '{disp}' on L1 prose inside its own "
                    f"home_section '{home_sec}'. Same-section paragraphs belong in canonical_home.clay_lines (only L2_VISUAL collisions are adjudicated inside home_section)."
                )
                continue

            # Validate 5-Test CRA Matrix
            if not isinstance(tests, dict) or set(tests.keys()) != set(CRA_TESTS):
                errors.append(f"{con_id}/{eid}: incremental_tests must contain exact keys {list(CRA_TESTS)}")
                continue
            bad_vals = [f"{k}={v!r}" for k, v in tests.items() if v not in CRA_VALUES]
            if bad_vals:
                errors.append(f"{con_id}/{eid}: invalid incremental_tests values {bad_vals} (allowed: YES, NO, UNCERTAIN)")
                continue

            # Optional verbatim evidence quote check
            ev_q = el.get("evidence_quote")
            if ev_q and _norm(ev_q) not in norm_src:
                errors.append(f"{con_id}/{eid}: evidence_quote not found verbatim in frozen source")
                continue

            # Non-compensatory deterministic CRA disposition rules
            yes_keys = {k for k, v in tests.items() if v == "YES"}
            unc_keys = {k for k, v in tests.items() if v == "UNCERTAIN"}

            if role == "contradiction" and disp != "DEFER_CONTRADICTION":
                errors.append(f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} has role='contradiction' so disposition must be DEFER_CONTRADICTION (got {disp})")
                continue
            if not yes_keys and not unc_keys:
                # 5x NO: MUST drop or resolve visual collision (never silently KEEP!)
                if disp not in ("DROP_ECHO", "RESOLVE_VISUAL_COLLISION"):
                    errors.append(
                        f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} scored 5x NO on incremental_tests; "
                        f"disposition must be DROP_ECHO or RESOLVE_VISUAL_COLLISION (cannot be {disp!r})"
                    )
                    continue
            elif yes_keys == {"dependency"} and not unc_keys:
                if disp not in ("POINTER", "DROP_ECHO"):
                    errors.append(
                        f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} has ONLY dependency=YES; "
                        f"disposition must be POINTER or DROP_ECHO (got {disp!r})"
                    )
                    continue
            elif not yes_keys and unc_keys:
                if disp not in ("DEFER_UNCERTAIN", "DEFER_CONTRADICTION"):
                    errors.append(
                        f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} has 0 YES and UNCERTAIN on {sorted(unc_keys)}; "
                        f"disposition must be DEFER_UNCERTAIN or DEFER_CONTRADICTION (got {disp!r})"
                    )
                    continue
            if disp in ("KEEP_INTACT", "KEEP_DISTINCT_FUNCTION"):
                if not yes_keys or not uniq:
                    errors.append(
                        f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} {disp} requires >=1 YES test AND >=1 unique_attribute"
                    )
                    continue
            if disp == "MERGE_INTO_HOME":
                if not uniq and tests["novelty"] != "YES":
                    errors.append(
                        f"CRA_DISPOSITION_VIOLATION: {con_id}/{eid} MERGE_INTO_HOME requires novelty=YES or non-empty unique_attributes"
                    )
                    continue

            el_verbatim = _slice_lines(raw_lines, esp)
            if disp == "DROP_ECHO" and L0_ORIENTATION_RE.search(el_verbatim):
                errors.append(
                    f"L0_ORIENTATION_DROP_FORBIDDEN: {con_id}/{eid} ({esec} L{esp[0]}..L{esp[1]}) attempts DROP_ECHO on "
                    "an authorized L0_FRAME dual-message header (**Scan headline:** / **Main message:**). "
                    "Use KEEP_INTACT (or section_compressions if over budget) instead of dropping the chapter's orientation frame."
                )
                continue
            el_hydrated = {**el, "element_id": eid, "unique_attributes": uniq, "verbatim_text": el_verbatim}
            hydrated_elems.append(el_hydrated)

            quote_cluster.append({
                "quote_id": f"Q-{con_id}-{e_idx}",
                "element_id": eid,
                "section": esec,
                "line_span": esp,
                "layer": layer,
                "role": role,
                "incremental_tests": tests,
                "unique_attributes": uniq,
                "disposition": disp,
                "writer_directive": el.get("writer_directive", ""),
                "verbatim_text": el_verbatim,
            })

            cra_records.append({
                "schema_version": "0.7",
                "cluster_id": cluster_id,
                "contribution_id": con_id,
                "element_id": eid,
                "section": esec,
                "line_span": esp,
                "layer": layer,
                "role": role,
                "canonical_owner": False,
                "canonical_owner_section": home_sec,
                "overlap_with_owner": el.get("overlap_with_owner", ""),
                "unique_attributes": uniq,
                "incremental_tests": tests,
                "disposition": disp,
                "evidence_quote": ev_q or el_verbatim[:240],
                "decision_reason": el.get("writer_directive") or f"CRA {disp} against owner §{home_sec}.",
            })

            # Populate Context Partitioner routing tables
            home_label = _human_sec_ref(home_sec, secs_by_id)
            if disp == "DROP_ECHO":
                sec_excised_spans[esec].append({
                    "line_span": esp,
                    "marker": f"[REMOVED ECHO of {con_id} — canonically owned by {home_label}]",
                    "contribution_id": con_id,
                    "disposition": disp,
                })
            elif disp == "POINTER":
                sec_excised_spans[esec].append({
                    "line_span": esp,
                    "marker": f"[REPLACE WITH 1-LINE POINTER to {home_label} ({con_id}): {el.get('writer_directive', 'reference canonical owner')}]",
                    "contribution_id": con_id,
                    "disposition": disp,
                })
            elif disp == "MERGE_INTO_HOME":
                sec_excised_spans[esec].append({
                    "line_span": esp,
                    "marker": f"[RELOCATED UNIQUE NUANCE OF {con_id} INTO {home_label} — DO NOT REPEAT HERE]",
                    "contribution_id": con_id,
                    "disposition": disp,
                })
                sec_incoming_merges[home_sec].append({
                    "from_section": esec,
                    "contribution_id": con_id,
                    "unique_attributes": uniq,
                    "writer_directive": el.get("writer_directive", f"Weave unique nuance from §{esec} cleanly into §{home_sec}."),
                    "verbatim_text": el_verbatim,
                })
            elif disp == "KEEP_DISTINCT_FUNCTION":
                sec_distinct_elems[esec].append({
                    "contribution_id": con_id,
                    "home_section": home_sec,
                    "line_span": esp,
                    "unique_attributes": uniq,
                    "overlap_with_owner": el.get("overlap_with_owner", ""),
                    "writer_directive": el.get("writer_directive", f"Keep ONLY the distinct application; drop base re-explanation owned by §{home_sec}."),
                })
            elif disp == "RESOLVE_VISUAL_COLLISION":
                sec_visual_collisions[esec].append({
                    "contribution_id": con_id,
                    "line_span": esp,
                    "layer": layer,
                    "writer_directive": el.get("writer_directive", "Keep EITHER the concise L2 visual OR the prose explanation—never repeat identical bullets/cells in both."),
                    "verbatim_text": el_verbatim,
                })
            elif disp in ("DEFER_CONTRADICTION", "DEFER_UNCERTAIN"):
                sec_deferred_notes[esec].append({
                    "contribution_id": con_id,
                    "element_id": eid,
                    "line_span": esp,
                    "disposition": disp,
                    "note": el.get("writer_directive") or el.get("overlap_with_owner") or "Retain exact wording unchanged pending human review.",
                })

        # Contradictions attached to this contribution
        for ctr in con.get("contradictions") or []:
            if ctr.get("disposition") != "DEFER_CONTRADICTION":
                errors.append(f"{con_id}: contradiction {ctr.get('contradiction_id')!r} must have disposition='DEFER_CONTRADICTION'")
                continue
            contradictions_all.append({**ctr, "contribution_id": con_id})
            for csec in ctr.get("sections") or []:
                if csec in sec_deferred_notes:
                    sec_deferred_notes[csec].append({
                        "contribution_id": con_id,
                        "disposition": "DEFER_CONTRADICTION",
                        "note": f"Contradiction {ctr.get('contradiction_id')}: '{ctr.get('claim_a')}' vs '{ctr.get('claim_b')}' — keep this section's stated claim verbatim.",
                    })

        compiled_con = {
            "contribution_id": con_id,
            "concept_id": con.get("concept_id", ""),
            "kind": con.get("kind", ""),
            "protected": protected,
            "atomic_truth": con.get("atomic_truth", ""),
            "required_facts": norm_facts,
            "canonical_home": {**home, "verbatim_text": home_verbatim},
            "elements": hydrated_elems,
            "verbatim_quote_cluster": quote_cluster,
            "dependencies": con.get("dependencies") or [],
            "contradictions": con.get("contradictions") or [],
        }
        compiled_contribs.append(compiled_con)
        sec_owned_contribs[home_sec].append(compiled_con)

    # Structural Guard 1: Visual-mirror self-ownership conflict
    # If an L2_VISUAL table/diagram receives >=2 `visual_mirror` elements from OTHER contributions,
    # no standalone contribution may claim that exact table as its canonical_home (adjudicate via RESOLVE_VISUAL_COLLISION).
    for c in compiled_contribs:
        c_home = c["canonical_home"]["home_section"]
        c_sec_info = secs_by_id[c_home]
        c_lines_set: set[int] = set()
        for sp in c["canonical_home"]["clay_lines"]:
            c_lines_set.update(range(sp[0], sp[1] + 1))
        for vis in c_sec_info.get("visuals") or []:
            v_range = set(range(vis["line_start"], vis["line_end"] + 1))
            # Check if this contribution's home lines sit inside/cover this L2 visual
            if c_lines_set and len(c_lines_set & v_range) >= max(2, len(v_range) // 2):
                other_mirrors: list[str] = []
                for other_c in compiled_contribs:
                    if other_c["contribution_id"] == c["contribution_id"]:
                        continue
                    for oel in other_c.get("elements") or []:
                        if oel.get("section") == c_home and oel.get("element_role") == "visual_mirror":
                            osp = oel["line_span"]
                            if set(range(osp[0], osp[1] + 1)) & v_range:
                                other_mirrors.append(f"{other_c['contribution_id']}/{oel['element_id']}")
                if len(other_mirrors) >= 2:
                    errors.append(
                        f"VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT: {c['contribution_id']} claims canonical_home on L2_VISUAL "
                        f"({c_home} L{vis['line_start']}..L{vis['line_end']}), while {len(other_mirrors)} other contributions "
                        f"({other_mirrors[:5]}) classify rows of that exact visual as visual_mirror. "
                        "Remove the self-owning summary-table contribution and adjudicate the table via RESOLVE_VISUAL_COLLISION."
                    )

    # Structural Guard 2: Excised DROP_ECHO vs required_facts contradiction
    # If section S excises lines via DROP_ECHO, no contribution homed in S may list a high-signal token in
    # `required_facts` that exists ONLY inside S's excised DROP_ECHO lines and NOWHERE in S's remaining clay.
    for sid in valid_body_secs:
        drop_spans = [ex["line_span"] for ex in sec_excised_spans[sid] if ex["disposition"] == "DROP_ECHO"]
        if not drop_spans:
            continue
        sec_info = secs_by_id[sid]
        excised_lnums: set[int] = set()
        for sp in drop_spans:
            excised_lnums.update(range(sp[0], sp[1] + 1))
        sec_lines = sec_info["raw_text"].splitlines()
        excised_txt = " ".join(
            sec_lines[off] for off in range(len(sec_lines)) if (sec_info["line_start"] + off) in excised_lnums
        ).lower()
        remaining_txt = " ".join(
            sec_lines[off] for off in range(len(sec_lines)) if (sec_info["line_start"] + off) not in excised_lnums
        ).lower()
        for c in sec_owned_contribs[sid]:
            for fact in c.get("required_facts") or []:
                for tok in HIGH_SIGNAL_TOKEN_RE.findall(fact):
                    ntok = tok.lower()
                    in_exc = (ntok in excised_txt) or (ntok.replace(",", "") in excised_txt.replace(",", ""))
                    in_rem = (ntok in remaining_txt) or (ntok.replace(",", "") in remaining_txt.replace(",", ""))
                    if in_exc and not in_rem:
                        errors.append(
                            f"EXCISED_REQUIRED_FACT_CONFLICT: {c['contribution_id']} (home §{sid}) lists token '{tok}' "
                            f"in required_facts ('{fact}'), but '{tok}' appears ONLY inside §{sid}'s excised DROP_ECHO lines "
                            "and nowhere in its remaining clay. Either remove that echoed fact from required_facts or keep the line."
                        )

    # Validate section-level optional compress_actions (e.g., L0 Overview agenda trim)
    sec_compress: dict[str, list[dict[str, Any]]] = {sid: [] for sid in valid_body_secs}
    for idx, ca in enumerate(tree.get("section_compressions") or []):
        if not isinstance(ca, dict):
            errors.append(f"section_compressions[{idx}]: must be an object with 'section' and 'directive'")
            continue
        csid = ca.get("section")
        if csid not in valid_body_secs:
            errors.append(f"section_compressions[{idx}]: invalid section {csid!r}")
            continue
        if ca.get("passthrough") is True or ("actions" in ca and isinstance(ca["actions"], list) and len(ca["actions"]) == 0):
            errors.append(
                f"NO_OP_SECTION_COMPRESSION: section_compressions[{idx}] ('{csid}') marks a clean section as passthrough/empty actions; "
                "OMIT clean sections from section_compressions so Python auto-passthroughs them with 0 LLM tokens."
            )
            continue
        directive = str(ca.get("directive") or "").strip()
        if not directive:
            errors.append(f"section_compressions[{idx}] ('{csid}'): missing non-empty 'directive'")
            continue
        sec_compress[csid].append({"section": csid, "directive": directive})

    if errors:
        return {"status": "VALIDATION_ERROR", "errors": errors}

    # ------------------------------------------------------------------
    # Build Disjoint Section Packets + Auto-Passthrough Decisions
    # ------------------------------------------------------------------
    section_plans: list[dict[str, Any]] = []
    packets_by_sec: dict[str, str] = {}
    passthrough_drafts: dict[str, str] = {}

    # Build compact 1-line external pointer catalog across all contributions
    all_pointer_entries = [
        (c["canonical_home"]["home_section"], c["contribution_id"], c["atomic_truth"])
        for c in compiled_contribs
    ]

    for sec in pre_split["sections"]:
        sid = sec["sec_id"]
        if sec["is_drawer"]:
            section_plans.append({
                "sec_id": sid, "heading": sec["heading"], "mode": "DRAWER",
                "word_count": sec["word_count"], "reason": sec["drawer_reason"],
            })
            continue
        if sec["is_container_only"]:
            section_plans.append({
                "sec_id": sid, "heading": sec["heading"], "mode": "CONTAINER_ONLY",
                "word_count": sec["word_count"], "reason": "Parent heading container with no body text.",
            })
            continue

        needs_rewrite = bool(
            sec_excised_spans[sid]
            or sec_incoming_merges[sid]
            or sec_distinct_elems[sid]
            or sec_visual_collisions[sid]
            or sec_compress[sid]
        )

        if not needs_rewrite:
            section_plans.append({
                "sec_id": sid, "heading": sec["heading"], "mode": "PASSTHROUGH",
                "word_count": sec["word_count"],
                "owned_contributions": [c["contribution_id"] for c in sec_owned_contribs[sid]],
                "deferred_count": len(sec_deferred_notes[sid]),
                "reason": "Clean section (0 echoes, 0 collisions, 0 incoming merges) — byte-identical Python passthrough.",
            })
            passthrough_drafts[sid] = sec["raw_text"]
            continue

        # Construct physically excised clay for section S:
        # Remove DROP_ECHO / MERGE_INTO_HOME / POINTER line spans so dropped tokens NEVER enter writer context!
        sec_lines = sec["raw_text"].splitlines(keepends=True)
        line_start = sec["line_start"]
        excised_by_line: dict[int, str] = {}
        skip_lines: set[int] = set()
        for ex in sec_excised_spans[sid]:
            s_ln, e_ln = ex["line_span"]
            excised_by_line[s_ln] = ex["marker"]
            for lno in range(s_ln, e_ln + 1):
                skip_lines.add(lno)

        clay_out: list[str] = []
        for off, ln_txt in enumerate(sec_lines):
            cur_lno = line_start + off
            if cur_lno in excised_by_line:
                clay_out.append(f"\n<!-- {excised_by_line[cur_lno]} -->\n\n")
            if cur_lno in skip_lines:
                continue
            clay_out.append(ln_txt)
        filtered_clay = "".join(clay_out).strip()

        # External pointer map (strictly 1-line human-readable labels of OTHER sections — zero external prose, zero raw slugs!)
        ext_pointers = [
            f"- **{_human_sec_ref(hsec, secs_by_id)}** (`{cid}`): {truth}"
            for hsec, cid, truth in all_pointer_entries
            if hsec != sid
        ]

        pkt_lines = [
            f"# Sparse Section Writer Packet — `sec_id: {sid}` ({sec['heading']})",
            "",
            f"- **Mode:** `REWRITE`  |  **Original Words:** {sec['word_count']}w  |  **Lines:** L{sec['line_start']}–L{sec['line_end']}",
            "- **Single Retrieval Source Rule:** Write ONLY from the owned truths, distinct applications, and verbatim clay below. Preserve the exact Markdown heading level/style and author Founder Voice DNA. Never invent facts.",
            "",
            "## 1. Contributions Owned by This Section (`CANONICAL_HOME` — 100% Must Survive)",
            "",
        ]
        if not sec_owned_contribs[sid]:
            pkt_lines.append("*(None — this section carries only distinct-function applications or framing.)*")
        else:
            for c in sec_owned_contribs[sid]:
                facts_str = "; ".join(f"`{f}`" for f in c["required_facts"]) if c["required_facts"] else "*(none listed)*"
                pkt_lines.append(f"- **`{c['contribution_id']}` ({c['kind']}, protected={c['protected']}):** {c['atomic_truth']}")
                pkt_lines.append(f"  - Required facts: {facts_str}")

        if sec_distinct_elems[sid]:
            pkt_lines += ["", "## 2. Distinct-Function Applications Kept Here (Strip Base Re-Explanation)", ""]
            for de in sec_distinct_elems[sid]:
                pkt_lines.append(
                    f"- **`{de['contribution_id']}` (owner: {_human_sec_ref(de['home_section'], secs_by_id)}):** Keep ONLY `{de['unique_attributes']}`. "
                    f"Directive: {de['writer_directive']}"
                )

        if sec_visual_collisions[sid]:
            pkt_lines += ["", "## 3. L2 Visual Collision Resolution (Keep Visual OR Prose — Never Both)", ""]
            for vc in sec_visual_collisions[sid]:
                pkt_lines.append(f"- **`{vc['contribution_id']}` (L{vc['line_span'][0]}–L{vc['line_span'][1]}):** {vc['writer_directive']}")

        if sec_compress[sid]:
            pkt_lines += ["", "## 3b. Layer Compression Directives", ""]
            for ca in sec_compress[sid]:
                pkt_lines.append(f"- {ca.get('directive', 'Compress cleanly to layer cap without losing core thesis.')}")

        if sec_deferred_notes[sid]:
            pkt_lines += ["", "## 4. Deferred Contradictions / Uncertainties (Preserve Verbatim)", ""]
            for dn in sec_deferred_notes[sid]:
                pkt_lines.append(f"- **`{dn['disposition']}` ({dn['contribution_id']}):** {dn['note']}")

        pkt_lines += [
            "",
            "## 5. Original Verbatim Clay for This Section (Dropped Echoes Already Excised)",
            "",
            "```markdown",
            filtered_clay,
            "```",
        ]

        if sec_incoming_merges[sid]:
            pkt_lines += ["", "## 6. Incoming Unique Nuances Relocated Here (`MERGE_INTO_HOME`)", ""]
            for im in sec_incoming_merges[sid]:
                pkt_lines.append(f"### From {_human_sec_ref(im['from_section'], secs_by_id)} (`{im['contribution_id']}`)")
                pkt_lines.append(f"- **Unique attributes to preserve:** `{im['unique_attributes']}`")
                pkt_lines.append(f"- **Directive:** {im['writer_directive']}")
                pkt_lines += ["```markdown", im["verbatim_text"], "```", ""]

        pkt_lines += [
            "",
            "## 7. External Pointer Index (Read-Only — Owned by OTHER Sections; Point Only, Never Re-Explain)",
            "",
        ] + (ext_pointers or ["- *(none)*"])

        packets_by_sec[sid] = "\n".join(pkt_lines) + "\n"
        section_plans.append({
            "sec_id": sid,
            "heading": sec["heading"],
            "mode": "REWRITE",
            "word_count": sec["word_count"],
            "packet_path": f"packets/sec_{sid}.md",
            "draft_path": f"drafts/sec_{sid}.md",
            "owned_contributions": [c["contribution_id"] for c in sec_owned_contribs[sid]],
            "excised_echoes": len(sec_excised_spans[sid]),
            "incoming_merges": len(sec_incoming_merges[sid]),
            "distinct_trims": len(sec_distinct_elems[sid]),
            "visual_collisions": len(sec_visual_collisions[sid]),
            "deferred_count": len(sec_deferred_notes[sid]),
        })

    compiled_tree = {
        "schema_version": "0.7",
        "document_id": tree["document_id"],
        "source_sha256": pre_split["source_sha256"],
        "concepts": tree["concepts"],
        "contributions": compiled_contribs,
        "contradictions": contradictions_all,
    }

    counts = {}
    for sp in section_plans:
        counts[sp["mode"]] = counts.get(sp["mode"], 0) + 1
    cra_disp_counts: dict[str, int] = {}
    for r in cra_records:
        if not r["canonical_owner"]:
            cra_disp_counts[r["disposition"]] = cra_disp_counts.get(r["disposition"], 0) + 1

    manifest = {
        "schema_version": "0.7",
        "document_id": tree["document_id"],
        "source_sha256": pre_split["source_sha256"],
        "summary": {
            "concepts_total": len(tree["concepts"]),
            "contributions_total": len(compiled_contribs),
            "protected_total": sum(1 for c in compiled_contribs if c["protected"]),
            "cross_section_elements_total": sum(len(c["elements"]) for c in compiled_contribs),
            "cra_dispositions": cra_disp_counts,
            "section_modes": counts,
            "contradictions_deferred": len(contradictions_all),
        },
        "sections": section_plans,
    }

    return {
        "status": "COMPILED_OK",
        "compiled_tree": compiled_tree,
        "cra_records": cra_records,
        "manifest": manifest,
        "packets_by_sec": packets_by_sec,
        "passthrough_drafts": passthrough_drafts,
    }


def render_tree_report(manifest: dict[str, Any], compiled_tree: dict[str, Any]) -> str:
    s = manifest["summary"]
    lines = [
        f"# Editing POD v0.7.2 — Compiled Object Tree & Partition Report (`{manifest['document_id']}`)",
        "",
        f"- **Concepts:** {s['concepts_total']}  |  **Contributions:** {s['contributions_total']} (protected: {s['protected_total']})",
        f"- **Cross-Section / Visual Elements Adjudicated:** {s['cross_section_elements_total']}  |  **CRA Dispositions:** `{json.dumps(s['cra_dispositions'])}`",
        f"- **Section Execution Modes:** `{json.dumps(s['section_modes'])}`  |  **Deferred Contradictions:** {s['contradictions_deferred']}",
        "",
        "## Section Partition Plan (PASSTHROUGH = 0 LLM Tokens)",
        "",
        "| Sec ID | Heading | Mode | Orig Words | Owned | Excised | Merges In | Visual Coll. |",
        "| --- | --- | --- | ---: | --- | ---: | ---: | ---: |",
    ]
    for sp in manifest["sections"]:
        owned = ", ".join(sp.get("owned_contributions") or []) or "-"
        lines.append(
            f"| `{sp['sec_id']}` | {sp['heading'][:44]} | **{sp['mode']}** | {sp['word_count']} | "
            f"{owned} | {sp.get('excised_echoes', 0)} | {sp.get('incoming_merges', 0)} | {sp.get('visual_collisions', 0)} |"
        )
    if compiled_tree.get("contradictions"):
        lines += ["", "## Deferred Contradictions (Surfaced for Human Decision)", ""]
        for ctr in compiled_tree["contradictions"]:
            lines.append(f"- **`{ctr.get('contradiction_id')}` ({ctr.get('sections')}):** `{ctr.get('claim_a')}` vs. `{ctr.get('claim_b')}`")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate object_tree.json, hydrate verbatim_quote_cluster, and partition section packets.")
    ap.add_argument("object_tree_json", help="Path to Stage 1 object_tree.json")
    ap.add_argument("--run-dir", required=True, help="Run directory containing pre_split.json")
    ap.add_argument("--source", default="", help="Optional explicit frozen source path")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).resolve()
    pre_split = json.loads((run_dir / "pre_split.json").read_text(encoding="utf-8"))
    src_path = Path(args.source) if args.source else Path(pre_split["baseline_snapshot"] or pre_split["source_path"])
    source_text = src_path.read_text(encoding="utf-8")
    tree = json.loads(Path(args.object_tree_json).read_text(encoding="utf-8"))

    res = validate_and_compile_tree(tree, pre_split, source_text)
    if res["status"] != "COMPILED_OK":
        print(f"ERROR ({res['status']}):", file=sys.stderr)
        for e in res["errors"]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    (run_dir / "object_tree.compiled.json").write_text(json.dumps(res["compiled_tree"], indent=2), encoding="utf-8")
    (run_dir / "cra_initial.jsonl").write_text(
        "\n".join(json.dumps(r) for r in res["cra_records"]) + ("\n" if res["cra_records"] else ""),
        encoding="utf-8",
    )
    (run_dir / "packet_manifest.json").write_text(json.dumps(res["manifest"], indent=2), encoding="utf-8")
    (run_dir / "tree_report.md").write_text(render_tree_report(res["manifest"], res["compiled_tree"]), encoding="utf-8")

    pkts_dir = run_dir / "packets"
    drafts_dir = run_dir / "drafts"
    pkts_dir.mkdir(parents=True, exist_ok=True)
    drafts_dir.mkdir(parents=True, exist_ok=True)

    for old_pkt in pkts_dir.glob("sec_*.md"):
        old_pkt.unlink()
    for sid, pkt_txt in res["packets_by_sec"].items():
        (pkts_dir / f"sec_{sid}.md").write_text(pkt_txt, encoding="utf-8")
    for sid, raw_txt in res["passthrough_drafts"].items():
        (drafts_dir / f"sec_{sid}.md").write_bytes(raw_txt.encode("utf-8"))

    sm = res["manifest"]["summary"]["section_modes"]
    print(
        f"COMPILED_OK: {res['manifest']['summary']['contributions_total']} contributions hydrated -> "
        f"section_modes={sm} | packets={len(res['packets_by_sec'])}, passthrough={len(res['passthrough_drafts'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
