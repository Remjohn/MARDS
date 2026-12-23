# Preference & Decision Ontology Specification

**Document ID:** PDO-SPEC-001  
**Version:** 0.1.0 — Proposed Normative Draft  
**Status:** DRAFT — Requires architecture, domain-owner and HUMAN_COMMANDER review  
**Scope:** Canonical concepts, relationships, ownership, representation semantics, decision types, preference structures, authority and lifecycle rules  
**Parent work:** 16-paper *Vectorial Multi-Dimensional Representation & Decision System* series  

---

## Document status and interpretation

This document is the proposed Stage 2 ontology specification. It consolidates the conceptual decisions established in Chapters 01–16 into a canonical vocabulary and a set of architectural rules.

It is **not yet a ratified implementation contract**. In particular:

- A concept defined here does not automatically require a new table, registry, service, schema, agent or ledger.
- Names such as `PreferenceAssertion`, `PreferenceProfile`, `DecisionFrame` and `RepresentationContract` are canonical conceptual labels in this draft. Their eventual serialization names and persistence locations require the Stage 3 ownership and schema crosswalk.
- Existing implementations are prior art and integration constraints, not the design ceiling. They must be assessed against this ontology and improved or replaced where justified through governed change.
- The source archive previously examined was identified as reference material, not necessarily the live canonical repository. Current authority, implementation status and ratification must be rechecked against the live sources before adoption.
- The archived `TS-AIR-009` `DecisionContext` proposal was identified as `CANDIDATE_NOT_CURRENT`. This specification defines the *concept* of decision context; it does not ratify that candidate schema.

The terms **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** express the proposed normative intent of this draft. They become binding only after the appropriate owners approve this specification.

## 1. Purpose

The purpose of this specification is to establish a shared conceptual foundation for a system that transforms multidimensional knowledge into justified, bounded and executable decisions.

The ontology must allow the system to:

1. Represent entities and their identities independently of the representations built about them.
2. Distinguish source information, observations, evidence, measurements, estimates, features and evaluations.
3. Represent multiple mathematical and semantic views of the same entity without collapsing them into one universal vector or score.
4. Establish the purpose, intent, objectives, question and context that give a decision meaning.
5. Represent preferences as subject-owned, scoped and evidence-bearing value structures.
6. Distinguish preferences from constraints, invariants, compatibility conditions and policy.
7. Discover, generate, compare, rank, optimize and select alternatives through methods suited to the decision.
8. Preserve authority boundaries between interpretation, recommendation, approval, execution and verification.
9. Preserve temporal history, provenance, uncertainty, feedback and governed learning.
10. Integrate with existing owners and contracts without creating duplicate authorities.

The intended result is not one universal decision engine. It is an interoperable ontology through which different models, mathematical methods, services and agents can cooperate while preserving meaning and authority.

## 2. Design principles

### 2.1 Ontology before schema

The ontology defines what concepts mean and how they relate. A schema defines how selected concepts are represented in a particular implementation. A registry defines how selected definitions are governed and resolved. These are related but different layers.

A concept MAY be implemented through an existing schema, a projection, a value object, an event, a reference or a derived view. No new persistence object should be created merely because a concept has a name in this document.

### 2.2 One entity, many representations

An entity MUST retain its identity independently of its attributes, features, vectors, embeddings, classifications, measurements and decision-specific projections. Multiple representations MAY describe the same entity for different purposes.

### 2.3 Meaning before mathematics

A mathematical operation MUST be applied only when its input semantics, value domains, units, coordinate systems and compatibility conditions justify that operation. Equal vector length does not establish semantic compatibility.

### 2.4 Context selects relevance

The decision question, objective and resolved context determine which information and representations are relevant. The existence of data does not make it relevant to every decision.

### 2.5 Preserve epistemic status

Observed, asserted, measured, estimated, inferred, model-predicted, verified and approved information MUST remain distinguishable. Transformation MUST NOT silently increase the authority or certainty of its inputs.

### 2.6 Preserve multidimensional profiles

A vector, matrix, profile or set of criterion-level evaluations MUST NOT be collapsed into a scalar unless the decision method explicitly requires and justifies that aggregation. The original profile and aggregation method MUST remain recoverable.

### 2.7 Feasibility before desirability

Mandatory constraints and invariants MUST be evaluated independently of compensatory preference scoring. An inadmissible alternative MUST NOT become admissible because it has a high aggregate score.

### 2.8 Preferences are subject-relative

Every preference MUST have an identifiable subject and applicable scope. An observed or inferred preference MUST NOT silently become an explicitly approved preference or an organizational instruction.

### 2.9 Recommendation is not authorization

Retrieval, classification, evaluation, ranking, recommendation, selection, authorization, execution and verification are distinct operations. A result from one operation MUST NOT be treated as authority for a later operation unless an explicit policy grants that authority.

### 2.10 History is not overwritten by learning

New observations and outcomes MAY refine future estimates and models. They MUST NOT rewrite the information, assumptions, policies or authorization available at the time of a historical decision.

### 2.11 Existing authorities are not duplicated

Where a current domain owner already governs an entity, contract, decision program, record or ledger, this ontology MUST map to that authority unless an approved architecture change explicitly transfers ownership. This specification does not authorize parallel decision ledgers or duplicate decision-program owners.

### 2.12 Models are replaceable; semantics are governed

An implementation model may be retained, extended or replaced. Its replacement MUST preserve required semantic guarantees and migration lineage, but the existence of an older implementation does not make its formula or feature set canonical.

## 3. Canonical vocabulary

The terms below define the proposed canonical meanings. These definitions are normative within this draft; they do not by themselves define storage schemas.

### 3.1 The represented world

| Concept | Canonical definition | Boundary / distinction |
|---|---|---|
| **Entity** | A distinguishable subject that can be referred to, described, related, observed or acted upon. | An entity is not its name, record, state or representation. |
| **Identity** | The governed means of resolving references to the same entity within a defined identity scope. | Identity must survive ordinary attribute and state changes. |
| **Entity Type** | A fundamental kind of entity with declared structural or behavioral expectations. | Type is not a classification label or an individual category membership. |
| **Category** | A membership in a declared classification scheme for a stated purpose. | An entity may have multiple category memberships; categories do not redefine identity. |
| **Attribute** | A domain property of an entity or relationship. | An attribute is not necessarily selected for a particular analytical task. |
| **Relationship** | A typed connection between two or more entities or concepts. | Relationships require defined direction, cardinality and semantics where applicable. |
| **State** | The condition of an entity or process at a defined time or interval under a stated interpretation. | State is a temporal projection, not the entire history. |

### 3.2 Knowledge, evidence and representation

