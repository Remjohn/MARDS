# Repository Map

- `apps/`: user-facing applications; Conscious Cuts is the first proving application.
- `platform/`: reusable execution, representation, intelligence, measurement, decision, evidence, verification and persistence services.
- `modules/`: 22 logical intelligence domains, each with a machine-readable source-derived catalogue.
- `plugins/`: concrete executable capability implementations.
- `contracts/` and `schemas/`: cross-language interfaces and validation rules.
- `registries/`: governed identity and intelligence catalogues.
- `algorithms/`: reusable deterministic or bounded specialist algorithms.
- `workflows/`: executable procedures composing plugins and algorithms.
- `planning/`: module crosswalks, dependency DAGs, epics, stories and work packets.
- `governance/`: source authority, POD roles, skills, quality gates and the [22-module baseline decision](../../governance/decisions/OWNER-DECISION-0001-22-module-baseline.md).
- `references/`: selected immutable source snapshots and complete source path index.
- `tests/`: unit, contract, integration, benchmark and end-to-end evidence.

Do not convert every directory into a separately deployed service. Deploy boundaries follow proven runtime and scaling needs, not the 22-module taxonomy.
