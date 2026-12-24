# MARDS Contribution and Agent Rules

## Programme baseline
- The **22-module catalogue (M01–M22) is the owner-approved working baseline** for MARDS. It is the current scope for architecture, planning and implementation.
- **M23/M24 are not in current scope.** Do not create them.
- Module boundaries may still be refined through explicit, traceable change control.
- Approval of the baseline does **not** imply that every module specification, dependency, interface, implementation or acceptance criterion is complete. Track these statuses separately:
  - Catalogue baseline approval: **owner-approved**
  - Module-definition completeness: pending per-module reconciliation
  - Dependency reconciliation: pending
  - Contract/ontology approval: pending individual review
  - Implementation status: not implemented
  - Independent verification: pending
  - Production readiness: not assessed
- Do **not** use a general "unratified" or "not ratified" label for the 22-module catalogue. Genuine pending approvals for individual contracts, ontologies, interfaces, policies, registries and implementation decisions remain valid.
- See `governance/decisions/OWNER-DECISION-0001-22-module-baseline.md` for the full decision record.

## Authority
- Follow approved source authority, module manifests, contracts and ADRs.
- Cite exact source paths and section headings for source-derived requirements.
- Distinguish `verified_fact`, `design_decision`, `proposal`, `inference` and `unresolved`.
- Do not silently fill source gaps or ratify a draft.

## Work isolation
- Every task has one accountable owner and an explicit file ownership list.
- Parallel workers must not edit the same file concurrently.
- Use separate branches/worktrees or disjoint directories for parallel changes.
- Only the Integration Coordinator merges work after contract checks and tests.
- No nested transformation subagents: `allow_nested_transformation_subagents: false`.

## POD boundaries
- Select roles according to the transformation; do not instantiate all eight roles by default.
- Mapper and Ledger Steward are mandatory process backbones; Coordinator has no approval authority.
- The Executor cannot certify its own work. The Verifier must receive a clean evidence packet and independently test acceptance criteria.
- Human authorization is required for promotion of authoritative registries, production policy and consequential application state.

## Engineering
- Deterministic code owns structural validation, identity checks, DAG checks, schema validation and repeatable transformations.
- Models may perform bounded interpretation/classification only through explicit input/output contracts; validate their outputs.
- No schema without an owner, consumer, version and executable validation.
- No registry item without stable identity, provenance, authority status and lifecycle state.
- No plugin card without an implementation status. A card is not an executable plugin.
- No module is complete based on documentation or isolated unit tests alone. Integration evidence is required.

## Change control
- Do not edit preserved source snapshots under `references/` or the prototype snapshot. Submit a derived change separately with source hash and rationale.
- Update tests and the relevant manifest/ADR in the same change.
- Do not change canonical IDs by renaming; use explicit supersession/migration records.
