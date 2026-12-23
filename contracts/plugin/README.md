# Plugin Contract

A plugin is an executable capability; a card is its human-readable specification. A plugin manifest declares stable ID, version, contract version, type, owner, determinism, lifecycle status, provided capabilities, required capabilities and evidence references.

This bootstrap's Python registry stores metadata only. It does not import, sandbox, schedule or execute plugin code.
