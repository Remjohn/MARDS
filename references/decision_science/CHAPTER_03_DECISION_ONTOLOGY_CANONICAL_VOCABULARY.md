# Chapter 03 - The Decision Ontology & Canonical Vocabulary

*Defining the conceptual world of a multidimensional decision system.*

## 1. An ontology is more than a vocabulary

A vocabulary gives names to concepts. A taxonomy organizes concepts into classifications. A schema defines how information is structured and exchanged. An ontology establishes what the concepts mean, how they relate, what distinguishes one from another, and which relationships or transitions are valid.

This distinction matters because a system can use consistent labels while still misunderstanding the things those labels represent. Calling something a feature, dimension, measurement or score does not make those concepts interchangeable. A reliable decision architecture needs conceptual boundaries before it needs implementation contracts.

The ontology must describe both the world being represented and the operations performed upon its representations. It must also preserve identity, context, ownership, evidence and change over time.

## 2. Entities, identity, types and categories

An **entity** is something the system recognizes as an independently referable subject of information or action: a person, business, audience segment, video asset, scene, recipe, objective or decision.

**Identity** establishes which entity is being referenced across observations, descriptions and revisions. A name is not identity. Names can change, descriptions can be corrected and states can evolve while the underlying entity remains the same. Identity also requires scope: a reference must not accidentally resolve to an entity in another workspace or authority domain.

A **type** defines the fundamental kind of object and the structure or behavior expected of it. A **category** groups entities according to a classification system and a particular organizing purpose. A video asset may have the object type `VideoAsset`, while also belonging to categories such as close-up, workshop footage or evidence material. Category membership does not redefine its identity or fundamental type.

Classification is the operation that assigns category membership using a declared classification basis. The same entity may legitimately belong to several categories or taxonomies.

## 3. Attributes, features, dimensions and values

An **attribute** is a named property of an entity. Duration, language, source location and creation date are examples.

A **feature** is a representation selected or derived for a particular analytical task. It may use one attribute, combine several attributes or encode a relationship. A **dimension** is a named axis within a declared measurement, evaluation or representation space. A dimension therefore has an interpretation and an applicable value domain.

These terms should not be collapsed. An entity can have hundreds of attributes, while one decision uses only a carefully selected feature set and a smaller number of evaluation dimensions.

A **value** is the content assigned to a property, feature or dimension. A value is meaningful only when its definition, scale, unit and applicable context are known.

## 4. Observations, measurements, estimates and scores

An **observation** records something captured or received, with time and provenance. A **measurement** is a value produced through a defined measurement method, instrument or procedure. An **estimate** is an inferred value, normally accompanied by uncertainty, assumptions or confidence information. A measurement can also be uncertain; the distinction concerns how the value was obtained, not whether it is infallible.

A **score** is a value derived through a declared evaluation or aggregation rule. It is not automatically a measurement, probability or truth value. A vector of measurements must not be reduced to a scalar score unless the decision context justifies that transformation.

**Evidence** is information used to support or challenge a proposition. **Provenance** describes where information originated, how it was transformed, and how its integrity and lineage can be assessed. An observation can contribute to evidence, but an observation and the claim it supports are not the same object.

## 5. Objectives, criteria, preferences and constraints

An **objective** describes the outcome or change a decision is intended to achieve. A **criterion** defines a basis on which an entity or alternative is assessed in relation to that objective.

A **preference** expresses what a subject values or favors among possible conditions or outcomes. It must retain its subject, scope, context and evidential status. An observed preference, inferred preference and explicitly approved preference are different epistemic conditions. A numerical weight may encode part of a preference model, but it is not the preference itself.

A **constraint** defines a mandatory boundary on what is admissible. Preferences influence desirability; constraints define permissible choices. A strongly expressed preference may become a constraint only through an authorized interpretation that preserves the original assertion and its provenance.

**Context** identifies the conditions under which information and decisions apply: time, workspace, objective, audience, locality, format, available assets and relevant state. Context is not incidental metadata. It affects meaning and validity.

## 6. Alternatives, decisions and change over time

A **candidate** is an entity or proposal under consideration. An **alternative** is a possible response or configuration among which a decision may be made. A candidate set is not necessarily a feasible set: eligibility conditions must establish which alternatives remain admissible.

