# ADR-0005 — POD Composition Is Transformation-Driven

- **Status:** Proposed
- **Decision:** Use Chapter 13's eight reference responsibilities as a role catalogue. Instantiate only roles required by the transformation. Coordinator-managed fan-out is flat; nested transformation subagents are disabled.
- **Rationale:** Chapter 13 says the roles are earned, never mandatory headcount. It distinguishes deterministic infrastructure roles from bounded worker roles and requires independent verification.
- **Consequences:** The role definitions are contracts, not eight always-on agents. Coordinator has no approval authority; Executor cannot verify itself; human authorization gates live promotion.
