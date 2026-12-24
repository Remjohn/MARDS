# OWNER-DECISION-0001 — 22-Module Catalogue as Owner-Approved Working Baseline

- **Decision ID:** `OWNER-DECISION-0001`
- **Date:** 2026-12-24
- **Decision type:** Owner instruction recorded from the alignment task
- **Status:** Approved — **owner-approved working baseline**
- **Authority:** Owner instruction supplied for this alignment task
- **Catalogue source:** `references/source_snapshots/docs__methodology__jit_video_editing_compiler__strategy__22_MODULE_ARCHITECTURE_KNOWLEDGE_SYSTEM_PROPOSAL.md`, section `# 3. The revised 22 canonical modules`
- **Source snapshot SHA-256:** `0ef0f46ad9ccda6848e10122a3d27a5a9551ad854f35aae5b36c6b433c85b60f`

## Decision

The revised 22-module catalogue (M01–M22) is the **owner-approved working baseline** for MARDS. It is the current scope for architecture, planning and implementation.

The MARDS derived catalogue uses `M01`–`M22` for the source catalogue's `Module 01`–`Module 22` entries. The preserved source snapshot is unchanged; these identifiers are the derived MARDS identifiers already used by the module manifests.

## Baseline catalogue

The six source layers and module assignments are preserved below. Each module has eight source-derived responsibilities, preserved in its referenced `module.json` manifest and module README. This decision does not rewrite those responsibilities.

### Layer 01 — Authoring: Blueprint & Intelligence Vault

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M01 | Activative Constitution, Governing Principles & Taste | `modules/M01/module.json` (8) |
| M02 | Source Truth, Evidence & Provenance Architecture | `modules/M02/module.json` (8) |
| M03 | Business Owner Identity DNA & Activative Brand Vault | `modules/M03/module.json` (8) |
| M04 | Context Premise, Local Town DNA & Amplification Research | `modules/M04/module.json` (8) |
| M05 | Matrix of Edging, Meaning Primitives & Edge Products | `modules/M05/module.json` (8) |
| M06 | Activative Intelligence & Psychological Role-Tension Architecture | `modules/M06/module.json` (8) |
| M07 | SDA: Semantic Discernment & Invariant Preservation | `modules/M07/module.json` (8) |
| M08 | Mood State Architecture & Audience Routing | `modules/M08/module.json` (8) |
| M09 | Activative Visual Semantics | `modules/M09/module.json` (8) |
| M10 | Activative Visual Narrative Engine | `modules/M10/module.json` (8) |
| M11 | T/V Somatic Routing & Sensory Experience Architecture | `modules/M11/module.json` (8) |
| M12 | Visual Attention Operators & Feature Contracts | `modules/M12/module.json` (8) |
| M13 | Visual Syntax Builder & Composition Intent | `modules/M13/module.json` (8) |
| M14 | Creative Subsystem Policy Registry | `modules/M14/module.json` (8) |
| M15 | SFL: Subliminal Function & Sensory Production Operator Registry | `modules/M15/module.json` (8) |
| M16 | Blueprint & Intelligence Vault / Scene Builder Architecture | `modules/M16/module.json` (8) |

### Layer 02 — Compilation: Activative & Creative Compilation

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M17 | Format Harness, Story Arc, Storybeat & Archetype Architecture | `modules/M17/module.json` (8) |
| M18 | Activative Compiler & Five-Layer Visual Compilation | `modules/M18/module.json` (8) |

### Layer 03 — Runtime: Scene Execution Capsules

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M19 | JIT Skill Compiler & Scene Execution Capsule Runtime | `modules/M19/module.json` (8) |

### Layer 04 — Intelligence: Deterministic Solver & Constrained AI

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M20 | Decision Engineering, Measurement & Dependency-Aware Solving | `modules/M20/module.json` (8) |

### Layer 05 — Execution: Scene Graph & Timeline Compiler

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M21 | Scene Graph, VideoEditProgram & Rendering Architecture | `modules/M21/module.json` (8) |

### Layer 06 — Verification: Trust, Evaluation & Governed Evolution

| Module | Canonical name | Source-derived responsibilities |
|---|---|---|
| M22 | Data Refinement POD, Verification & Governed Learning | `modules/M22/module.json` (8) |

## Scope and approval status

- **Module count:** 22
- **Current scope:** M01–M22
- **M23/M24:** Not in current scope. Do not create M23 or M24.
- **Baseline approval:** Owner-approved working baseline for architecture, planning and implementation.
- **Changeability:** Module boundaries may be refined through explicit, traceable change control; this is not a permanent freeze of architecture decisions.

Approval of the baseline does **not** imply that every module specification, dependency, interface, implementation or acceptance criterion is complete. The following statuses are tracked separately:

| Status dimension | Current state |
|---|---|
| Catalogue baseline approval | **Owner-approved working baseline** |
| Module-definition completeness | Pending per-module source reconciliation |
| Dependency reconciliation | Pending original/intermediate reconciliation |
| Contract/ontology approval | Pending individual review |
| Interface, registry and policy approval | Pending individual review |
| Implementation status | Not implemented |
| Independent verification | Pending |
| Production readiness | Not assessed |

## Open refinement and non-claims

- Reconcile each module's detailed ownership, contracts, consumers and acceptance evidence.
- Complete the original/intermediate/revised dependency crosswalk.
- Review individual contracts, ontologies, interfaces, registries and policies without treating their status as the catalogue's status.
- Later conversation passages that suggest renaming, expanding or postponing modules remain historical proposals. They are not silently incorporated into this baseline and require explicit change control.
- Do not claim that all 22 modules are fully specified, implemented, independently verified, production-ready, or permanently frozen.

## Change control

1. Submit a traceable change request with the source hash, rationale, affected module IDs, layer assignments, responsibilities and dependency impacts.
2. Obtain the required owner review and record an explicit supersession or migration record. Do not silently rename canonical IDs.
3. Update the relevant module manifest, catalogue, ADR and tests in the same change.
4. Preserve immutable source snapshots under `references/`; submit derived changes separately with source hash and rationale.

## Source history and navigation

The owner instruction is recorded directly in this task. The original proposal and its preserved snapshots remain unchanged. Historical labels such as “proposed” or requests to pause finalization describe earlier conversation states, not the current catalogue approval status; the current status is established by this decision record.

Related navigation:

- `planning/module-catalogue.json` — derived machine-readable baseline and status distinctions
- `planning/STATUS.md` — programme status and next gates
- `governance/source_authority/README.md` — source authority and remaining review gaps
- `docs/architecture/REPOSITORY_MAP.md` — architecture navigation
