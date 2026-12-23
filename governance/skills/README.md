# MARDS Skill System

Skills are bounded procedures/capabilities, not agents and not the runtime coordinator. Each skill has a declared purpose, owner, inputs, outputs, dependencies, tool permissions, deterministic gates, failure/abstention behavior and tests. Agent/worker role contracts are kept separately in `governance/agent_pod/`.

Authoring, mapping, planning, auditing, reviewing, building and verifying are capability families. They do not imply seven permanent agents. The initial skill authoring schema is in `skill-contract.schema.json`.
