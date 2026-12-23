# Chapter 07 - Multidimensional Vectors, Matrices & Weighted Scoring

*How to represent, compare and combine multiple dimensions without losing their meaning.*

## 1. Why multidimensional representation matters

Real decisions rarely depend on one property. A creative treatment may need to satisfy evidence fidelity, narrative relevance, emotional impact, brand compatibility, visual clarity and execution feasibility. A recommendation may depend on relevance, suitability, availability, preference alignment and contextual value.

Representing these properties separately creates a richer basis for comparison. It allows the system to identify where an alternative performs well, where it is weak, and which dimensions drive a particular result.

The common mistake is to treat the vector as an intermediate step whose only purpose is to produce a single score. That destroys potentially useful information. Two candidates can receive the same aggregate score while having radically different profiles. One may be strong in every dimension; another may be exceptional in one and unacceptable in another.

A multidimensional architecture should therefore preserve the complete profile and derive aggregate results only when the decision context requires them.

## 2. Establish what each vector represents

A vector is meaningful only when its dimensions have defined semantics and compatible value representations. Feature vectors describe selected properties; evaluation vectors describe assessments against criteria; preference vectors represent a subject's expressed or inferred priorities; and embedding vectors encode learned latent relationships.

They may all be written as ordered numerical collections, but their meanings and permitted operations differ. Similarity between two embedding vectors does not establish preference compatibility. A feature vector is not automatically an evaluation profile. A preference vector does not establish mandatory eligibility.

The architecture must identify the vector's represented subject, dimensional definitions, ordering, scale, units, context, provenance and version. It must also distinguish observed or estimated values from values transformed for evaluation.

## 3. Weighted scoring is a particular decision model

Weighted scoring combines dimension-level evaluations into an aggregate value. It is useful when criteria are sufficiently comparable, their trade-offs are understood, and the decision context permits compensation between dimensions.

However, a weight is not simply a universal measure of importance. Its interpretation depends on the value scale, criterion range and aggregation model. In an additive model, a weight expresses a trade-off between changes in normalized criterion values. Changing the normalization can change the meaning of that weight.

Reliability, confidence, measurement quality and preference importance are different concepts. A low-confidence estimate does not necessarily mean the underlying criterion matters less. Measurement uncertainty should be represented and handled explicitly rather than silently converted into a smaller preference weight.

## 4. Compensatory and non-compensatory decisions

Weighted addition allows one dimension's strength to compensate for another dimension's weakness. This can be legitimate for flexible preferences, such as balancing visual elegance against execution simplicity.

It is not legitimate when a dimension expresses a mandatory condition. Evidence fidelity, usage authorization or a required format boundary may define eligibility. A candidate that violates such a condition must be excluded before compensatory scoring.

The architecture should consequently distinguish hard constraints, soft preferences and adaptive considerations. Some criteria can be aggregated; others require thresholds, veto conditions, precedence or explicit review. No universal scoring equation should determine all of them.

## 5. Matrices and interactions between dimensions

Independent weighted addition assumes that each criterion contributes separately to the result. Real systems often contain interactions.

For example, subject visibility may become especially important when a caption contains technical detail. Motion intensity may interact with narrative complexity. A close crop can improve visual emphasis while removing evidence necessary to understand the process.

A matrix can model relationships between dimensions or transform one representation into another. An interaction model can also represent pairwise effects that a simple weighted sum misses. But introducing a matrix requires a declared interpretation, orientation, scale and estimation method. A matrix does not automatically make a model more intelligent.

## 6. Preserve objective-level and category-level results

A system may assess several criteria within an objective, and several objectives within a larger decision. These layers should remain distinguishable.

For example, a scene might have separate evidence, narrative and visual evaluation profiles. Each may contain several dimensions. An overall result can be derived only under a declared aggregation policy, while the component profiles remain available for explanation, sensitivity analysis and later review.