| Concept | Canonical definition | Boundary / distinction |
|---|---|---|
| **Source** | An origin from which information, media, assertions or observations are obtained. | A source reference does not by itself establish truth or permission. |
| **Observation** | A time- and provenance-associated record of something detected, witnessed, received or recorded. | An observation is not automatically a verified fact or evidence for every claim. |
| **Assertion** | A proposition put forward by an identified actor or process. | An assertion records that something was claimed, not that it is true. |
| **Claim / Proposition** | A statement whose support, truth, applicability or contradiction may be assessed. | Claim content is distinct from the evidence relationship supporting it. |
| **Evidence** | Information or material used to support, qualify or challenge a proposition. | Evidence has relevance, scope, provenance and quality; it is not identical to the proposition. |
| **Provenance** | The traceable origin, derivation, transformation, custody and relevant version history of information. | Provenance establishes lineage, not truth by itself. |
| **Measurement** | A value produced through a defined measurement method, instrument or procedure, with its applicable unit and conditions. | A measurement can contain error or uncertainty; measurement does not imply perfect objectivity. |
| **Estimate** | An inferred value or state produced from incomplete, indirect or uncertain information. | An estimate must retain its method and uncertainty; it is not a direct measurement. |
| **Classification** | The operation of assigning an entity or observation to one or more categories under a declared scheme. | The classification result is not a quality judgment or authorization. |
| **Feature** | A selected or derived representation of one or more properties for a stated analytical task. | A feature may be raw, transformed, composite or learned; it is not automatically a domain attribute. |
| **Dimension** | A semantically defined axis in a declared measurement, evaluation, preference or representation space. | Not every feature is a dimension, and not every dimension is a preference criterion. |
| **Value** | A typed content assigned to an attribute, feature, dimension, assertion or other concept. | A value requires its domain, scale, unit and status to be interpretable. |
| **Score** | A value produced by a declared calculation or evaluation method. | A score is not automatically a measurement, probability, truth value or preference. |
| **Evaluation** | An assessment of an entity or alternative against declared criteria, objectives and context. | Evaluation is not the same as classification, measurement, eligibility or authorization. |
| **Representation** | A structured view of an entity, phenomenon, relationship or state for a defined purpose. | A representation is a view, not the represented entity itself. |
| **Representation Space** | A declared mathematical or semantic space whose axes, domains, coordinate conventions and operations have defined meanings. | Two spaces are not compatible merely because their dimensions match. |
| **Representation Definition / Contract** | The conceptual declaration of a representation's semantics, value domain, units, transformations, uncertainty, lineage and permitted operations. | This is a conceptual requirement; implementation as a registry or schema is deferred. |
| **Uncertainty** | A declared limitation in the certainty, precision, completeness or interpretation of information or model output. | Uncertainty is not the same as low preference, low importance or low quality. |

### 3.3 Purpose and decision context

| Concept | Canonical definition | Boundary / distinction |
|---|---|---|
| **Purpose** | The fundamental reason an activity, system or content artifact exists. | Purpose is broader than an individual decision objective. |
| **Intent** | The intended direction of an intervention: what it seeks to communicate, establish, reveal, change or enable. | Intent is not itself a measurable outcome or a decision result. |
| **Objective** | An authorized intended outcome or target state against which progress or alternatives can be assessed. | Objective ownership and priority must be explicit. |
| **Desired Outcome** | An observable or assessable consequence expected from an action or plan. | It is not proof that the objective has been achieved. |
| **Decision Question** | The bounded question that a decision process is required to resolve. | It defines what is being decided, not necessarily how it will be decided. |
| **Context** | The relevant conditions under which an entity, assertion, preference, representation or decision applies. | Context may include entity, audience, business, locality, narrative, format, temporal and operational conditions. |
| **Decision Context** | The subset of context relevant to a specific decision question, resolved with scope, time, provenance and applicability. | It is a canonical concept, not ratification of the archived candidate `TS-AIR-009` schema. |
| **Decision Frame** | The resolved conceptual arrangement of decision question, purpose/intent, objectives, decision context, alternatives, constraints, policy and authority. | A decision frame is a conceptual composite; it need not be a new persisted object. |
| **Criterion** | A declared basis on which an entity or alternative is assessed in relation to an objective or decision question. | A criterion may be quantitative, categorical, ordinal, Boolean or qualitative. |
| **Decision Policy** | The authorized rules governing how a class of decisions is evaluated, composed, prioritized, escalated or withheld. | A policy is not merely a model weight file or free-text prompt. |

### 3.4 Preference and admissibility

| Concept | Canonical definition | Boundary / distinction |
|---|---|---|
| **Preference Subject** | The person, organization, collective or defined entity whose values or favored conditions are being represented. | Subject is distinct from the actor who asserts, stores or estimates the preference. |
| **Preference Assertion** | A subject-attributed statement or record expressing a favored, disfavored, acceptable or conditional condition or alternative. | It preserves source and epistemic status; it is not automatically approved or universally applicable. |
| **Preference Evidence** | Evidence supporting, qualifying or challenging a preference interpretation. | Explicit statements, elicited responses, behavior and inferred signals remain distinguishable. |
| **Preference Profile** | A subject- and scope-specific organized view of applicable preference assertions, value functions, acceptable regions, priorities and uncertainty after governed resolution. | It is a resolved view, not a replacement for original assertions or a universal vector. |
| **Value Function** | A function mapping a criterion's raw or assessed value into preference-relevant value for a defined subject and context. | Normalized value is not probability or universal quality. |
| **Preference Weight** | A parameter expressing a trade-off within a specified aggregation model and criterion scale. | It is not, by itself, importance, reliability, confidence or a universal priority. |
| **Preference Boundary** | A preferred, tolerated, disfavored or unacceptable region of a criterion or alternative space. | A preference boundary is not a mandatory constraint unless properly authorized as one. |
| **Constraint** | A mandatory condition defining admissibility for an entity, candidate, configuration or process. | A constraint cannot be compensated away by a favorable score. |
| **Invariant** | A property that must remain true throughout a defined set of states, transformations or operations. | An invariant has explicit scope and checking points; not every rule is an invariant. |
| **Compatibility** | A declared relation determining whether entities, components, representations or requirements can coexist or operate together under a context. | Compatibility may be directional, conditional, pairwise or global; it is not always similarity. |
| **Exception** | An authorized, bounded departure from an applicable rule or preference boundary, with scope, reason, approver, validity and provenance. | An exception does not silently rewrite the original rule. |

### 3.5 Candidate, decision and execution

