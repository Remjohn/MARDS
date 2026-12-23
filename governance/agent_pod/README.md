# MARDS Data Refinement POD

## Eight reference responsibilities

Chapter 13 defines eight responsibilities, not eight mandatory AI headcounts:

**Deterministic infrastructure:** Mapper, Ledger Steward, Coordinator and Planner. Chapter 13 specifically describes these as L0 code roles; the Planner performs context partitioning as a deterministic/zero-token pass-through where applicable.

**Bounded worker roles:** Auditor, Classifier/Structurer, Executor/Synthesizer and Verifier. These may be AI workers or other bounded implementations according to the task.

## Role selection
- Mapper and Ledger Steward are the process backbone.
- Coordinator is used when work requires DAG scheduling, bounded fan-out, context resets or escalation. It has zero approval authority.
- Do not instantiate every role for every task. Compose the smallest POD that covers the transformation risks.
- The Executor and Verifier must be independent. The Verifier must not inherit the Executor's shared history.
- Only an authorized human can approve promotion into live authoritative state under the initial policy.

## Six-stage information refinement
`RAW_OBSERVATIONS -> STRUCTURED_DATA -> INTERPRETED_DATA -> QUALIFIED_DATA -> ACTIVATABLE_DATA -> ECOSYSTEM_FEEDBACK`.

Each transition must emit a receipt, preserve the original source, record state changes and keep Operational state distinct from Epistemic truth. See `roles.json` and `contracts/refinement-receipt.schema.json`.
