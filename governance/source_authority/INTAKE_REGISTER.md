# Source intake register

## Intake rules

1. Preserve supplied source artifacts unchanged; record analysis separately.
2. Distinguish source presence, authority status, implementation status and verification status.
3. Do not silently normalize older MDRDS naming in immutable source snapshots; use MARDS for the new repository's working identity.
4. A candidate implementation does not become canonical merely because it has passing tests.
5. When a required source is missing or not inspectable, identify the exact gap and ask the owner to supply it; do not infer its contents from a filename or earlier summary.