A **recommendation** is an advisory result. **Ranking** establishes an ordering under declared criteria or policy. **Selection** identifies a chosen alternative. A **decision** resolves a declared question within an identified authority boundary; a model-generated proposal must not silently become an authorized commitment.

A **state** describes an entity or process at a particular point or interval. An **event** records an occurrence or change. An **action** is an operation initiated by an actor or system. An **outcome** is an observed consequence. **Feedback** is information derived from outcomes or human response that may inform future estimates, preferences or policies. Feedback must not rewrite the historical evidence or original decision.

## 7. Architectural conclusion

The ontology should express the relationships among these concepts, their ownership, identity conditions, valid transitions and authority boundaries. It should not prescribe one universal vector, score or decision algorithm.

The existing archive provides valuable terminology, models and implementation experience, but Phase 0 is an inventory rather than an ontological ratification. Where its conventions combine concepts that need separate meanings, this paper proposes a clearer distinction for review. Where an existing owner already governs an object, the new ontology must map to that authority rather than introduce a competing schema.

The result should be a conceptual foundation from which new representations and decision mechanisms can be designed, compared, validated and improved. The test is not whether every existing document fits perfectly. It is whether the vocabulary can describe the system we need to build next without ambiguity or conceptual duplication.

Core chapter: approximately 680 words. The conceptual map and implementation illustrations below are supplementary.

## 1\. Proposed canonical conceptual map

I recommend organizing the ontology into five connected conceptual domains. This is a conceptual arrangement, not a proposal to create five registries or databases.

## A. The represented world

What exists and how it is identified

**Entity · Identity · Type · Category · Attribute · Relationship**

---

## B. Knowledge and representation

What the system observes and how it represents it

**Source · Observation · Evidence · Provenance · Feature · Dimension · Value**

---

## C. Assessment and interpretation

What the system concludes about the represented world

**Measurement · Estimate · Score · Uncertainty · Classification · Criterion**

---

## D. Purpose and decision

What matters and what may be chosen

**Objective · Context · Preference · Constraint · Candidate · Alternative · Policy · Recommendation · Ranking · Selection · Decision · Authority**

---

## E. Change and learning

What happens and what can be learned

**State · Event · Action · Outcome · Feedback · Record**

The domains are related, not strictly sequential. An observation can change an estimate; a new objective can change which features matter; feedback can change a future preference estimate. The ontology must support these relationships without turning them into one undifferentiated data object.

## 2\. Important distinctions to protect

The following distinctions deserve explicit tests during future schema design.

| Do not conflate | The essential difference |
|--------|--------|
| Entity vs. identity | The thing vs. the means of consistently referring to it. |
| Type vs. category | Fundamental object kind vs. classification membership. |
| Attribute vs. feature | Domain property vs. task-specific representation. |
| Feature vs. dimension | Selected representation vs. named axis in a declared space. |
| Observation vs. evidence | Captured occurrence vs. support for a proposition. |
| Measurement vs. estimate | Method-produced value vs. inferred value. |
| Measurement vs. score | Observed/derived property vs. rule-derived evaluation. |
| Objective vs. criterion | Desired outcome vs. basis for assessing alternatives. |
| Preference vs. constraint | Desirability vs. admissibility. |
| Recommendation vs. decision | Advice vs. resolution within authority. |
| Event vs. state | Occurrence/change vs. condition at a time. |
| Outcome vs. feedback | Consequence vs. information used to adapt future behavior. |

**One correction to the Phase 0 vocabulary deserves particular attention\:** it currently groups “dimension / feature” together as one named axis. I recommend separating these concepts in the canonical vocabulary. A feature can be a representation derived from multiple attributes, while a dimension is an axis within a defined space. Treating every feature as a dimension would limit our ability to design richer representations.

This does not invalidate existing models. It means new work should declare precisely which meaning it uses.

## 3\. Mathematical illustration - representation is not ontology

Consider a scene entity $e$\.

Its domain properties might include\:

$$
A(e)=\{\text{duration},\text{source},\text{camera position},\text{subject}\}
$$

