# MARDS Contribution and Agent Rules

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