| Concept | Canonical definition | Boundary / distinction |
|---|---|---|
| **Candidate** | An entity or proposal discovered or constructed for possible consideration. | Candidate status does not establish admissibility. |
| **Alternative** | A candidate or configuration treated as a possible answer to a decision question. | An alternative may be a single entity or a multi-entity configuration. |
| **Candidate Set** | The bounded set of candidates collected for a particular search or decision context. | This is a conceptual set; it need not become a new persistence contract. |
| **Configuration** | A structured combination of alternatives and relationships, including ordering and dependencies where relevant. | Configuration quality may differ from the quality of its individual members. |
| **Recommendation** | An advisory result identifying one or more alternatives as suitable under a declared method and context. | A recommendation is not authorization. |
| **Ranking** | An ordered or partially ordered comparison of alternatives under a declared method. | A ranking may contain ties, incomparability and uncertainty. |
| **Selection** | The resolution that one or more alternatives are chosen for a defined decision scope. | Selection is not automatically authorization to act. |
| **Decision** | A bounded resolution of a declared decision question under an identified context, policy and authority. | A model judgment is not automatically a governed decision or action. |
| **Decision Engine** | The evaluator that applies declared judgments or decision methods to resolved inputs. | It does not own every domain concept used as input. |
| **Decision Program** | A versioned, governed composition of judgments, evidence requirements, rules, thresholds, precedence and fallback behavior. | AIR ownership and the existing M0127 mandate must be respected; this specification does not create a duplicate. |
| **Decision Result** | The typed output of a decision process, including proposal, recommendation, ranking, selection, review or abstention. | Result status and authorization status are separate. |
| **Decision Record** | The governed record of a decision and its causal, evidence, policy and authority references. | Use the existing UniversalDecisionRecord ownership; do not create a competing decision ledger. |
| **Approval** | An affirmative governance act by an actor with authority over a defined scope. | Approval must be attributable, scoped and time-valid. |
| **Authorization** | A permission granted to perform a defined action under specified conditions. | Authorization is distinct from recommendation, selection and technical capability. |
| **Action** | An operation undertaken by an actor or system. | An action is not the same as its plan or outcome. |
| **Execution** | The performance of an authorized action through a governed runtime. | Execution must remain within the approved instruction and permission boundary. |
| **Verification** | An independent assessment that a result satisfies its declared execution and validation requirements. | The executor must not be its own sole verifier. |
| **Outcome** | An observed consequence of an action or decision. | Outcome does not by itself prove decision correctness or causality. |
| **Feedback** | Information derived from human response, observation or outcome that may inform future assessment or learning. | Feedback must be attributed to what it actually measures. |
| **Event** | A recorded occurrence, assertion, action or transition associated with entities or processes and temporal references. | An event records that something occurred or was asserted; it does not automatically validate its content. |

## 4. Canonical relationship model

The ontology is relational. Concepts should be connected through typed relationships rather than duplicated as unqualified text fields.

### 4.1 Core relationships

| Relationship | Direction / meaning | Example |
|---|---|---|
| `identified_by` | Entity → identity reference | A business is resolved by its stable identity. |
| `instance_of` | Entity → entity type | A scene is an instance of Scene. |
| `member_of` | Entity → category | A clip is classified as process footage. |
| `has_attribute` | Entity → attribute/value | An asset has a duration attribute. |
| `related_to` | Entity ↔ entity, with a specific relationship type | A scene follows another scene. |
| `observed_in` | Observation → source/context/time | A visual condition was observed in a frame. |
| `asserted_by` | Assertion → actor | A business representative expressed a preference. |
| `about_subject` | Assertion/preference → subject | The preference concerns the brand. |
| `supported_by` / `challenged_by` | Proposition or preference → evidence | Footage supports or challenges a claim. |
| `derived_from` | Feature/estimate/representation → inputs | A feature was extracted from media and transcript. |
| `measured_by` / `estimated_by` | Value → method or instrument | Duration was measured; visibility was estimated. |
| `represented_in` | Entity/phenomenon → representation space | A scene has an evidence profile. |
| `transformed_by` | Representation → transformation | A raw value was normalized. |
| `valid_during` | Assertion/state/model → temporal interval | A preference applies during a period. |
| `scoped_to` | Preference/policy/constraint → scope | A preference applies to documentary format. |
| `applies_under` | Rule/preference → decision context | A value function applies to a particular objective. |
| `evaluated_against` | Candidate → criterion/objective | A treatment is assessed for evidence fidelity. |
| `constrained_by` | Candidate/configuration → constraint | A sequence is subject to duration limits. |
| `compatible_with` | Entity/component/representation ↔ other, under conditions | A caption layout is compatible with a crop. |
| `depends_on` | Process/configuration → dependency | Caption placement depends on crop and visibility. |
| `candidate_for` | Candidate → decision question | A recipe is a candidate for a scene treatment. |
| `retrieved_by` / `generated_by` | Candidate → discovery method | A clip was retrieved; a treatment was generated. |
| `ranked_by` | Ranking → method/policy | Candidates were ordered using an MCDA method. |
| `selected_under` | Selection → decision policy/context | A sequence was selected under a declared policy. |
| `authorized_by` | Action/selection → authorizing actor or rule | An execution was approved. |
| `compiled_into` | Authorized decision → execution representation | A selected recipe is compiled into a capsule. |
| `executed_as` | Authorization/execution plan → action/result | A capsule was executed in the renderer. |
| `verified_by` | Execution result → independent verifier | Render output was independently checked. |
| `produced` | Action → outcome/event | Publishing produced an observed outcome. |
| `informs_future` | Feedback/outcome → future estimate/model | Feedback informs a future preference estimate. |
| `supersedes` | New version/assertion/model → previous version | A new approved profile supersedes a prior one prospectively. |

### 4.2 Relationship rules

1. Relationships MUST be typed where different interpretations would affect a decision.
2. Relationships SHOULD carry provenance and temporal validity when they can change or be disputed.
3. `supported_by` MUST NOT be interpreted as proof without an evidence-assessment rule.
4. `similar_to` MUST NOT be substituted for `compatible_with`, `equivalent_to` or `authorized_for`.
5. `supersedes` MUST preserve the reference to the superseded item and MUST NOT erase historical use.
6. `authorized_by` MUST resolve to an authority-bearing actor or policy, not merely a model score or recommendation.
7. Derived relationships MUST be distinguishable from explicitly asserted or verified relationships.

## 5. Ownership and stewardship

Ownership is semantic responsibility for a concept or domain. Custody is responsibility for maintaining a particular record or artifact. Authority is the right to approve, constrain or change something. These roles MUST NOT be collapsed into one generic `owner` field.

### 5.1 Ownership principles

- The domain that defines the truth and lifecycle of an entity retains semantic ownership of that entity.
- A consumer of data does not become the owner of the source concept merely because it uses the data.
- A representation model owns its extraction or transformation method, while the originating domain retains ownership of source meaning.
- Preference subject, asserting actor, custodian and authorizer are separate roles.
- The decision-program owner governs program composition; domain owners continue to own their input concepts.
- The decision-record owner governs decision lineage; consumers must not create parallel authoritative histories.
- Execution and verification responsibilities remain distinct.

### 5.2 Initial ownership crosswalk

The following is a proposed crosswalk to be verified against current canonical repositories before ratification.

