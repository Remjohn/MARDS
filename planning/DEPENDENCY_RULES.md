# Dependency and parallelism rules

1. WS-A (source authority) and WS-G (POD/skills) can start in parallel.
2. WS-B and WS-C can start after source paths and working requirements are available; both can proceed in parallel with disjoint ownership.
3. WS-D and WS-E depend on module/source ownership being stable enough to identify consumers; they can proceed in parallel once WS-B provides a first approved crosswalk.
4. WS-F starts after kernel and foundational contract gates are approved.
5. No downstream story can promote a draft contract or registry entry without independent verification and required human authorization.
6. Keep one integration coordinator responsible for cross-workstream merges and dependency updates.

Use a separate branch/worktree per workstream. If the environment cannot provide isolated worktrees, assign strictly disjoint file ownership and merge sequentially.
