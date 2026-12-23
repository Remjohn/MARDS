# Editing POD v0.7.2 — Sparse Information Compiler

**Distill first. Compile the object tree. Partition context. Rewrite only what changed.**

Editing POD v0.7.2 replaces slow, conservative inline paragraph patching (v0.5/v0.6) with a fast, 3-stage **Sparse Information Compiler (`Model -> Partition -> Write & Audit`)** aligned with transformer behavioral physics:

- **Physical context isolation beats negative prompts:** Instead of handing a 5,900-word draft to an editor and warning it not to repeat other sections, `scripts/compile_tree.py` excises `DROP_ECHO` lines and builds disjoint per-section Markdown packets (`packets/sec_<id>.md`). Tokens absent from a writer's context window cannot be echoed.
- **Section-span ownership eliminates multi-paragraph thrashing:** Each atomic `Contribution` owns one `home_section` + `clay_lines` span, keeping multi-paragraph stories, opening hooks, and callouts intact automatically.
- **Byte-perfect `verbatim_quote_cluster` hydration:** Stage 1 emits compact line spans (`[25, 34]`); Python slices the exact original prose into `object_tree.compiled.json` with zero LLM copy tokens and 100% Founder Voice fidelity.
- **Python Auto-Passthrough for clean sections:** Any section with zero outgoing drops, merges, distinct trims, or visual collisions bypasses the LLM completely and copies byte-for-byte into `drafts/sec_<id>.md` (0 tokens spent).
- **Non-compensatory 5-Test CRA + Dual Final Audit:** Every cross-section occurrence is scored on `Novelty`, `Depth`, `Function`, `Dependency`, and `Actionability` (`YES | NO | UNCERTAIN`). `validate_audit.py` fails closed unless **100% of protected contributions survive** AND **`residual_unjustified == 0`** in `cra_final.jsonl`.

## Pipeline Architecture

```text
source.md
  -> [Stage 0] scripts/pre_split.py         (freeze SHA-256, auto-extract L4 drawers, detect L2 visuals & ASCII boxes, emit source_numbered.md)
  -> [Stage 1] Subagent 1 (T1)              (model concepts, atomic contributions, flat required_facts, 5-Test CRA -> object_tree.json)
  -> [Gate 1]  scripts/compile_tree.py      (enforce CRA rules, hydrate verbatim_quote_cluster, write cra_initial.jsonl, emit disjoint packets + Auto-Passthrough)
  -> [Stage 2] Subagent 2 (T2, parallel)    (rewrite ONLY REWRITE sections from single-source packets + verbatim clay -> drafts/sec_<id>.md)
  -> [Gate 2]  scripts/assemble_doc.py      (stitch passthrough + drafts -> candidate.md + drawer.md + diff + word_accounting.json) + doc_lint.py
  -> [Stage 3] Subagent 3 (T3, read-only)   (100% protected survival + Final CRA pass -> verification_report.json + cra_final.jsonl)
  -> [Gate 3]  scripts/validate_audit.py    (fail-closed survival + fact-token sweep + residual_unjustified == 0; names exact failing_sections on retry)
```

## Package Layout

```text
editing-pod-v0.7.2/
  README.md
  CHANGELOG.md
  spec/
    Architecture_v0.7.md          Core design, transformer physics, and 3-stage contract
    Contribution_Schema_v0.7.md   Contribution object schema, lexicographic ranking, 5-Test CRA matrix
    Research_Findings.md          Historical research findings (preserved untouched)
    Pilot_Chapter2_Map_Audit.md   Historical pilot audit (preserved untouched)
  prompts/
    T1-model-and-cra.md           Stage 1: Information Modeler & 5-Test CRA
    T2-sparse-writer.md           Stage 2: Clay-Anchored Sparse Section Writer
    T3-dual-audit.md              Stage 3: Dual Final Auditor (Survival + Final CRA)
    CHAT_ORCHESTRATION_PROMPT.md  Zero-API drop-in prompt for coding-plan chats
  scripts/
    pre_split.py                  Stage 0 deterministic pre-splitter, drawer extractor & ASCII/table detector
    compile_tree.py               Gate 1 CRA enforcer, quote hydrator, packet partitioner & auto-passthrough
    assemble_doc.py               Gate 2 deterministic assembler, EOL preserver, diff & word accounting
    validate_audit.py             Gate 3 dual-audit validator (100% survival + residual CRA == 0)
    doc_lint.py                   Deterministic text linter, red-flag scanner & anchor checker
    fill_prompt.py                Zero-empty-slot prompt filler
  examples/
    manual01_sec1_slice.md        Extracted Section 1 (1.1-1.9, 2,750w) of Operation Cavalier Manual 01
    synthetic_5test_benchmark.md  400-word 5-Test CRA synthetic benchmark fixture
    sample_object_tree.json       Working Stage 1 object_tree.json for the synthetic benchmark
  tests/
    test_pod_v072.py              Automated unit and end-to-end pipeline verification suite
```

## Quick Start (Zero Dependencies, Python 3.10+)

```bash
# 1. Verify all automated tests locally
python -m unittest discover -s editing-pod-v0.7.2/tests -v

# 2. Run Stage 0 on the Manual 01 Section 1 test slice
python editing-pod-v0.7.2/scripts/pre_split.py   editing-pod-v0.7.2/examples/manual01_sec1_slice.md   --run-dir scratch/editing-pod-runs/manual01-sec1-v0.7.2-01
```

Then paste `prompts/CHAT_ORCHESTRATION_PROMPT.md` into your coding-plan chat.
