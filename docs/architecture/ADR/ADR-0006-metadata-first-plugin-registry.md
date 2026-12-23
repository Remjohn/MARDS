# ADR-0006 — Metadata-First Plugin Registry

- **Status:** Proposed
- **Decision:** Begin with validated plugin manifests and deterministic capability metadata resolution. Do not load or execute arbitrary plugin code from the registry.
- **Rationale:** Existing host/runtime compatibility is not yet established. Stable identity, owner, version, provided/required capabilities and ambiguity handling can be validated independently.
- **Consequences:** The Python `PluginRegistry` is a metadata catalogue only. A production plugin host requires a separate lifecycle, permission, resource, failure, receipt and integration design with end-to-end tests.
