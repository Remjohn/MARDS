# Chapter 01 - Why Decision-Ready Knowledge?

*The problem a Vectorial Multi-Dimensional Representation & Decision System solves*

## 1. The problem we are solving

A system can contain thousands of facts, labels, examples and scoring rules and still be unable to make a responsible choice. The missing capability is not necessarily more intelligence. It is a reliable way to connect what the system knows to a specific decision while preserving the meaning, authority and limitations of each piece of knowledge.

An ontology tells us what kinds of things exist and how they relate. A taxonomy organizes them into classes. A measurement describes an observed or assessed property. A score summarizes measurements according to a declared rule. None, by itself, answers what should happen next. A system may identify a scene as an evidence-reveal, measure its duration and classify its mood, yet not know whether it suits the current story, business objective, audience or source material.

This is the difference between descriptive knowledge and decision-ready knowledge. Descriptive knowledge answers “what is this?” or “what do we observe?” Decision-ready knowledge makes information usable for a declared question: what is being decided, for which purpose, in what context, among which permitted alternatives, under which constraints and authority? It does not mean every fact becomes a number or every decision is automated. It means information required for a particular decision can be resolved and checked without hidden assumptions.

Ontologies, taxonomies, tags and prompts remain necessary, but they solve different problems. A taxonomy can identify a candidate’s type without establishing suitability. An embedding can retrieve related material without proving it is authentic, current or permissible. A prompt can express an intention without guaranteeing that runtime respects evidence, constraints or approval boundaries. A score can compare candidates on a declared scale, but cannot replace eligibility rules or explain every trade-off.

The system must preserve several dimensions at once. A scene treatment may have evidence fidelity, emotional charge, local specificity, visual routeability, brand fit and execution feasibility. These dimensions do not necessarily share one meaning or authority. Some are measurements; some are judgments; some are preferences; some are hard invariants. Combining them too early hides the profile behind the result. A non-compensatory gate may need to act before scoring: a candidate that fails a mandatory evidence-fidelity threshold cannot become acceptable merely because its other scores are high.

Purpose and context determine which properties matter. The same footage can suit one objective and fail another. A close visual detail might demonstrate craftsmanship, but may not support a purpose that requires viewers to understand the full process. The decision must resolve the authorized objective and relevant audience, format, scene, media and policy context. Context is not decorative metadata; it changes suitability.

In Activative Intelligence, the chain is explicit: observations support signals; signals are considered in context; an authorized objective establishes what the system is trying to accomplish; and a bounded content decision proposes whether and how to act. These stages must not be collapsed. A model classification is not an objective, and model confidence is not authorization. A Decision Engine returns a bounded judgment; a Decision Program composes it with evidence requirements, deterministic rules, thresholds, precedence and abstention. The runtime retains authority to authorize, execute, verify and record.

The JIT editing architecture applies the same principle at scene level. Existing Scene Intelligence remains the source of editorial knowledge. A reusable SceneRecipe describes compatible editorial possibilities; the compiler specializes it into a Micro-Capsule for one actual scene, with resolved inputs, allowed ingredients, hard negatives, measurements, a decision policy and validation requirements. This moves unresolved choices out of improvised prompting and into a constrained execution environment, while preserving acceptable creative alternatives.

Decision-ready knowledge is therefore not a universal vector, a universal score or a replacement ontology. It is the governed connection between existing knowledge and a particular decision. Its practical test is whether the system can explain what it is deciding, why evidence is relevant, which alternatives were eligible, what constraints and preferences applied, who or what had authority, what uncertainty remained, and why the result was proposed, rejected, escalated or withheld. When those questions cannot be answered, the right output may be a request for evidence, human review, abstention or no action-not a manufactured choice.

---

## 2. Mathematical illustration - preserving the decision profile

Consider the Matrix of Edging candidate-survival model. Its evaluation vector contains four distinct dimensions:

$$
x = [EF,\ EC,\ TD,\ ER]
$$

Where:

- $EF$: Evidence Fidelity
- $EC$: Emotional Charge
- $TD$: Tribal and Local Density
- $ER$: Execution Routeability

A weighted combination can be used to compare eligible candidates:

$$
S = w_{fid}EF+w_{charge}EC+w_{tribal}TD+w_{route}ER
$$

But the score is not the first operation. The model has a non-compensatory evidence gate:

$$
EF < 0.75 \Rightarrow \text{candidate rejected}
$$

A candidate with $EF=0.74$ is rejected even if its other three values are maximal. The weighted score cannot compensate for failure of this invariant.

**Important boundary:** this is the Matrix of Edging's domain-specific model, not a proposed universal formula for every decision system.

