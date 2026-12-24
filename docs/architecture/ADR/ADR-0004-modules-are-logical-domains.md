# ADR-0004 — Modules Are Logical Intelligence Domains

- **Status:** Proposed
- **Baseline relationship:** The 22-module catalogue baseline is owner-approved under `OWNER-DECISION-0001`; this ADR remains a separate proposed architecture decision.
- **Decision:** The 22 modules are logical knowledge/solution domains. They are not automatically 22 plugins, services, agents or separately deployed applications.
- **Rationale:** A module may own schemas, algorithms, policies or registry capabilities consumed by multiple plugins and workflows. Shared infrastructure remains shared.
- **Consequences:** Module manifests declare ownership and source responsibility; plugins declare executable capabilities; workflows compose plugins. Keep these entities distinct.
