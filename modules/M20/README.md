# M20 — Decision Engineering, Measurement & Dependency-Aware Solving

**Layer:** 04 — Intelligence  
**Status:** Candidate slice available; source reconciliation and integration required  
**Implementation:** Partial v0.1.0 candidate exists; not integrated or production-approved

## Source-derived responsibility catalogue

- **Decision Classification** — Hard constraints, soft preferences and adaptive decisions.
- **Calibration Window** — Measure source media, confidence, available options and scene characteristics.
- **Selection Window** — Select from valid recipes, candidates, treatments and alternatives.
- **Adaptation Window** — Adjust the selected solution within approved ranges.
- **Measurement Ontology** — Canonical names, integer units, measurement methods, confidence and provenance.
- **Tolerance Profiles** — Critical, Controlled and Expressive profiles, including hard limits, sweet spots and target defaults.
- **Dependency-Aware Solving** — Resolve the dependencies between cropping, visibility, caption placement, negative space, animation and audio.
- **Constrained AI &amp; Decision Receipts** — Give small models only unresolved decisions, approved alternatives and typed output contracts.

## Candidate implementation now available

The owner-supplied Module 20 v0.1.0 package is preserved at `references/module20_candidate/`. It contains typed contracts, 38 JSON Schemas and a deterministic feasibility evaluator. It does **not** implement the full Module 20 responsibility set. See `references/module20_candidate/REVIEW_NOTES.md` for the precise implemented/deferred scope, direct verification and PDO-SPEC-001 crosswalk issues.

The supplied PDO-SPEC-001 v0.1.0 draft is preserved at `references/decision_ontology/`. It is proposed normative source material, not a ratified implementation contract.

## Required next work

1. Crosswalk this revised catalogue against original and intermediate 22-module versions.
2. Assign source specifications, standards, solutions and legacy assets.
3. Define module-owned contracts and consumers; avoid duplicate shared infrastructure.
4. Identify inputs, outputs, preconditions, postconditions, dependencies and measurements.
5. Define executable acceptance tests and integration proof.
