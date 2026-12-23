# Contract Design Rules

Every operational contract must declare: identity, version, owner, purpose, consumers, input/output shape, validation, compatibility policy and source/provenance where applicable.

Canonical representations stay richer than model-specific projections. Never collapse categorical, relational, semantic, temporal and numerical information into a vector merely for convenience.

Initial contract seeds are in `schemas/`. JSON Schema is the cross-language contract format; Python and TypeScript implementations must validate against the same schema version.
