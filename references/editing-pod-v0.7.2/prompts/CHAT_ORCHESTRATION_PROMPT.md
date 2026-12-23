# Editing POD v0.7.2 — Zero-API Coding-Plan Chat Orchestration Prompt

Copy and paste this prompt into Claude Code, Codex, Cursor, or Antigravity.
Change only the four variables (`SOURCE`, `RUN_DIR`, `OUT_NAME`, `VOICE_CONTRACT`) per document or slice.
No external APIs, no external CLIs, and zero inline block-patching — **3 tight isolated passes** (~4-8 minutes on a ~2,500w slice; ~10-15 minutes on a full chapter).

```markdown
Run the Editing POD v0.7.2 Sparse Information Compiler (`Model -> Partition -> Write & Audit`) using native fresh subagents + local Python gates ONLY.
No external APIs, no external CLIs, no inline `block_patches.json`, and NO direct edits to `SOURCE`.

- PACK_DIR: `editing-pod-v0.7.2`
- SOURCE: `editing-pod-v0.7.2/examples/manual01_sec1_slice.md`
- RUN_DIR: `scratch/editing-pod-runs/manual01-sec1-v0.7.2-01`
- OUT_NAME: `Manual01_Sec1_Executive_Thesis`
- VOICE_CONTRACT: `Direct, authoritative operational manual voice; preserve concrete field numbers, equations, and metaphors; zero corporate filler.`

Standing authorization (`final_delivery_only` — DO NOT pause for mid-run approval; deliver once with `final_user_review: pending`):
- `authorization_ref`: `AUTH-V072-001`
- Preserve 100% of distinct reader contributions (every unique rule, mechanism, number, threshold, equation, boundary, exception, story, and action).
- Never modify, overwrite, delete, publish, or send `SOURCE`.
- Surface internal contradictions as `DEFER_CONTRADICTION` (keep each section's stated claim verbatim for human decision).

Execute these 4 steps strictly in order (do NOT read Python script source code unless a command exits non-zero):

### Step 0 — Deterministic Pre-Split (Python)
Run:
`python editing-pod-v0.7.2/scripts/pre_split.py "<SOURCE>" --run-dir "<RUN_DIR>"`

### Step 1 — Information Modeling & 5-Test CRA (Fresh Subagent 1 -> `compile_tree.py`)
Spawn ONE isolated subagent using `editing-pod-v0.7.2/prompts/T1-model-and-cra.md` fed with `<RUN_DIR>/source_numbered.md` ONLY.
Save its JSON output to `<RUN_DIR>/object_tree.json` (`schema_version: "0.7"`).

Then run Python Gate 1 (hydrates `verbatim_quote_cluster`, enforces 5-Test CRA rules, emits disjoint section packets, and auto-copies clean sections as `PASSTHROUGH`):
`python editing-pod-v0.7.2/scripts/compile_tree.py "<RUN_DIR>/object_tree.json" --run-dir "<RUN_DIR>"`

If Gate 1 exits non-zero, fix `<RUN_DIR>/object_tree.json` and re-run until `COMPILED_OK` (exit `0`).

### Step 2 — Sparse Single-Source Section Writing (Fresh Subagent 2 -> `assemble_doc.py` + `doc_lint.py`)
Read `<RUN_DIR>/packet_manifest.json`.
- Skip every `PASSTHROUGH`, `CONTAINER_ONLY`, and `DRAWER` section (Python already handled them with 0 LLM tokens).
- For EACH section marked `mode == "REWRITE"`, spawn an isolated fresh subagent using `editing-pod-v0.7.2/prompts/T2-sparse-writer.md` fed ONLY with `<RUN_DIR>/packets/sec_<sec_id>.md` (spawn these in parallel if your harness supports parallel subagents!).
- Save each writer's raw Markdown output directly to `<RUN_DIR>/drafts/sec_<sec_id>.md`.

Then run Python Gate 2 (deterministic assembly + lint):
1. `python editing-pod-v0.7.2/scripts/assemble_doc.py --run-dir "<RUN_DIR>" --out-name "<OUT_NAME>" --verify-source "<SOURCE>"`
2. `python editing-pod-v0.7.2/scripts/doc_lint.py "<SOURCE>" "<RUN_DIR>/output/<OUT_NAME>.candidate.md"`
3. `python editing-pod-v0.7.2/scripts/doc_lint.py "<RUN_DIR>/output/<OUT_NAME>.candidate.md" --anchors`
Report `doc_lint.py` outputs verbatim (do NOT hand-patch drafts in the orchestrator).

### Step 3 — Dual Final Audit (Fresh Subagent 3 -> `validate_audit.py`)
Spawn ONE fresh read-only subagent using `editing-pod-v0.7.2/prompts/T3-dual-audit.md` over `<RUN_DIR>/object_tree.compiled.json`, `<RUN_DIR>/output/<OUT_NAME>.candidate.md`, and `<RUN_DIR>/output/<OUT_NAME>.drawer.md` (if present).
Save its two outputs to:
- `<RUN_DIR>/verification_report.json`
- `<RUN_DIR>/cra_final.jsonl`

Then run Python Gate 3:
`python editing-pod-v0.7.2/scripts/validate_audit.py --run-dir "<RUN_DIR>" --candidate "<RUN_DIR>/output/<OUT_NAME>.candidate.md" --drawer "<RUN_DIR>/output/<OUT_NAME>.drawer.md"`

If Gate 3 exits non-zero (`AUDIT_FAILED`), re-run Step 2 ONLY for the specific `failing_sections` listed by `validate_audit.py` (never the whole document), re-assemble, and re-verify until `AUDIT_PASSED` (exit `0`).

Report back with ONLY:
1. Verbatim `<RUN_DIR>/tree_report.md` (showing PASSTHROUGH vs REWRITE counts and deferred contradictions)
2. Verbatim `doc_lint.py` comparison and `--anchors` output
3. Verbatim `<RUN_DIR>/sc01/word_accounting.json`
4. Verbatim `validate_audit.py` output (`AUDIT_PASSED`, protected count, `residual_unjustified=0`, `final_user_review=pending`)
```
