# MARDS — Engineering Bootstrap v0.1.3

**Working name (settled by owner):** **MARDS — Multidimensional Activation, Representation and Discernment System**.

This package initializes a new, independent engineering repository. It is a planning and code bootstrap built on the **owner-approved 22-module working baseline** (M01–M22). It is not a claim that the 22 modules or intelligence registries are implemented.

## What is included

- **Owner-approved 22-module working baseline** (M01–M22) as individual machine-readable manifests. See `governance/decisions/OWNER-DECISION-0001-22-module-baseline.md`.
- Initial repository layout and ownership boundaries.
- Chapter 13 Data Refinement POD role contracts and parallel workstreams.
- Kernel/plugin boundary specifications and JSON Schemas.
- Canonical identity, registry and algorithm contract starting points.
- Epic/story planning records and templates.
- Python starter package for contract validation and deterministic plugin metadata registration.
- Unit tests, project validator and CI workflow.
- A byte-preserved snapshot of the Conscious Cuts v7 HTML prototype.
- Source snapshots for the 16 Decision Science chapters, 13 Foundations chapters, Chapter 13, the 22-module proposal, skill authoring guide and Editing POD v0.7.2.

## Quick start

```bash
python -m unittest discover -s tests -v
python scripts/validate_project.py
```

Python 3.11+; runtime uses only the Python standard library. The test runner uses `unittest`. Tests load the `src/` package directly, so an editable install is not required for the initial test command.

## Naming decision

`MARDS` is a working name because **Multidimensional Activation, Representation and Discernment System** expresses the three central concerns and gives the intended initials. “Activative” remains valid in the existing domain vocabulary (for example, Activative Intelligence), but “Activation” is the more natural noun in the system name. The name is **settled** per owner decision.

## Current truth / non-claims

- The module manifests are extracted from the revised six-layer 22-module catalogue, which is the **owner-approved working baseline** (scope M01–M22). Their dependencies and detailed ownership still require cross-version reconciliation.
- The full repository archive contains all 16 Decision Science chapters, including Chapter 03 and Chapters 09–11, which are primary decision-ontology and preference sources.
- The existing kernel/plugin host has not been proven as a complete production execution spine. This bootstrap defines a contract boundary and a small metadata registry, not a finished production kernel.
- The 244 meaning primitives, SDA ontology, SFL functions, CS subsystem registry, Mood/T-V taxonomies and decision algorithms are not populated here. They must be extracted, reconciled, tested and promoted from their authoritative sources.
- The included prototype is preserved as an original HTML snapshot, not converted into a new frontend or connected to the runtime.

See `planning/STATUS.md`, `governance/source_authority/README.md`, `governance/source_authority/INTAKE_REGISTER.md` and `docs/architecture/ADR/` before extending the codebase.
