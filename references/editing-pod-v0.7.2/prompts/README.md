# Editing POD v0.7.2 Prompts

Three isolated prompt templates plus one zero-API coding-plan orchestration prompt:

| File | Stage | Fresh Subagent Role |
| --- | --- | --- |
| `T1-model-and-cra.md` | Stage 1 | Information Modeler & 5-Test CRA (`source_numbered.md` -> `object_tree.json`) |
| `T2-sparse-writer.md` | Stage 2 | Clay-Anchored Sparse Section Writer (`packets/sec_<id>.md` -> `drafts/sec_<id>.md`) |
| `T3-dual-audit.md` | Stage 3 | Dual Final Auditor (`object_tree.compiled.json` + `candidate.md` -> `verification_report.json` + `cra_final.jsonl`) |
| `CHAT_ORCHESTRATION_PROMPT.md` | Orchestration | Ready-to-paste zero-API workflow for coding-plan chats |

Fill any template deterministically with `scripts/fill_prompt.py`, which refuses to run if any slot is empty.
