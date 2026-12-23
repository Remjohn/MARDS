# Source intake register

## Newly supplied source files

| Source | Supplied artifact | Direct status | Handling |
|---|---|---|---|
| Preference & Decision Ontology Specification | `PREFERENCE_AND_DECISION_ONTOLOGY_SPECIFICATION_DRAFT(1).md` | Readable in full; PDO-SPEC-001 v0.1.0, proposed normative draft | Immutable snapshot copied to `references/decision_ontology/`; not ratified |
| Module 20 executable candidate | `mdrds_module20_v0.1.0(1).zip` | Archive integrity/readable; 62 entries, Python package, schemas, tests and feasibility evaluator | Original ZIP retained; extracted immutable snapshot under `references/module20_candidate/source/`; separate review notes added |

## Module 20 verification record

- Direct test run: 32 passed (`python -m pytest -q`).
- Static syntax compilation: passed.
- JSON Schema Draft 2020-12 meta-schema check: 38 of 38 schemas valid.
- Supplied `TEST_REPORT.txt` reports 28 passed; this differs from the direct run and is recorded as a source discrepancy.
- Verified scope is limited to the package's own contracts, schemas and feasibility evaluator.

## Intake rules

1. Preserve supplied source artifacts unchanged; record analysis separately.
2. Distinguish source presence, authority status, implementation status and verification status.
3. Do not silently normalize older MDRDS naming in immutable source snapshots; use MARDS for the new repository's working identity.
4. A candidate implementation does not become canonical merely because it has passing tests.
5. When a required source is missing or not inspectable, identify the exact gap and ask the owner to supply it; do not infer its contents from a filename or earlier summary.