| Concept / capability | Semantic owner or established reference | Integration rule |
|---|---|---|
| Business, brand, audience, locality and objective concepts | Their current domain authorities; M0127 references existing audience/objective authorities, including M0120 Signal/DemandSignal ownership where applicable | The preference/decision ontology MUST reference these concepts, not redefine them. |
| Source assets, claims and evidence | Current source-truth and media-domain authorities | Retrieval and derived representations MUST preserve source references and permitted use. |
| Scene, container, component, template and effect semantics | Scene Intelligence and their governed registries | Decision models may assess them but MUST NOT silently redefine their domain meaning. |
| CS and SFL definitions | Their respective subsystem/registry owners | CS and SFL remain distinct semantic/operational domains; do not collapse them into one generic operator class. |
| Preference assertion and per-entity preference storage | Existing subject/domain vault and preference ownership arrangements; V3 describes Class 8 per-entity sealed vaults and preference-related records | Preserve the existing vault authority where current; determine any new assertion/profile projections in Stage 3. |
| Decision Engine / DecisionProgram | AIR decision architecture; M0127 identifies AIR ownership of the versioned DecisionProgram | Extend the existing mandate through governed change; do not create a second universal DecisionProgram. |
| Universal decision record | Existing M0116 UniversalDecisionRecord authority | Map decision-result lineage to the existing record; do not create a duplicate decision ledger. |
| Operational, epistemic and preference receipts/ledgers | Existing V3 ledger stewardship conventions and current canonical owners | Do not create a parallel ledger; verify current live implementation and projection rules. |
| SceneRecipe, Micro-Capsule and JIT compilation | JIT Skill Compiler and governed recipe/capsule architecture | Ontology decisions feed resolved references and bounded instructions into the compiler; they do not replace it. |
| Video edit program, timeline and rendering | Existing execution/rendering architecture | Execute only authorized, compiled instructions. |
| Verification | Independent verifier/validation authority | Verification MUST be independent of the action it judges. |
| Ontology definitions and cross-domain semantics | Proposed shared ontology governance, subject to ratification | This specification owns definitions, not every domain's data. |

### 5.3 Ownership collisions

If two sources appear to own the same concept, the system MUST NOT resolve the collision by choosing whichever document is newer or more convenient. The collision must be recorded with:

- the competing definitions and source versions;
- each source's authority status;
- the affected entities and consumers;
- the operational consequences;
- the proposed canonical owner;
- the approving authority and migration plan.

A candidate or historical document MUST NOT be promoted to current authority by reference in this specification alone.

## 6. Representation semantics

### 6.1 Representation families

The ontology permits multiple representation families. No single family is the universal base representation.

| Representation family | Meaning | Permitted uses, subject to contract | Common misuse to prevent |
|---|---|---|---|
| Scalar | One typed quantity | Thresholds, arithmetic, measurement | Treating a score as a measurement or probability without definition |
| Categorical | Named membership | Classification, grouping, rule selection | Treating category codes as equally spaced numbers |
| Ordinal | Ordered levels | Priority, maturity or qualitative ordering | Assuming equal intervals between levels |
| Vector | Ordered values in a declared space | Profiles, geometry, feature comparison | Comparing vectors solely because lengths match |
| Matrix / tensor | Relationships, transformations or higher-order structures | Interactions, mappings, transitions | Treating every matrix as a scoring-weight matrix |
| Graph | Typed nodes and relationships | Dependencies, provenance, semantic networks | Treating an untyped link as a meaningful relation |
| Embedding | Learned latent coordinates | Semantic retrieval, clustering and relatedness | Treating proximity as truth, compatibility or approval |
| Probabilistic | Distribution or probability model | Uncertainty and belief updating | Calling an uncalibrated model score a probability |
| Temporal / state-space | Time-indexed values, states and transitions | Evolution, forecasting and reconstruction | Mixing event time, record time and valid time |

A hybrid representation MAY combine families, but each component and operation must retain its own semantics.

### 6.2 Representation definition requirements

Any representation used to support a governed decision SHOULD have an associated definition that establishes:

1. **Represented subject:** the entity, phenomenon, relationship or decision property represented.
2. **Purpose and context:** the tasks and contexts for which the representation is valid.
3. **Semantic identity and version:** stable identifier and versioned meaning.
4. **Axes and coordinate order:** names, definitions and ordering for every dimension.
5. **Value domain:** numerical, categorical, ordinal, Boolean, mixed or structured.
6. **Units and scale:** unit, range, directionality, normalization and reference population.
7. **Extraction or transformation method:** source, algorithm, parameters and model version.
8. **Missingness semantics:** distinguish zero, unknown, not observed, not applicable, withheld, stale, censored and conflicted where relevant.
9. **Uncertainty semantics:** interval, distribution, variance, confidence measure or other declared uncertainty representation.
10. **Provenance:** source references and transformation lineage.
11. **Permitted operations:** comparisons, aggregations, transformations and constraints that are semantically valid.
12. **Compatibility requirements:** other representations or spaces with which it may be compared or combined.
13. **Temporal validity:** event, observation, record and valid-time semantics as needed.
14. **Information-loss declaration:** what is discarded or approximated by projection, compression, normalization or aggregation.

The later implementation may call this definition a Representation Contract, but that name does not yet authorize a registry or service.

### 6.3 Feature, dimension and criterion

These concepts MUST remain distinct:

- An **attribute** is a domain property.
- A **feature** is a task-selected or derived representation.
- A **dimension** is an axis in a declared representation or evaluation space.
- A **criterion** is a basis for assessing an alternative in relation to an objective.

A feature may be derived from multiple attributes. A criterion may use multiple features. A dimension may represent a feature or criterion in a particular space, but the terms are not synonyms.

### 6.4 Measurement, estimate and score

- A measurement MUST identify its measurement method and unit where applicable.
- An estimate MUST retain its inference method and uncertainty where available.
- A score MUST identify the rule, scale and interpretation that produced it.
- An evaluation MUST identify its criteria, objective/context and method.
- A probability MUST have a defensible probabilistic interpretation; an uncalibrated confidence-like score MUST NOT be relabeled as probability.

### 6.5 Normalization and comparison

Normalization MUST declare the reference range or population, transformation, version and treatment of outliers. Original values and units SHOULD remain available when required for audit, recalibration or interpretation.

Two values may be compared only when their semantics, scale, context and measurement conditions make the comparison meaningful. Cross-space alignment requires an explicit mapping method and validation. A dimensionality match is insufficient.

### 6.6 Aggregation and information loss

Aggregation MUST be treated as a transformation that can lose information. It MUST identify:

- the input profile and dimensions;
- the aggregation method and version;
- weights and their interpretation, if applicable;
- missing-value and uncertainty handling;
- whether compensation between criteria is allowed;
- the context and authority for the aggregation.

The source profile MUST remain recoverable when the aggregate is used for a decision.

## 7. Preference ontology

### 7.1 Preference subject and actor roles

Every preference assertion MUST distinguish, where applicable:

| Role | Meaning |
|---|---|
| Preference subject | Whose preference is represented |
| Asserting actor | Who explicitly expressed or submitted the assertion |
| Evidence source | What information supports or challenges the interpretation |
| Inference process | Which model or method inferred a preference |
| Custodian | Who maintains the record or vault |
| Authorizing actor | Who permits the preference to govern a defined decision scope |
| Beneficiary | Whose interests the decision is intended to serve |

One actor MAY occupy multiple roles, but the roles MUST remain distinguishable when authority or epistemic status depends on them.

### 7.2 Preference assertion

A Preference Assertion is the source-attributed expression of a preferred, disfavored, acceptable, unacceptable, indifferent or conditional state/alternative.

A complete conceptual assertion SHOULD identify:

- preference subject;
- asserting actor or inference process;
- criterion, feature or alternative concerned;
- preferred direction, target, range, ordering or condition;
- scope and decision contexts;
- supporting and challenging evidence;
- method of elicitation or inference;
- epistemic status;
- authority status;
- valid-time interval and record-time references;
- conditions, caveats and known limitations.

