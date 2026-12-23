# Kernel and Plugin Host — Initial Specification

## Purpose

The kernel is the application's motherboard. It hosts and connects capabilities; it is not the owner of all intelligence and must not become a prompt/agent orchestrator.

## Kernel responsibilities

1. Bootstrap application configuration and approved plugin catalogues.
2. Validate plugin manifests and contract versions.
3. Resolve explicit capability dependencies deterministically.
4. Enforce lifecycle and execution boundaries.
5. Provide typed capability ports and scoped context.
6. Record execution receipts and failures.
7. Apply resource, permission and network policy.
8. Support teardown, quarantine and recovery.

## Explicit non-responsibilities

- It does not decide business or editorial preferences.
- It does not own SDA, SFL, taxonomies, primitives or domain ontologies.
- It does not convert every plugin into an agent.
- It does not authorize consequential business state changes.
- It does not infer a workflow graph from prose.

## Plugin manifest

See `schemas/plugin-manifest.schema.json`. Plugin IDs and versions are stable; plugin cards are specification artifacts and are not executable registrations.

## Capability resolution

- Every dependency names a capability ID and compatible version range.
- Resolution must be deterministic and fail closed on missing or ambiguous providers unless the workflow explicitly pins a provider.
- Cycles and incompatible contracts are rejected before execution.

## Lifecycle proposal

`DISCOVERED -> VALIDATED -> RESOLVED -> MOUNTED -> READY -> EXECUTING -> COMPLETED | FAILED | QUARANTINED -> DISPOSED`.

This lifecycle is proposed pending reconciliation with the existing `KernelPluginHost`, Pipeline `WorkflowRunService`, `ExecutableWorkflowIR` and other runtime candidates.

## Production acceptance gate

A real integration test must prove: manifest load, contract validation, dependency resolution, capability invocation, receipt persistence, error handling, teardown and application startup binding. Metadata-only registration does not satisfy this gate.
