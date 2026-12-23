# Existing Skill and POD Asset Audit — Initial

## Sources directly inspected

1. `docs/methodology/skill-composition-docs/SKILL_AUTHORING_GUIDE_V4.md` — 837 lines.
2. `editing-pod-v0.7.2/README.md`, `skills/editing-pod/SKILL.md`, `spec/Architecture_v0.7.md` and package layout.
3. Chapter 13, Sections 13.3–13.4, for POD composition and flat fan-out.

This is an initial targeted audit, **not** a complete audit of every skill file in the source archive. The source index identifies methodology paths; a complete skill inventory is assigned to WS-G.

## Disposition

| Asset | Initial disposition | Retain | Update / restrict |
|---|---|---|---|
| Skill Authoring Guide V4 | UPDATE | Skill-vs-agent distinction; skill folder convention; explicit IO, constraints, maturity, relations and testability | Replace OODA/persistent agent routing as the default execution model; revise orchestrator-centric routing, subagent assumptions and online-only migration rule; make procedures and machine contracts first-class |
| Editing POD v0.7.2 | RETAIN AS SPECIALIST DOCUMENT-TRANSFORMATION SKILL | Deterministic pre-split, source hashing, context partitioning, byte-preserving passthrough, parallel isolated writing, independent dual audit, targeted rework | Keep scoped to document editing/refinement; do not generalize its three subagents or final-delivery authority into all MARDS workflows |
| Chapter 13 Data Process Engineering | RETAIN AS POD GOVERNANCE SOURCE, RECONCILE WITH MARDS | Transformation-driven POD composition, six refinement states, mapper lineage, ledgers, receipts, flat coordinator-managed fan-out, independent verification | Resolve older agentic vocabulary at the application/runtime boundary; preserve role contracts without requiring persistent agents |

## New skill families to author or reconcile

- Authoring: module definitions, ADRs, schemas, plugin cards.
- Mapping: sources, module traceability, registry lineage.
- Planning: dependency graphs, epics, stories, work packets.
- Auditing: source authority, contradictions, duplicate concepts, schema drift.
- Reviewing: contract completeness, compatibility, architecture review.
- Building: code, schemas, registry validators, algorithms and plugins.
- Verifying: independent acceptance, integration tests, benchmarks and promotion checks.

These are capability families, not automatically separate agents. Each skill must declare scope, owner, inputs, outputs, dependencies, tool permissions, validation and failure/abstention behavior.

## Non-negotiable Chapter 13 rules captured

- Use only the roles justified by a transformation; eight roles are a reference catalogue, not fixed headcount.
- Mapper and Ledger Steward are mandatory process backbones.
- Coordinator has zero approval authority.
- Keep fan-out flat: `allow_nested_transformation_subagents: false`.
- Verifier is independent and does not inherit Executor history.
- Do not resolve material disagreement by majority vote alone.