The assertion is the source statement. It MUST NOT be overwritten when a resolved profile changes.

### 7.3 Separate epistemic status from authority status

These are independent axes and MUST NOT be compressed into one status enum.

**Evidence / epistemic basis** may include:

- `EXPLICIT` — directly stated by the subject or authorized representative;
- `ELICITED` — obtained through a structured assessment;
- `OBSERVED` — interpreted from recorded choices or behavior;
- `INFERRED` — estimated by a model or analytical process;
- `INHERITED` — derived through an applicable parent-scope rule;
- `FEEDBACK_DERIVED` — informed by subsequent response or outcome;
- `CONTESTED` — relevant sources disagree or applicability is disputed.

These labels describe the basis of the information, not its approval.

**Authority status** may include:

- `PROPOSED` — not yet approved to govern;
- `APPROVED` — approved for a defined subject and scope;
- `REJECTED` — explicitly not accepted;
- `SUSPENDED` — temporarily not applicable pending review;
- `EXPIRED` — no longer valid for current use;
- `SUPERSEDED` — replaced prospectively by a later governed assertion/profile.

An explicit assertion can be unapproved. An inferred estimate can be well-supported but still not authorized as an instruction. An approved preference can be supported by evidence of different kinds, but its source status must remain visible.

### 7.4 Preference profile

A Preference Profile is a resolved view of applicable preference assertions for a subject, scope and context. It may contain:

- dimensions and criteria;
- value functions;
- preferred directions and target values;
- acceptable, tolerated and disfavored ranges;
- indifference regions;
- contextual weights or priorities;
- conditional and pairwise preferences;
- explicit prohibitions where separately authorized as constraints;
- source assertions and evidence references;
- unresolved conflicts and uncertainty;
- profile version and validity.

A profile MUST NOT erase the original assertions or dissenting evidence. It MAY be computed as a projection from existing records/vaults rather than a new canonical persistence object.

### 7.5 Preference forms

The ontology SHOULD support at least these forms:

1. **Directional preference:** more or less of a defined property is favored.
2. **Target preference:** a particular value or region is favored.
3. **Acceptable range:** a range is acceptable, perhaps with a preferred interior region.
4. **Ordinal preference:** conditions are ordered without assuming equal spacing.
5. **Pairwise preference:** one alternative is preferred over another in a context.
6. **Conditional preference:** a preference applies only when declared conditions hold.
7. **Indifference:** alternatives are treated as equivalent for a particular purpose or criterion.
8. **Trade-off preference:** a subject expresses willingness to exchange changes across criteria.
9. **Collective preference:** a group-level view produced through a declared aggregation or governance method.
10. **Adaptive estimate:** a model-updated estimate that remains identifiable as inferred until approved where approval is required.

### 7.6 Weights and value functions

A preference weight MUST be interpreted only within its declared value model, dimensions, scales and context. In an additive model, weights describe trade-offs between changes in the corresponding value functions. They are not universal importance scores.

The ontology MUST distinguish:

- preference strength;
- criterion/objective importance;
- weight/trade-off coefficient;
- measurement reliability;
- model confidence or uncertainty;
- hard admissibility threshold.

Value functions MAY be linear, nonlinear, piecewise, threshold-based, range-based, ordinal or conditional. The chosen form must be justified by the elicitation method and decision semantics.

### 7.7 Multi-subject and collective preferences

Different subjects' preferences MUST remain separately attributable. They MUST NOT be averaged by default.

A collective profile requires a declared method such as a distribution, segmentation, negotiated position, voting/aggregation rule or authorized organizational policy. The method must preserve meaningful dissent and explain whose interests it represents.

Audience research MUST NOT silently become a business or brand instruction. A business preference MUST NOT automatically be equated with the personal preference of one representative. A creative operator's preference MUST NOT override the subject's authorized requirements merely because it generated a stronger score.

### 7.8 Scope, inheritance and resolution

Preference scope may include subject-wide, domain, business, brand, project, objective, campaign, format, channel, narrative, scene, asset, audience, locality and temporal scope.

Resolution may use the following conceptual operations:

- `INHERIT` — carry an applicable parent preference into a narrower scope;
- `NARROW` — restrict an inherited range or set of alternatives;
- `OVERRIDE` — replace a soft preference within explicitly granted authority;
- `FORBID` — exclude a condition through an authorized constraint or policy;
- `EXCEPTION` — authorize a bounded departure from a rule with reason and provenance.

These operations are not equivalent. A local override MUST NOT weaken a mandatory invariant or constraint unless the governing authority explicitly permits an exception. The exact precedence hierarchy must be crosswalked to the current live preference-vault and JIT authority model in Stage 3; this document does not silently replace it.

## 8. Decision ontology

### 8.1 Decision operations are not all the same kind of decision

The architecture SHOULD distinguish the following operation families:

| Family | Operations | Output character |
|---|---|---|
| Interpretive | Extract, classify, identify, estimate | Descriptive or inferred result |
| Measurement | Measure, calculate, transform | Typed value or representation |
| Evidence assessment | Support, challenge, verify, qualify | Evidence assessment with scope |
| Retrieval and discovery | Retrieve, search, generate, diversify | Candidate set and lineage |
| Evaluation | Assess against criteria/objectives | Multidimensional evaluation profile |
| Admissibility | Check constraint, invariant and compatibility | Feasible, infeasible or unresolved status |
| Comparison | Compare, rank, outrank, cluster | Ordered/partially ordered result or relation |
| Optimization | Select configuration, schedule, allocate, compose | Feasible optimized configuration or Pareto set |
| Recommendation | Recommend, shortlist, propose | Advisory result with explanation |
| Selection | Choose alternative(s) under policy | Selection result |
| Governance | Review, approve, reject, authorize, suspend | Authority-bearing decision |
| Execution | Compile, perform, render, publish, act | Operational result |
| Verification | Validate, audit, test, attest | Independent verification result |
| Adaptation | Update estimate, recalibrate, revise model | Versioned future-facing refinement |

Not every operation is a decision. A measurement, retrieval or classification may provide input to a decision without resolving what should be done.

### 8.2 Decision scope

A decision question SHOULD declare whether it concerns:

- one entity or candidate;
- a pairwise comparison;
- a finite set of alternatives;
- a multi-entity configuration;
- a sequence or schedule;
- a portfolio or allocation;
- a temporal policy or future-facing adaptation.

The scope determines whether ranking, local evaluation or configuration-level optimization is appropriate.

### 8.3 Decision method families

The ontology allows, but does not mandate, multiple method families:

- additive value / weighted-sum models;
- multi-attribute value models;
- pairwise comparison methods;
- outranking methods;
- distance-to-reference methods;
- constraint satisfaction and constraint programming;
- linear, integer and nonlinear optimization;
- multi-objective and Pareto optimization;
- probabilistic decision models;
- heuristic and search-based methods;
- human deliberation and governed selection.

