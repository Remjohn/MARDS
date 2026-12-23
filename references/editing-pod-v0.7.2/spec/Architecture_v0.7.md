# Editing POD v0.7.2 — Architecture Specification

## 1. Core Architectural Shift: Working With Transformer Physics

Previous inline-patching workflows (v0.3-v0.6) stacked audit lenses, preservation gates, and block-level JSON patch maps over a full-document context window. That architecture created three structural forces pushing agents toward conservatism and high latency:

1. **Asymmetric penalty gradient:** Preservation failures triggered loud rework while keeping redundant paragraphs passed quietly.
2. **Attention gravity over weak negative constraints:** Keeping other sections' prose inside the writer's context window caused attention heads to echo tokens despite `DO NOT REPEAT` prompts.
3. **Bookkeeping dilution:** Generating 350+ KB of intermediate block/occurrence/challenge JSON records displaced editorial judgment and inflated runtime.

Editing POD v0.7.2 aligns the operating environment with transformer behavior through **information partitioning**:

- **Model meaning first:** Stage 1 sees only a lightweight line-numbered body (`source_numbered.md`, drawers already removed, zero micro-block IDs).
- **Enforce decisions in code:** Gate 1 (`compile_tree.py`) compiles the object tree, validates 5-Test CRA rules, hydrates byte-perfect `verbatim_quote_cluster` entries, excises dropped echoes, and partitions the document into **disjoint single-source packets**.
- **Write from isolated clay:** Stage 2 writers receive ONLY their section's owned truths, verbatim original clay (with dropped echoes physically absent), relocated merge clay, and a 1-line read-only external pointer index.
- **Auto-passthrough for clean sections:** Sections needing zero structural change bypass Stage 2 completely in Python (0 LLM tokens, byte-identical voice preservation).
- **Dual Final Audit:** Stage 3 checks both **100% protected contribution survival** and **`residual_unjustified == 0`** across the whole assembled candidate; any failure triggers a targeted re-run of ONLY the named `failing_sections`.

## 2. Stage-by-Stage Execution Contract

| Stage | Executor | Inputs | Outputs | Hard Gate |
| --- | --- | --- | --- | --- |
| **Stage 0** | `scripts/pre_split.py` (Python) | `source.md` | `baseline/<src>`, `pre_split.json`, `source_numbered.md` | Byte-perfect roundtrip SHA-256; auto-extracts L4 drawers; detects L2 tables/Mermaid/ASCII boxes |
| **Stage 1** | Fresh Subagent 1 (`T1-model-and-cra.md`) | `source_numbered.md` | `object_tree.json` | Pure information modeling; zero prose editing |
| **Gate 1** | `scripts/compile_tree.py` (Python) | `object_tree.json`, `pre_split.json`, baseline | `object_tree.compiled.json`, `cra_initial.jsonl`, `packet_manifest.json`, `tree_report.md`, `packets/sec_*.md`, passthrough `drafts/sec_*.md` | Single `home_section` per contribution; non-compensatory 5-Test CRA rules; no same-section L1 continuation cuts; byte-perfect quote hydration |
| **Stage 2** | Fresh Subagent 2 (`T2-sparse-writer.md`, parallel per `REWRITE` section) | ONE `packets/sec_<id>.md` | `drafts/sec_<id>.md` | Single retrieval source; clay-anchored Founder Voice preservation |
| **Gate 2** | `scripts/assemble_doc.py` + `scripts/doc_lint.py` (Python) | `pre_split.json`, `packet_manifest.json`, `drafts/sec_*.md` | `output/<name>.candidate.md`, `output/<name>.drawer.md`, unified diff, `sc01/word_accounting.json` | Source SHA-256 unchanged; zero source overwrite; LF/CRLF preserved; 0 red flags; 0 broken anchors |
| **Stage 3** | Fresh Read-Only Subagent 3 (`T3-dual-audit.md`) | `object_tree.compiled.json`, `candidate.md`, `drawer.md` | `verification_report.json`, `cra_final.jsonl` | Independent check of 100% survival + whole-document residual CRA |
| **Gate 3** | `scripts/validate_audit.py` (Python) | `object_tree.compiled.json`, `verification_report.json`, `cra_final.jsonl`, `candidate.md` | `AUDIT_PASSED` or `AUDIT_FAILED` + `failing_sections` | 100% protected survival + deterministic fact-token sweep + `residual_unjustified == 0` + `final_user_review == "pending"` |

## 3. Source Safety and Authority Policy

- `human_interaction.mode`: `final_delivery_only` (zero mid-run approval pauses; `final_user_review` remains `pending` until the human responds).
- Original source files are strictly read-only; `assemble_doc.py` fails closed if any candidate or drawer output path resolves to the original source file or if the baseline SHA-256 drifts.
- Internal factual contradictions between sections are never silently guessed; they are marked `DEFER_CONTRADICTION`, preserved verbatim in each section, and surfaced in `tree_report.md` and `verification_report.json`.