The same applies to recommendation systems: relevance, preference alignment, practical compatibility and diversity should not be collapsed prematurely. Preserving category-level results helps explain why an alternative was retrieved, retained, ranked or rejected.

## 7. Sensitivity, uncertainty and alternative solutions

An aggregate ranking may change when weights, scales, uncertainty assumptions or candidate sets change. Sensitivity analysis tests whether a recommendation is stable or depends heavily on a particular assumption.

Where objectives genuinely conflict, a Pareto set may be preferable to a single ranking. It preserves alternatives for which no objective can be improved without worsening another. This is particularly valuable when the trade-off belongs to a human decision-maker rather than the system.

## 8. Architectural conclusion

The future architecture should treat multidimensional profiles as first-class representations and weighted scoring as one optional evaluation mechanism. It must separate value functions, preference weights, measurement reliability, uncertainty, constraints and interaction effects.

Existing models provide valuable prior art, but they are not the ceiling of mathematical design. We should retain, improve or replace their methods according to explicit requirements and validation. The objective is not to create one universal score. It is to build a system capable of selecting the right mathematical treatment for each decision while preserving the information needed to understand and challenge its conclusions.

Core chapter: approximately 680 words. The mathematical and implementation sections below are supplementary.

## 1\. The central mathematical structure

Start with a candidate $x$ evaluated under decision context $Q$\.

Its multidimensional evaluation profile is\:

$$
\mathbf r(x\mid Q)=
\begin{bmatrix}
v_1(x\mid Q)\\
v_2(x\mid Q)\\
\vdots\\
v_n(x\mid Q)
\end{bmatrix}
$$

Each $v_i$ is a value derived from a declared criterion and value function.

For a creative treatment, the dimensions might be\:

- Evidence fidelity.
- Narrative relevance.
- Emotional impact.
- Brand compatibility.
- Visual clarity.
- Execution feasibility.

The profile should remain available even when a summary score is calculated.

**Two candidates, same overall score**

Illustrative normalized values, not measurements from the project.

| Dimension | Candidate A | Candidate B |
|--------|--------|--------|
| Evidence fidelity | 0.95 | 0.60 |
| Narrative relevance | 0.85 | 0.95 |
| Emotional impact | 0.75 | 0.95 |
| Brand compatibility | 0.85 | 0.85 |
| Visual clarity | 0.80 | 0.85 |
| Execution feasibility | 0.85 | 0.80 |

---

**Why this matters\:** the aggregate result can be similar even though Candidate A is more evidence-oriented and Candidate B is more emotionally powerful. The full profile explains the trade-off.

## 2\. Weighted scoring - its mathematics and assumptions

A common additive model is\:

$$
S(x\mid Q)=\mathbf w(Q)^T\mathbf r(x\mid Q)
$$

Or\:

$$
S(x\mid Q)=\sum_{i=1}^{n}w_i(Q)v_i(x\mid Q)
$$

For a conventional normalized additive value model\:

$$
w_i\geq0,\qquad \sum_iw_i=1
$$

The model is meaningful only if the value functions and trade-offs are suitably defined. In particular, the value functions must place criteria on interpretable scales, and the additive assumptions must be defensible.

A crucial distinction\:

**A weight is not an independent measure of importance.** In an additive value model, it represents the trade-off associated with a defined change across a criterion's value scale. If the criterion's scale or range changes, its weight may require recalibration.

For example, doubling the range of a normalized criterion without recalibrating its weight can distort the intended trade-off.

### What should not be conflated

| Quantity | What it expresses |
|--------|--------|
| Preference weight | The authorized trade-off or priority assigned to a criterion |
| Measurement reliability | How dependable the input measurement is |
| Model uncertainty | How uncertain an estimate or prediction is |
| Criterion range | The span of values being evaluated |
| Hard constraint | A mandatory condition for admissibility |
| Evaluation score | The result of applying an assessment rule |