## 3. Coding illustration - descriptive versus decision-ready

The following is a conceptual comparison, not a proposed schema or new contract:

```python
# Descriptive view: useful, but insufficient for a decision.
scene = {
    "scene_type": "evidence_reveal",
    "duration_ms": 4200,
    "mood_state": "DISCOVERY"
}

# Conceptual decision view: information resolved for a
# particular question. These are illustrative slots only.
decision_view = {
    "question": "Which treatment can show this craft claim faithfully?",
    "objective_ref": "resolved_objective",
    "source_evidence_refs": ["verified_footage"],
    "candidate_refs": ["recipe_A", "recipe_B"],
    "hard_constraints": ["claim_must_be_supported"],
    "soft_preferences": ["brand_fit", "restrained_motion"],
    "decision_policy_ref": "resolved_policy",
    "authority_refs": ["approved_authority"],
    "provenance_refs": ["source_and_version_refs"],
    "abstain_when": ["required_evidence_missing"]
}
```

The second view does not make the decision automatically. It makes the inputs, boundaries and unresolved conditions visible to the system responsible for deciding.

## 4. Activative application - the evidence-reveal scene

Suppose a local business wants a short video that helps its audience recognize the craftsmanship behind a product. Available footage shows parts of the making process and the finished result.

A visually impressive treatment is not automatically suitable. The system must establish whether the footage supports the intended claim, whether the proposed scene treatment preserves the relevant detail, whether the recipe is compatible with the story and format, and whether brand and execution constraints are satisfied.

If the available footage cannot support the claim, adding more dramatic motion or stronger music does not solve the evidence problem. The system should request better source material, propose a different treatment or abstain from that claim.

The decision is therefore about more than visual quality. It is about achieving the Activative purpose without sacrificing evidence integrity.

## 5. Phase 0 architectural guardrails

The inventory establishes four principles for the remaining papers:

1. **Non-compensatory gates before scoring.** Mandatory invariants cannot be rescued by high scores elsewhere.
2. **Separation before aggregation.** Keep distinct measurements and semantic metrics distinct unless a domain-owned rule explicitly combines them.
3. **Deterministic runtime representation.** Where specified, measurements use explicit units and fixed-point integer representations.
4. **Lineage is not authority.** A receipt proves traceability of a decision; it does not become semantic truth or grant permission to act.

These principles should recur throughout the series without turning into one universal evaluation model.

## 6. Source basis

- `DECISION_ARCHITECTURE_INVENTORY.md` - completed Phase 0 inventory and authority register.
- `STRATEGIC_DIRECTION_JIT_CAPSULE_COMPILER.md` - existing Scene Intelligence and JIT architecture.
- `air_activative_intelligence/specs/20_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAMS.md` - Activative Intelligence semantic chain and Decision Engine / Decision Program distinction.
- `air_activative_intelligence/specs/M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` - bounded decision composition, abstention and existing UniversalDecisionRecord lineage.
- `doctrines_v2/V2_Activative_Domain_Contracts_and_State_Machines.md` - domain contracts and state relationships.
- `directives_2026-12/jit_and_vep_specs/V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` - recipe, capsule, decision classes and runtime boundaries.

## 7. Chapter production responsibilities

- **PLANNER:** leads the conceptual argument and keeps the chapter aligned with the 16-paper progression.
- **MAPPER:** grounds statements in the existing inventory and source documents.
- **AUDITOR:** checks authority status, terminology and schema duplication.
- **VERIFIER:** independently checks the mathematical example, distinctions and unsupported claims.
- **HUMAN_COMMANDER:** retains final approval of the chapter.

## What Phase 0 changes about the chapter

There are three important boundaries I have deliberately preserved\:

- The chapter does **not** propose a universal vector or score. Phase 0 documents several distinct existing models: Alchemy's four-dimensional quality vector, CSEAE's ten-dimensional ingredient vector, SDA's three separated scalar metrics, Matrix of Edging's candidate score, CCV's six axes and Mood State's arousal × valence model.
- It does **not** introduce a competing decision runtime. The existing M0127 specification defines the AIR-owned DecisionProgram, while the existing M0116 UniversalDecisionRecord provides decision lineage. The inventory says implementation receipts are required before treating M0127 as accepted runtime implementation.
- It does **not** turn the illustrative code fields into proposed schemas. Those belong to the later Preference &amp; Decision Ontology work, after the 16 papers have established the theory and the ownership collisions have been resolved.

**My recommendation for the next step\:** review Chapter 01 for conceptual approval before moving to Chapter 02, which will distinguish classification, measurement, similarity, evaluation, eligibility, recommendation, ranking, selection, optimization and adaptation.
