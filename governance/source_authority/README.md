# Source Authority and Gaps

## Source archive
- File: `codebase_full_jit_docs.zip`
- SHA-256: `f899195039d02b897e45409f54c35c65a58dba4ca07974d6dc07743b5e42a026`
- Entries: 7958
- The bootstrap snapshots selected foundational sources under `references/`. `references/source_file_index.csv` indexes every file in `docs/standards/` and `docs/methodology/modernized_methodologies/`, plus the key foundational sources.

## Authority rules
1. Preserve the 16 Decision Science chapters and 13 Foundations chapters as source material; reconcile their requirements rather than silently rewriting them.
2. The revised 22-module catalogue is the **working catalogue**, not a fully ratified module boundary/dependency model. Crosswalk original and intermediate versions.
3. Chapter 13 is the direct source for the eight Data Refinement POD responsibilities and transformation controls.
4. Standards and modernized methodologies require full content review before final architecture ratification. The index is not evidence that the files have been audited.
5. Existing application code, cards, schemas and prototype files are reusable candidates, not automatic architecture authority.

## Known source review and ratification gaps

1. **Decision ontology:** the full archive includes all 16 Decision Science chapters, with Chapter 03 and Chapters 09–11 as substantive ontology/preference sources. The owner has now also supplied the standalone `PREFERENCE_AND_DECISION_ONTOLOGY_SPECIFICATION_DRAFT.md` (PDO-SPEC-001 v0.1.0). It is preserved under `references/decision_ontology/`. Its source status is a proposed normative draft requiring architecture, domain-owner and HUMAN_COMMANDER review; it is not ratified. Complete its Stage 3 concept, authority, schema, representation, preference, decision-method, lifecycle and conformance crosswalks before implementation decisions.
2. **Module 20:** the revised 22-module proposal defines Module 20 as `Decision Engineering, Measurement & Dependency-Aware Solving`. The owner has now supplied a separate `mdrds_module20_v0.1.0.zip` candidate package, preserved under `references/module20_candidate/`. It directly implements a partial set of typed contracts and a deterministic feasibility evaluator. Its own README explicitly defers calibration, selection/ranking, optimization, dependency-aware scheduling, adaptation, decision receipts, persistence, workflow orchestration and model routing. Treat it as candidate implementation evidence, not the complete module or production canonical authority. The review notes record the executed test results and PDO crosswalk risks.
3. **Live authority verification:** the PDO draft itself requires rechecking current M0116, M0127, preference vault/ledger, JIT compiler and DecisionContext status against live canonical repositories. The Phase 0 compatibility findings remain provisional until those precise live sources are re-opened and crosswalked.

## Newly supplied artifacts

See `INTAKE_REGISTER.md` for exact source identities, review status and verification record. The Module 20 candidate reported 28 tests in its bundled report; a direct run in this environment passed 32 tests. Both facts are retained pending an owner-issued corrected candidate report.

## Inventory size
- `docs/standards/`: 837 files indexed.
- `docs/methodology/modernized_methodologies/`: 41 files indexed.
- The 16 Decision Science chapters and 13 Foundations chapters are copied as immutable snapshots.

## Current review boundaries
- Directly inspected for this bootstrap: Chapter 13 POD role section, revised 22-module catalogue, Skill Authoring Guide V4, Editing POD v0.7.2 package structure/spec, and Conscious Cuts v7 prototype file identity/hash.
- The 16 Decision Science and 13 Foundations chapters are copied as source snapshots, and the standalone PDO draft plus Module 20 candidate have been added as separate immutable source snapshots. This bootstrap does not claim that every paragraph has been independently reconciled into the module specs.
- `docs/standards/` and `docs/methodology/modernized_methodologies/` are indexed, not fully dispositioned.
