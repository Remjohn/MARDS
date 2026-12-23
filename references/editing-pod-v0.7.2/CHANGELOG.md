# Changelog

## 0.7.2 — 2026-12-11

**Zero False Drawer Exiles, Balanced Directives, `KEEP_INTACT` Zero-Waste Passthrough & Graph Consistency Gates** (package `0.7.2`, record schema `0.7`):

- **Safe drawer detection & directive binding (`scripts/pre_split.py`):**
  - Prevented numbered teaching subsections or sections containing `:::axiom`/`:::story` blocks (e.g., Chapter 2 `2.2.4` + Hard Law 2.3) from ever being auto-exiled as routing drawers; routing catalogs now require explicit routing headings, non-numbered teaching status, zero `:::axiom`/`:::story` blocks, and `>= 6` list items.
  - Bound immediately preceding `:::<directive>` opening fences (e.g., `:::receipt`) to the heading that follows them so Stage 0 never splits an open directive across body and `.drawer.md`.
  - Measured H1 preamble offset *after* YAML frontmatter so frontmatter + H1 + opening `:::context` stay unified in `preamble`.
- **Zero-waste `KEEP_INTACT` disposition (`scripts/compile_tree.py` + `prompts/T1-model-and-cra.md`):** Separated verified clean occurrences (`KEEP_INTACT`, stays 0-token `PASSTHROUGH`) from occurrences needing prose trimming (`KEEP_DISTINCT_FUNCTION`, triggers `REWRITE`), cutting wasted no-op Stage-2 writer calls by ~60%.
- **Three pure graph-consistency guards in `scripts/compile_tree.py`:**
  - `L0_ORIENTATION_DROP_FORBIDDEN`: blocks accidental `DROP_ECHO` on `**Scan headline:**` / `**Main message:**` orientation headers.
  - `VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT`: blocks redundant `at a Glance` summary tables from minting standalone self-owning contributions while other contributions mark their rows as `visual_mirror`.
  - `EXCISED_REQUIRED_FACT_CONFLICT`: blocks listing an excised `DROP_ECHO` stat inside the same section's `required_facts` (prevents Stage 2 from writing dropped echoes back in).
- **Balanced `:::` directive verification (`scripts/validate_audit.py`):** Gate 3 verifies balanced `:::` directives across both `candidate.md` and `drawer.md`.
- **Clean zero-orchestrator-editing prompt (`prompts/CHAT_ORCHESTRATION_PROMPT.md`):** Removed post-lint orchestrator hand-patching instructions to preserve strict separation of duties.

## 0.7.1 — 2026-12-11

**Strict Gate-1 Enforcement, True Passthrough Speedup & Surface Hygiene Guards** (package `0.7.1`, record schema `0.7`):

- **Strict top-level schema gate (`scripts/compile_tree.py`):** Fails closed if `"elements"` or `"contradictions"` appear at the top level of `object_tree.json` instead of nested under `contributions[i]`, preventing empty `cra_initial.jsonl` and guaranteeing physical echo excision in Stage-2 packets. Fixed raw `KeyError` on missing `concept_id`/`atomic_truth`.
- **Clean `PASSTHROUGH` protection (`scripts/compile_tree.py` + `scripts/assemble_doc.py`):** Rejects no-op `section_compressions` entries (`passthrough: true` or empty `actions: []`) so untouched sections stay 0-token `PASSTHROUGH`. `assemble_doc.py` now cleanly honors minimal post-lint acronym expansions applied directly to a `PASSTHROUGH` draft without requiring hacky re-compilation.
- **Human-readable section labels (`scripts/compile_tree.py` + `prompts/T2-sparse-writer.md`):** External Pointer Index and excised markers now print clean titles/numbers (e.g., `§1.5 (Target 1: ...)`) rather than raw internal slugs (`§target-1-...`). Added anti-preview-bloat and exact numeric token rules to `T2`.
- **Compact JSON skeleton in `prompts/T1-model-and-cra.md`:** Embeds exact schema keys and enum values directly in `T1` to eliminate post-T1 schema patching overhead.
- **Surface hygiene guards (`scripts/validate_audit.py`):** Gate 3 now automatically rejects leaked raw internal slugs (`RAW_SLUG_LEAK_DETECTED`) and doubled parenthetical expansions (`DUPLICATE_PARENTHETICAL_EXPANSION`).

## 0.7.0 — 2026-12-11

**Sparse Information Compiler (`Model -> Partition -> Write & Audit`)** (package `0.7.0`, record schema `0.7`):

- **Replaced inline block patching with sparse section rewriting:** Retired `blocks.json` micro-fragmentation, `block_patches.json`, `apply_patches.py`, and multi-pass JSON bookkeeping in favor of 3 isolated passes (`T1` Model & CRA -> `T2` Clay-Anchored Sparse Writer -> `T3` Dual Final Audit) backed by 4 deterministic Python gates (`pre_split.py`, `compile_tree.py`, `assemble_doc.py`, `validate_audit.py`).
- **Section-span canonical ownership:** Every `Contribution` owns one `home_section` + `clay_lines` span. Same-section continuation cuts are rejected (`SAME_SECTION_CONTINUATION_VIOLATION`), ending the multi-paragraph story-chopping and 26-`UNC` thrash loop observed in v0.6.0.
- **Byte-perfect `verbatim_quote_cluster` hydration:** Stage 1 emits compact line spans and flat `required_facts` string lists; `compile_tree.py` hydrates exact verbatim quotes directly inside `object_tree.compiled.json` with zero LLM copy tokens.
- **Physical context partitioning + Python Auto-Passthrough:** `compile_tree.py` excises `DROP_ECHO`/`MERGE_INTO_HOME`/`POINTER` spans before building disjoint `packets/sec_<id>.md` files so absent tokens cannot be echoed, routes `MERGE_INTO_HOME` clay into canonical home packets, and copies clean untouched sections byte-for-byte directly into `drafts/sec_<id>.md` (0 LLM tokens).
- **First-class 5-Test CRA + Dual Final Audit:** Enforces non-compensatory `Novelty / Depth / Function / Dependency / Actionability` (`YES | NO | UNCERTAIN`) disposition rules in `compile_tree.py` (emitting `cra_initial.jsonl`), and requires `validate_audit.py` to confirm **100% protected contribution survival** + deterministic fact-token sweep + **`residual_unjustified == 0`** in `cra_final.jsonl`.
- **ASCII-box visual detection & epigraph exemption:** `pre_split.py` detects Markdown tables, Mermaid diagrams, and fenced/unfenced ASCII/Unicode boxes (`+---+`, `\+---+`, `┌───┐`) as `L2_VISUAL`, auto-extracts `L4` Appendices and `>6`-item routing catalogs, and handles bold/escaped headings (`### **1.1 ...**`).
- **Built-in benchmarks:** Bundled `examples/manual01_sec1_slice.md` (Section 1 of Manual 01) and `examples/synthetic_5test_benchmark.md` + `examples/sample_object_tree.json` covering all 5 CRA acceptance tests, ASCII collisions, contradictions, and auto-drawers.