Each method MUST declare its assumptions, inputs, output semantics, uncertainty treatment and known limitations. No single method is the canonical method for all decisions.

### 8.4 Decision result types

A decision result SHOULD distinguish at least:

- `INFORMATIONAL` — no choice is made;
- `ELIGIBLE_SET` — admissible alternatives are identified;
- `RANKED` — an ordered or partially ordered set is returned;
- `RECOMMENDED` — one or more alternatives are advised;
- `PARETO_SET` — non-dominated alternatives are returned;
- `PROPOSED_SELECTION` — a candidate/configuration is proposed for selection;
- `SELECTED` — a choice is resolved within the decision's scope;
- `REQUIRES_REVIEW` — unresolved conflict, uncertainty or authority requires review;
- `ABSTAINED` — the system deliberately makes no recommendation/selection;
- `INFEASIBLE` — no solution satisfies current mandatory requirements;
- `AUTHORIZED` — the required authority has approved the action/selection;
- `REJECTED` — the proposal or action is not accepted.

Result status MUST remain separate from execution status. `SELECTED` does not mean `AUTHORIZED`; `AUTHORIZED` does not mean `EXECUTED`; `EXECUTED` does not mean `VERIFIED`.

### 8.5 Decision frame

A decision frame conceptually resolves:

1. decision question;
2. purpose and intent where relevant;
3. authorized objective or objective set;
4. decision context and time horizon;
5. preference subjects and applicable profiles;
6. candidate/alternative scope;
7. constraints, invariants and compatibility rules;
8. decision method and policy;
9. authority and approval requirements;
10. abstention and escalation conditions.

A decision frame is the boundary of the decision. It does not itself become a new universal `DecisionContext` schema.

### 8.6 Decision Engine and Decision Program

The Decision Engine performs bounded evaluation/judgment over a declared question, context, finite or otherwise governed alternative space, evidence and abstention path.

The Decision Program composes judgments with evidence requirements, thresholds, eligibility conditions, rules, precedence, fallback and result validation. The existing AIR-owned M0127 DecisionProgram mandate is the relevant prior architecture and must be evolved through its owner rather than duplicated.

Neither an LLM nor a Decision Engine may invent the authorized objective, remove hard constraints, silently alter preference weights, create an exception or claim action authority unless the applicable program explicitly permits a bounded operation.

## 9. Authority model

### 9.1 Authority is a separate dimension

Authority is the permission to define, approve, change or perform a specified action within a specified scope. It is not derived from technical capability, model confidence, seniority inferred from context, or a recommendation score.

A system MUST distinguish:

- semantic ownership;
- record custody;
- assertion rights;
- recommendation rights;
- selection rights;
- approval rights;
- authorization rights;
- execution rights;
- verification rights;
- ontology/policy change rights.

The same actor may hold several rights, but each right must be explicit and scoped.

### 9.2 Authority stages

| Stage | Permitted activity | Does not imply |
|---|---|---|
| Observe / extract | Produce bounded observations or features | Truth verification or decision authority |
| Classify / estimate | Produce typed interpretations or estimates | Canonical ontology change or approval |
| Assess | Evaluate against declared criteria | Selection or authorization |
| Retrieve / generate | Discover or construct alternatives | Eligibility or permission to execute |
| Recommend / rank | Advise and compare | Approval or action authority |
| Select | Resolve a choice within delegated policy | Permission to perform a consequential action unless expressly delegated |
| Approve / authorize | Grant scoped permission | Successful execution or verification |
| Execute | Perform authorized instructions | Authority to change the decision or self-verify |
| Verify | Independently assess conformity | Authority to retroactively approve a failed result |
| Govern ontology/policy | Change canonical meaning or rules | Automatic authority to execute operational actions |

### 9.3 Agent responsibilities and boundaries

The existing V3 role architecture provides a reference division of responsibility. The proposed ontology should integrate with the established roles rather than create a separate permanent preference/decision agent layer.

| Role | Core responsibility | Boundary to preserve |
|---|---|---|
| MAPPER | Ingest, fingerprint and map source material | Does not ratify semantic meaning or authority |
| CLASSIFIER | Bounded extraction and classification | Does not alter canonical ontology without governed change |
| PLANNER | Resolve applicable rules and compile a plan/capsule | Does not grant human approval |
| COORDINATOR | Manage DAG, handoffs and context boundaries | Does not become an approval authority or nested-agent controller |
| LEDGER_STEWARD | Maintain existing operational, epistemic and preference lineage/receipts | Does not create a competing ledger or rewrite history |
| AUDITOR | Read-only preflight and governance audit | Does not edit the artifact being audited |
| EXECUTOR | Execute one authorized, bounded capsule/program | Does not self-authorize or self-verify |
| VERIFIER | Independently validate the result | Must remain independent of the execution it judges |
| HUMAN_COMMANDER | Human-only highest approval/command role in the referenced V3 model | A4 is not assignable to an autonomous agent |

The authority labels A0/A1/A2/A4 and exact grants must continue to be resolved from the current V3 authority specification and live implementation. This ontology does not expand any agent's authority.

### 9.4 Separation of recommendation, authorization and execution

1. A recommendation MUST NOT be treated as authorization.
2. A selection MUST NOT trigger execution unless a valid delegated authorization exists.
3. An executor MUST receive a bounded, resolved instruction and MUST NOT modify its governing objective or constraints.
4. An executor MUST NOT be the sole verifier of its own output.
5. A verifier MUST evaluate against the approved contract and evidence, not infer approval from successful rendering.
6. A human approval MUST identify the scope and version being approved.
7. Emergency or exception paths MUST be explicit, bounded, attributable and auditable.

## 10. Temporal and lifecycle rules

### 10.1 Time semantics

Where relevant, the ontology MUST distinguish:

- **Event time:** when the represented occurrence happened.
- **Observation time:** when the occurrence/condition was observed.
- **Record time:** when information entered the system.
- **Valid time:** when the information applies in the represented domain.
- **Processing time:** when a system operation used or transformed it.

A historical decision reconstruction MUST use the information and applicable policies available at that decision time, not later feedback as though it had been known earlier.

### 10.2 Concept and definition lifecycle

Ontology definitions should follow a governed lifecycle:

`DRAFT → UNDER_REVIEW → APPROVED → ACTIVE → DEPRECATED → SUPERSEDED / RETIRED`

A rejected proposal may enter `REJECTED`. A suspended definition may be temporarily unavailable while retaining its history.

Changes to canonical definitions require:

- change rationale and scope;
- affected concepts and relationships;
- authority and owner review;
- compatibility and migration analysis;
- version increment and effective date;
- consumer impact and deprecation plan;
- preserved historical references.

### 10.3 Representation lifecycle

A representation may move through:

`SOURCE_RESOLVED → EXTRACTED / MEASURED / ESTIMATED → VALIDATED → TRANSFORMED → AVAILABLE_FOR_USE → SUPERSEDED / EXPIRED`

Failure, conflict and rejection states must be represented explicitly. A changed extraction model produces a new version or result lineage; it must not silently overwrite a historical value used in a prior decision.

### 10.4 Preference lifecycle

A preference assertion/profile may move through:

