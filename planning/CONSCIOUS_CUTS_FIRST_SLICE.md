# Conscious Cuts — First Vertical Slice (Proposed)

## Goal

Prove that the shared MARDS intelligence can transform one real source-media input into one technically valid, editorially grounded video output with traceable decisions and independent verification. This is a proposed pilot, not a fully specified product requirement.

## Candidate pipeline

1. **Source intake (M02):** capture immutable media reference, fingerprint, metadata and permission/provenance record.
2. **Structured media facts (M02/M09/M12):** extract only required media facts and time spans; preserve source timestamps and uncertainty.
3. **Activation/semantic intent (M01/M05/M06/M07):** resolve approved intent, meaning and semantic invariants using source-linked evidence.
4. **Format/story plan (M17/M18):** compile a bounded short-form format plan and sequence intent.
5. **Scene execution capsule (M19):** bind only applicable approved recipes, functions, assets, constraints and measurement profile.
6. **Decision (M20):** generate feasible candidates, apply hard constraints first, evaluate approved preferences, record the decision and unresolved uncertainty.
7. **Edit program and render (M21):** produce a typed edit program and render through a selected adapter. Keep SceneGraph, VideoEditProgram, timeline representation and rendered media distinct.
8. **Verification and receipt (M22):** independently verify output against acceptance criteria; record source, transforms, versions, measurements, output and residual defects.

## Scope boundary

Do not attempt all video-editing features. Select one supported input type, one output format, one measurable editing objective and a small set of explicit constraints. Avoid implementing speculative taxonomies or all 244 primitives before the first workflow demonstrates a real consumer.

## Entry gates

- Module/source crosswalk approved for the exact capabilities used.
- Kernel/plugin invocation boundary contract approved.
- Required identity and evidence schemas validated.
- Normative preference entities are implemented only from approved sources, never from inference alone.

## Exit gates

- Real source media was used.
- The workflow produced a real output artifact.
- Every major transformation has a receipt and source lineage.
- Deterministic checks pass.
- Independent verifier reports pass/fail by criterion.
- At least one second, materially different source input is used to test generalization.
