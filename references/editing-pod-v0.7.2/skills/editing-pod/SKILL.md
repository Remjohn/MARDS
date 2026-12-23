---
name: editing-pod
description: "Runs Editing POD v0.7.2 Sparse Information Compiler (Model -> Partition -> Write & Audit) on Markdown documents using 3 isolated subagent passes (T1 Model & 5-Test CRA -> T2 Sparse Section Writer -> T3 Dual Final Audit) and 4 deterministic Python gates (pre_split.py, compile_tree.py, assemble_doc.py, validate_audit.py). Use when asked to run the editing pod, compress/distill a chapter or manual, or edit a document while preserving 100% of protected contributions and Founder Voice DNA."
version: 0.7.2
---

# Editing POD v0.7.2 — Sparse Information Compiler

**Pack root:** `editing-pod-v0.7.2/`  |  **Schema:** `0.7`  |  **Authority:** `final_delivery_only` (standing task authorization; `final_user_review: pending` until user reviews final output)

## Core Architecture

1. **Safe drawer & directive boundaries (`pre_split.py`):** Protects numbered teaching subsections and `:::axiom`/`:::story` blocks from false drawer exile, binds preceding `:::<directive>` fences to their following heading, and keeps frontmatter + H1 + opening `:::context` unified in `preamble`.
2. **Zero-waste `KEEP_INTACT` & graph consistency (`compile_tree.py`):** Clean occurrences marked `KEEP_INTACT` stay 0-token `PASSTHROUGH` (`KEEP_DISTINCT_FUNCTION` triggers `REWRITE`); enforces `L0_ORIENTATION_DROP_FORBIDDEN`, `VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT`, and `EXCISED_REQUIRED_FACT_CONFLICT`.
3. **Section-span canonical ownership:** Every `Contribution` owns one `home_section` + `clay_lines` span (`SAME_SECTION_CONTINUATION_VIOLATION` rejects within-section story chopping).
4. **Fail-closed 5-Test CRA + Dual Final Audit (`validate_audit.py`):** Requires 100% protected contribution survival, balanced `:::` directives across `candidate.md` and `drawer.md`, deterministic fact-token coverage, `residual_unjustified == 0` in `cra_final.jsonl`, zero `RAW_SLUG_LEAK_DETECTED`, and zero `DUPLICATE_PARENTHETICAL_EXPANSION`.

## Pipeline (Execute Strictly in Order — No Manual Prose Edits by Orchestrator)

### Step 0 — Deterministic Pre-Split (Python)
```bash
python editing-pod-v0.7.2/scripts/pre_split.py "<SOURCE>" --run-dir "<RUN_DIR>"
```
Freezes SHA-256, safely extracts `L4` drawers/appendices, detects `L2_VISUAL` tables/Mermaid/ASCII boxes, and emits `<RUN_DIR>/source_numbered.md`.

### Step 1 — Information Modeling & 5-Test CRA (Fresh Subagent 1 -> Gate 1)
- Spawn **one isolated subagent** using `editing-pod-v0.7.2/prompts/T1-model-and-cra.md` fed with `<RUN_DIR>/source_numbered.md` ONLY. Save output to `<RUN_DIR>/object_tree.json`.
- Run Gate 1 (hydrates `verbatim_quote_cluster`, enforces 5-Test CRA & graph consistency, emits disjoint packets & `KEEP_INTACT` passthroughs):
```bash
python editing-pod-v0.7.2/scripts/compile_tree.py "<RUN_DIR>/object_tree.json" --run-dir "<RUN_DIR>"
```
- If Gate 1 exits non-zero, fix `<RUN_DIR>/object_tree.json` and re-run until `COMPILED_OK` (exit `0`).

### Step 2 — Sparse Single-Source Section Writing (Fresh Subagent 2 -> Gate 2)
- Read `<RUN_DIR>/packet_manifest.json`. Skip `PASSTHROUGH`, `CONTAINER_ONLY`, and `DRAWER` sections.
- For each `mode == "REWRITE"` section, spawn an isolated subagent (in parallel if supported) using `editing-pod-v0.7.2/prompts/T2-sparse-writer.md` fed ONLY with `<RUN_DIR>/packets/sec_<sec_id>.md`. Save raw Markdown to `<RUN_DIR>/drafts/sec_<sec_id>.md`.
- Run Gate 2 (deterministic assembly + lint; report `doc_lint.py` outputs verbatim, do NOT hand-patch drafts):
```bash
python editing-pod-v0.7.2/scripts/assemble_doc.py --run-dir "<RUN_DIR>" --out-name "<OUT_NAME>" --verify-source "<SOURCE>"
python editing-pod-v0.7.2/scripts/doc_lint.py "<SOURCE>" "<RUN_DIR>/output/<OUT_NAME>.candidate.md"
python editing-pod-v0.7.2/scripts/doc_lint.py "<RUN_DIR>/output/<OUT_NAME>.candidate.md" --anchors
```

### Step 3 — Dual Final Audit (Fresh Subagent 3 -> Gate 3)
- Spawn **one fresh read-only subagent** using `editing-pod-v0.7.2/prompts/T3-dual-audit.md` over `<RUN_DIR>/object_tree.compiled.json`, `<RUN_DIR>/output/<OUT_NAME>.candidate.md`, and `<RUN_DIR>/output/<OUT_NAME>.drawer.md` (if present). Save `<RUN_DIR>/verification_report.json` and `<RUN_DIR>/cra_final.jsonl`.
- Run Gate 3:
```bash
python editing-pod-v0.7.2/scripts/validate_audit.py --run-dir "<RUN_DIR>" --candidate "<RUN_DIR>/output/<OUT_NAME>.candidate.md" --drawer "<RUN_DIR>/output/<OUT_NAME>.drawer.md"
```
- If Gate 3 exits non-zero (`AUDIT_FAILED`), re-run Step 2 ONLY for the `failing_sections` listed by `validate_audit.py` via fresh `T2` subagent(s), re-assemble, and re-verify until `AUDIT_PASSED` (exit `0`).

## References
- Drop-in chat prompt: `editing-pod-v0.7.2/prompts/CHAT_ORCHESTRATION_PROMPT.md`
- Architecture & schema: `editing-pod-v0.7.2/spec/Architecture_v0.7.md`, `editing-pod-v0.7.2/spec/Contribution_Schema_v0.7.md`
- Never overwrite, delete, publish, or send `<SOURCE>`. Deliver once with `final_user_review: pending`.