`CAPTURED → ATTRIBUTED → SCOPED → EVIDENCE_ASSESSED → RESOLVED_FOR_CONTEXT → APPLIED → REVIEWED → SUPERSEDED / EXPIRED`

Not every assertion becomes approved. Inferred and observed preferences may remain provisional. Conflicting assertions may remain contested. Superseding a preference changes future applicability; it does not erase the assertion or decisions that used it historically.

### 10.5 Candidate lifecycle

A candidate may move through:

`DISCOVERED → NORMALIZED → PROVISIONALLY_FILTERED → ELIGIBILITY_CHECKED → ASSESSED → RANKED / PARETO_RETAINED → PROPOSED → SELECTED → AUTHORIZED → EXECUTED → VERIFIED`

Alternative terminal or side states include `INELIGIBLE`, `UNRESOLVED`, `REJECTED`, `ABSTAINED`, `EXPIRED` and `NOT_SELECTED`.

A candidate's discovery method and lineage must be retained. Generated alternatives must not be represented as source facts.

### 10.6 Decision lifecycle

A decision flow SHOULD preserve the established M0127 sequence where applicable:

`PROGRAM_RESOLVED → INPUTS_RESOLVED → SCOPE_AND_FRESHNESS_CHECKED → EVIDENCE_CHECKED → JUDGMENTS_EVALUATED → RULES_COMPOSED → RESULT_VALIDATED → UDR_APPENDED`

Subsequent authorization, compilation, execution and verification follow their own governed lifecycle. The exact sequence depends on the decision class; simple deterministic operations may not require every stage.

### 10.7 Feedback and learning lifecycle

Feedback should move through:

`CAPTURED → ATTRIBUTED → QUALITY_CHECKED → CONTEXTUALIZED → ANALYZED → PROPOSED_UPDATE → VALIDATED → APPROVED_WHERE_REQUIRED → EFFECTIVE_FOR_FUTURE_USE`

An outcome or feedback record does not automatically change an approved preference, constraint, policy or model. The learning method must identify what is being updated and why.

## 11. Canonical invariants

The following invariants should govern implementations of this ontology:

1. **Identity invariant:** changing a representation or ordinary state does not silently create a new entity identity.
2. **Semantic compatibility invariant:** mathematical comparison requires compatible representation semantics.
3. **Provenance invariant:** derived information retains traceable source and transformation lineage.
4. **Epistemic invariant:** transformation does not silently upgrade an estimate, inference or assertion into verified fact.
5. **Missingness invariant:** zero, unknown, absent, not applicable, withheld, stale and conflicted are not interchangeable.
6. **Profile preservation invariant:** aggregate scores do not erase the multidimensional profile used to produce them.
7. **Preference subject invariant:** every preference is attributable to a subject or explicitly identified as unassigned/unresolved.
8. **Preference authority invariant:** inferred or observed preferences do not silently become authorized instructions.
9. **Constraint invariant:** mandatory constraints are not substitutable by preference scores or penalties.
10. **Compatibility invariant:** similarity is not a substitute for compatibility, factual support or authorization.
11. **Decision authority invariant:** recommendation and selection do not imply approval or execution rights.
12. **Execution invariant:** execution remains within the authorized and compiled scope.
13. **Verification independence invariant:** the executor is not the sole verifier of its own result.
14. **Temporal integrity invariant:** later information does not rewrite what was known at historical decision time.
15. **Ledger ownership invariant:** existing decision and receipt authorities are reused; duplicate authoritative ledgers are not introduced.
16. **Model replaceability invariant:** an older model is not retained merely because it exists; replacement preserves required semantics and migration lineage.

## 12. Failure, abstention and conflict handling

The ontology must represent unresolved conditions rather than force a result. At minimum, the architecture should distinguish:

| Condition | Required behavior |
|---|---|
| Missing objective or unclear question | Request resolution or abstain |
| Stale or invalid context | Refresh, restrict use or abstain |
| Missing mandatory evidence | Do not claim support; request evidence or reject the affected alternative |
| Incompatible representation spaces | Refuse the invalid operation or require a validated mapping |
| No feasible candidate | Return infeasibility and explain violated constraints |
| Conflicting preferences | Preserve the conflict and apply authorized resolution or request review |
| Unknown preference subject | Do not attribute the preference to a subject without evidence |
| Uncertain ranking | Expose sensitivity, ties, incomparability or uncertainty |
| Missing authority | Stop before authorization/execution |
| Verification failure | Mark failed or unresolved; do not infer success from rendering completion |
| Outcome with ambiguous attribution | Record outcome without making an unsupported causal or preference update |

Abstention is a valid result. It is not a system failure when the available evidence, feasibility or authority does not justify a choice.

## 13. Implementation and interoperability rules

This ontology should be implemented through existing domain contracts and services where they satisfy its requirements. The following rules guide the later schema crosswalk:

1. Reuse existing entity identity and domain owners.
2. Reuse the AIR-owned DecisionProgram mandate and existing M0116 UniversalDecisionRecord authority where current status confirms them.
3. Reuse existing preference vault and ledger mechanisms where their live ownership and semantics are verified.
4. Keep Scene Intelligence, CS, SFL, AIR and JIT responsibilities distinct while defining explicit interfaces between them.
5. Do not make a generic `EvaluationVector` mandatory for every domain. Domain-specific vectors can coexist under representation semantics.
6. Do not create a universal preference-weight vector for every subject and decision.
7. Do not create a new `DecisionContext` persistence schema by adopting the archived candidate TS-AIR-009 without authority review.
8. Do not create a second DecisionProgram, UniversalDecisionRecord, decision ledger or preference ledger.
9. Treat new concepts as conceptual until Stage 3 determines whether they require a schema, projection, event, reference or existing-contract extension.
10. Require backward-compatibility and migration plans for any change to an authoritative interface.

## 14. Conformance scenarios

An implementation claiming conformance should pass representative tests such as:

### Scenario A — Same entity, different representations
A scene has a visual feature vector, semantic embedding, evidence profile and temporal state. All refer to the same entity. The system can retrieve each representation's definition and source lineage without conflating them.

### Scenario B — Incompatible vectors
Two vectors have equal length but different dimension semantics. The system refuses a direct distance calculation unless an approved mapping exists.

### Scenario C — Explicit versus inferred preference
A business explicitly prefers restrained motion in documentary work, while observed behavior suggests energetic motion in launches. The system preserves both and scopes them separately rather than averaging them.

### Scenario D — Preference versus constraint
A treatment receives the highest preference score but violates a mandatory evidence rule. It is excluded from the feasible set.

### Scenario E — Candidate diversity
Semantic retrieval returns near-duplicate candidates. Search-set construction preserves relevant alternatives from distinct solution families without maximizing irrelevant diversity.

### Scenario F — Multi-objective choice
Two feasible alternatives trade off evidence fidelity and emotional intensity. The system can expose a Pareto set or use an authorized trade-off model rather than inventing a universal winner.

### Scenario G — Configuration-level infeasibility
Every shot is individually feasible, but the combined sequence violates duration or dependency constraints. The configuration is rejected or revised.