A particular decision context $Q$ selects and derives features\:

$$
F_Q(e)=\phi(A(e),R(e),E(e))
$$

Where $R(e)$ represents relationships and $E(e)$ represents relevant evidence.

A representation model then defines a space with named dimensions\:

$$
V_Q(e)=
\begin{bmatrix}
d_1(e)\\
d_2(e)\\
\vdots\\
d_n(e)
\end{bmatrix}
$$

This vector is not the entity itself. It is one representation of the entity, constructed for a particular purpose.

The same entity can have different representations\:

- A visual composition representation.
- An evidence-fidelity representation.
- A narrative-role representation.
- An execution-compatibility representation.
- A temporal representation.

This is why the ontology must sit above the mathematical representations. Otherwise, each new model risks inventing its own incompatible definition of the underlying entity.

## 4\. Coding illustration - conceptual mapping, not a new schema

```python
# Illustrative conceptual structure only.
# These fields do not constitute an approved contract.

scene = {
    "entity": {
        "identity_ref": "scene_identity_001",
        "type": "Scene",
        "categories": [
            "evidence_reveal",
            "craft_process"
        ]
    },

    "attributes": {
        "duration_ms": 4200,
        "source_asset_ref": "asset_001"
    },

    "observations": [
        "subject_visibility_observation",
        "source_integrity_observation"
    ],

    "representations": {
        "visual_feature_set": "visual_representation_v1",
        "evidence_dimensions": "evidence_profile_v1"
    },

    "decision_context": {
        "objective_ref": "approved_objective",
        "context_ref": "resolved_context"
    }
}
```

The example keeps entity identity, classification, properties, observations and decision context separate. It deliberately avoids declaring how those concepts must be persisted or which schemas should own them.

## 5\. Existing architecture: mapping, not copying

The updated Phase 0 inventory and current source documents provide a number of important reference points\:

| Source | Ontological contribution |
|--------|--------|
| AIR semantic chain | Source, Observation, Signal, Objective, Content Decision, Plan, Execution and Outcome. |
| V3 JIT | Entity identity, global grammar, per-entity vaults, preferences and runtime artifacts. |
| V2 Domain Contracts | Epistemic state, lifecycle state, authority state, evidence references and domain relationships. |
| M0127 | DecisionProgram, typed judgments, bounded outputs, authority references and abstention. |
| Chapter 13 Data Process Engineering | Transformation lineage, receipts and the separation between data roles and authority. |

There is an important limitation: the inventory states that several proposed ontology objects still require a schema ownership and collision audit. We should not create `AssessmentInstrument`, `CandidateSet`, `ConstraintSet`, `DecisionPolicy` or other new persistence contracts simply because they appear in the roadmap terminology. First establish whether they are concepts, existing objects, views, runtime structures or genuinely missing contracts.

The ontology should be broader than the schemas that implement it.

## 6\. Responsibility assignments

| Role | Chapter 03 responsibility |
|--------|--------|
| **MAPPER** | Map concepts to the actual existing documents, registries and owners. |
| **CLASSIFIER** | Test conceptual boundaries and identify ambiguous terms. |
| **PLANNER** | Define the relationships and conceptual dependencies. |
| **AUDITOR** | Detect ownership collisions, authority conflicts and unsupported claims. |
| **VERIFIER** | Test the vocabulary with counterexamples and ambiguous cases. |
| **HUMAN\_COMMANDER** | Approve the canonical conceptual distinctions. |

---

## What this establishes for Chapter 04

**Chapter 04 - Decision Context, Intent &amp; Objective Architecture**

This is where we should move from the vocabulary of individual concepts to the relationships that make a decision meaningful.

My recommendation is to investigate three questions in depth\:

1. How does an objective determine which knowledge, features and dimensions become relevant?
2. How do context, subject, time, locality, audience and available resources alter the interpretation of the same entity?
3. How do we represent multiple objectives, conflicting intentions, changing priorities and decisions whose validity is limited to a particular context?

I would pay particular attention to the difference between an objective, an intention, a desired outcome and a decision question. They are related, but they should not become four names for the same thing.

That distinction will be critical before we design the multidimensional representation and preference mathematics in Chapters 05-12.