A reliability value should not automatically be multiplied into a preference weight. That would make unreliable evidence appear less important rather than expressing uncertainty about what the evidence says.

## 3\. Hard constraints must be separated from scores

Suppose evidence fidelity is a mandatory requirement.

Define a feasibility function\:

$$
H(x)=
\begin{cases}
1 & \text{if all mandatory conditions pass}\\
0 & \text{otherwise}
\end{cases}
$$

Then the feasible candidate set is\:

$$
C_f=\{x\in C_0:H(x)=1\}
$$

Only candidates in $C_f$ proceed to the compensatory scoring process.

This is fundamentally different from assigning evidence fidelity a negative weight.

A negative coefficient can represent an undesirable direction in an evaluation model. For example, more unnecessary motion might reduce a visual suitability score. But no negative coefficient reliably expresses a mandatory prohibition. A large value in another dimension could compensate for it.

**The distinction is mathematical and architectural: penalties affect desirability; constraints affect admissibility.**

## 4\. Matrix mathematics - modelling interactions

A weighted sum assumes independent contributions. Sometimes this is insufficient.

Let $\mathbf r$ contain normalized criterion values. A quadratic interaction model can be written\:

$$
S(\mathbf r)=
\mathbf w^T\mathbf r+
\frac{1}{2}\mathbf r^TM\mathbf r
$$

Where $M$ is a matrix of declared interaction coefficients.

The quadratic term produces a scalar for a given vector $\mathbf r$\. It describes pairwise interactions between dimensions, rather than producing a new feature vector.

For example\:

- Subject visibility × caption density.
- Motion intensity × narrative complexity.
- Evidence specificity × claim complexity.

The factor $1/2$ is a convention that can prevent double-counting when using a symmetric interaction matrix. The precise parameterization must be declared.

A different operation, such as\:

$$
\mathbf y=A\mathbf r
$$

produces a transformed vector rather than an aggregate score. These are different mathematical uses of matrices and should not be confused.

## 5\. Multi-objective evaluation - preserve trade-offs

Sometimes no single candidate is best across all objectives.

Suppose two scene treatments have different profiles\:

A candidate is Pareto-dominated if another candidate is at least as good in all objectives and strictly better in at least one.

The Pareto frontier contains the non-dominated alternatives. It is especially useful when the system should expose trade-offs rather than silently decide which objective deserves priority.

## 6\. Sensitivity analysis - test whether a recommendation is stable

Consider a scoring model with weights\:

$$
\mathbf w=
[0.4,\ 0.3,\ 0.2,\ 0.1]
$$

The system should test how the ranking changes when reasonable weights or value scales change.

A recommendation that remains first across a wide range of plausible weights is more robust than one that wins only under a narrow weighting configuration.

This does not prove that the weights are correct. It identifies how dependent the result is on them.

For a consequential decision, sensitivity results should be retained alongside the recommendation, rather than hidden after the top candidate has been selected.

## 7\. Coding illustration - preserve profiles before aggregation

The following example illustrates separation of evaluation, eligibility and aggregation. It is not an approved project schema.

```python
from typing import Mapping, Sequence

def weighted_score(
    profile: Mapping[str, float],
    weights: Mapping[str, float],
) -> float:
    if set(profile) != set(weights):
        raise ValueError("Profile and weight dimensions must match")

    if any(weight < 0 for weight in weights.values()):
        raise ValueError("This additive value model expects non-negative weights")

    total_weight = sum(weights.values())
    if abs(total_weight - 1.0) > 1e-9:
        raise ValueError("Weights must sum to 1")

    return sum(
        profile[key] * weights[key]
        for key in profile
    )

def evaluate_candidates(
    candidates: Sequence[dict],
    weights: Mapping[str, float],
) -> list[dict]:
    results = []

    for candidate in candidates:
        # Keep hard constraints outside the score.
        if not candidate["mandatory_conditions_pass"]:
            results.append({
                "candidate_id": candidate["id"],
                "status": "INELIGIBLE",
                "profile": candidate["profile"],
                "score": None,
            })
            continue

        results.append({
            "candidate_id": candidate["id"],
            "status": "ELIGIBLE",
            "profile": candidate["profile"],
            "score": weighted_score(
                candidate["profile"],
                weights,
            ),
        })

    return results
```