### Scenario H — Decision authority
A model recommends a treatment. The system does not execute it until the required approval/authorization is present.

### Scenario I — Independent verification
An executor completes a render. A separate verifier evaluates the output against the approved specification.

### Scenario J — Historical reconstruction
A later preference update is recorded. Replaying a prior decision uses the original decision-time evidence and policy versions.

### Scenario K — Feedback attribution
Audience engagement increases after publication. The system records the outcome but does not automatically conclude that the intended Activative objective was achieved or change the business preference profile.

### Scenario L — Existing authority reuse
A decision result is recorded through the current UniversalDecisionRecord and receipt architecture. No competing decision ledger is created.

## 15. Stage 3 outputs required before implementation

This specification establishes semantics. The next stage must convert them into a verified ownership and interoperability plan.

Required outputs:

1. **Concept-to-source crosswalk:** every canonical concept mapped to current documents, contracts, registries and runtime owners.
2. **Authority-state register:** current, ratified, candidate, deprecated, historical and unverified status for every relevant source.
3. **Schema collision report:** duplicate or semantically overlapping concepts, including their field-level differences and owners.
4. **Representation compatibility catalogue:** current vectors, matrices, embeddings, scoring models, units, scales, model versions and permitted operations.
5. **Preference implementation crosswalk:** existing vaults, preference assertions, profile views, inheritance rules, approval and feedback paths.
6. **Decision-method crosswalk:** existing DecisionPrograms, engines, MCDA methods, solvers, outputs, abstention paths and record lineage.
7. **Lifecycle and event crosswalk:** existing event/state/receipt structures and gaps in temporal semantics.
8. **Canonical relationship map:** approved relationship types, direction, cardinality and provenance requirements.
9. **Gap and change proposal:** what to retain, extend, replace, deprecate or add, with reasons and migration impacts.
10. **Conformance test plan:** executable tests for the scenarios in Section 14.

Only after these outputs are reviewed should the architecture decide which new schemas, contracts, projections or services are warranted.

## 16. Open governance decisions for ratification

The following matters require explicit decisions; they should not be silently fixed by implementation convenience:

1. The authoritative owner and versioning location for the cross-domain ontology itself.
2. The canonical identifier and naming convention for concepts and relationship types.
3. The final relationship between the ontology's *Decision Context* concept and any existing or proposed context contracts.
4. The exact preference inheritance precedence and exception authority across global, format, story, entity and scene scopes.
5. The approved preference evidence and authority vocabularies, including whether additional states are needed.
6. Which preference subjects may be aggregated and under which declared collective methods.
7. The representation compatibility governance mechanism and whether it is a registry, contract set or compiler capability.
8. The required uncertainty semantics by representation family.
9. The decision-method approval policy for consequential decisions.
10. The temporal reconstruction and decision-replay guarantees required by each decision class.
11. The exact boundary between ontology governance, AIR DecisionProgram ownership and domain-specific decision logic.
12. The live implementation status of existing preference vault, receipt, ledger and UniversalDecisionRecord mechanisms.

## 17. Ratification checklist

This specification is ready for ratification only when:

- canonical terms are reviewed by the affected domain owners;
- ownership and authority collisions are resolved;
- existing contracts are mapped and no duplicate authority is introduced;
- preference subject, evidence and approval distinctions are accepted;
- representation compatibility and uncertainty semantics are sufficiently defined;
- decision and execution boundaries are confirmed;
- temporal and historical integrity requirements are accepted;
- conformance scenarios have assigned owners and validation methods;
- versioning, migration and deprecation policies are approved;
- HUMAN_COMMANDER and required domain authorities approve the final specification.

Until then, this document remains a proposed normative draft.

---

## Appendix A — Compact canonical distinction map

| Distinction | Canonical separation |
|---|---|
| Entity / identity | Thing referred to / means of resolving it |
| Type / category | Fundamental kind / classification membership |
| Attribute / feature | Domain property / task-specific representation |
| Feature / dimension | Selected representation / axis in a declared space |
| Observation / evidence | Recorded observation / information supporting or challenging a proposition |
| Assertion / fact | Proposition advanced / proposition whose truth is established under a verification method |
| Measurement / estimate | Method-produced value / inferred value |
| Measurement / score | Measured property / rule-derived value |
| Score / probability | Generic derived quantity / calibrated probabilistic meaning |
| Objective / criterion | Intended outcome / basis for assessing it |
| Purpose / intent | Fundamental reason / direction of intervention |
| Preference / constraint | Desirability / admissibility |
| Constraint / invariant | Condition for a decision/configuration / property preserved across defined operations |
| Similarity / compatibility | Degree of resemblance / ability to coexist or operate together |
| Candidate / alternative | Item under consideration / candidate treated as a possible answer |
| Retrieval / generation | Find existing candidate / construct a new proposal |
| Evaluation / eligibility | Assess quality or value / determine admissibility |
| Ranking / selection | Order alternatives / resolve a choice |
| Recommendation / authorization | Advice / permission to act |
| Selection / execution | Chosen alternative / performed action |
| Execution / verification | Performance / independent assessment of conformity |
| Decision / outcome | Resolution at decision time / subsequent consequence |
| Feedback / learning update | Information received / governed change to a future estimate or model |
| Current state / history | Applicable projection / preserved temporal record |

## Appendix B — Reference architecture sources to verify against live canonical repositories

The following sources were identified in the Phase 0 review and should be rechecked for live authority and current version before ratification:

- `DECISION_ARCHITECTURE_INVENTORY.md` — Phase 0 inventory and authority register.
- `STRATEGIC_DIRECTION_JIT_CAPSULE_COMPILER.md` — JIT strategic direction, recipe/capsule boundaries, constraints, measurement profiles and preference inheritance.
- `air_activative_intelligence/specs/20_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAMS.md` — Activative Intelligence decision concepts and Decision Engine / Decision Program distinction.
- `air_activative_intelligence/specs/M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` — AIR-owned DecisionProgram runtime and existing decision-record integration.
- `V2_Activative_Domain_Contracts_and_State_Machines.md` — domain contracts, event envelopes, state and causal relationships.
- `V2_Conscious_Sequencing_and_Expression_Acquisition_Engine.md` — assessment, sequencing and feedback mechanisms.
- `V2_CCV_Combinatorial_Controlled_Variation.md` — multidimensional variation and vector structures.
- `V2_Matrix_of_Edging.md` — meaning primitives, candidate assessment and non-compensatory grounding.
- `V2_Semantic_Discernment_Architecture_Artifact_Taxonomy.md` — distinct semantic measures and artifact categories.
- `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` — registries, preference vault references, runtime roles, receipts and execution boundaries.
- `M0158_V2WS_TASTE_CAPSULE_HARNESS_AND_STUDIO.md` — localized creative evaluation methodology.
- `scene_intelligence/CMF_Master_Scene_Intelligence.md` — scene intelligence structure and validation.
- `air_activative_intelligence/tech_specs/TS-AIR-009.md` — candidate DecisionContext proposal; status must be checked and MUST NOT be assumed current.

---

**End of proposed Stage 2 specification.**