The implementation deliberately retains the original multidimensional profile after calculating the aggregate. The score is a derived result, not a replacement for the information from which it was calculated.

## 8\. Activative application

Imagine the system has three possible treatments for a scene intended to demonstrate craftsmanship.

Treatment A is visually restrained, highly faithful to the footage and moderately emotional.

Treatment B is more dramatic, generates more emotional impact and uses stronger motion, but provides less clear evidence of the craft.

Treatment C offers a balanced presentation and is easier to execute.

The process should\:

1. Verify evidence and other mandatory conditions.
2. Build each treatment's multidimensional evaluation profile.
3. Assess each objective separately.
4. Calculate authorized aggregate scores where appropriate.
5. Identify trade-offs and potentially non-dominated alternatives.
6. Test sensitivity to weight and measurement uncertainty.
7. Recommend or select within the applicable authority.

The correct result might be Treatment A, Treatment C or a human review of A and B. There is no reason to force Treatment B to win simply because its emotional score is high.

## 9\. How this improves the future architecture

I recommend five design priorities\:

- **Hierarchical evaluation\:** maintain criterion-level, objective-level and decision-level results without automatically collapsing them.
- **Contextual weights\:** make weighting policies explicitly scoped to a decision context and version.
- **Interaction modelling\:** support nonlinear relationships when evidence demonstrates that independent contributions are insufficient.
- **Uncertainty-aware comparisons\:** test candidate rankings under uncertainty, not only point estimates.
- **Multi-objective outputs\:** allow ranked shortlists and Pareto alternatives alongside single selections.

The archive's Matrix of Edging, CSEAE, CCV, SDA and M0158 are valuable test cases for these requirements. They are not universal mathematical standards. The new system should be judged by how accurately it preserves meaning, handles trade-offs and supports decisions.

## 10\. Chapter 07 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **PLANNER** | Defines the comparison models, objective structure and mathematical dependencies. |
| **MAPPER** | Maps existing vector, matrix and scoring implementations and their meanings. |
| **CLASSIFIER** | Distinguishes preference, importance, reliability, uncertainty and constraint concepts. |
| **EXECUTOR** | Tests aggregation, interaction and ranking examples. |
| **AUDITOR** | Checks scoring assumptions, authority and constraints. |
| **VERIFIER** | Validates mathematical correctness, sensitivity and edge cases. |
| **HUMAN\_COMMANDER** | Approves the mathematical direction and policy implications. |

---

## What Chapter 07 establishes for Chapter 08

**Chapter 08 - Vector Geometry, Interactions &amp; Multidimensional Relationships**

Chapter 07 focused on representing and evaluating multiple dimensions, including their aggregation.

Chapter 08 should move deeper into the geometry and structure of multidimensional spaces.

I recommend concentrating on\:

1. Distance, similarity, direction, magnitude and projection.
2. Cosine similarity versus Euclidean, Manhattan and other distance measures.
3. Vector alignment, orthogonality and semantic relationships.
4. Bilinear models and interaction structures.
5. Clustering, neighbourhoods and latent geometry.
6. Context-dependent transformations and mapping between spaces.
7. Sparse representations and high-dimensional behaviour.
8. The limits of geometric similarity as a basis for decisions.

One distinction deserves special emphasis: **two entities can be geometrically close without being interchangeable, compatible or equally desirable.**

Chapter 08 should explain how we can use vector geometry to discover relationships while keeping semantic meaning, evidence and decision authority separate.
