# Chapter 06 - Features, Measurements, Classification & Uncertainty

*Transforming raw information into reliable representations without losing its meaning, origin or limitations.*

## 1. Representation quality begins before the vector

A mathematical representation is only as meaningful as the information and transformations that produced it. Raw media, observations, source documents, events and model outputs do not automatically constitute reliable features. They must be interpreted, measured, extracted or estimated through identifiable processes.

The architecture therefore needs a disciplined transformation chain: source information becomes observations; observations support measurements and classifications; these may produce derived features; and selected features become representations for a particular analytical or decision task. Each transformation can introduce assumptions, error, uncertainty or information loss.

The essential requirement is traceability. A coordinate in a feature vector should be explainable in terms of its meaning, source, transformation and validity.

## 2. Classification, measurement, estimation and feature extraction

These operations produce different kinds of information.

**Classification** assigns an entity or observation to a declared class. Its result may be categorical, hierarchical or multi-label. A classifier can return several plausible classes, but its prediction is not automatically a verified fact.

**Measurement** establishes a value through a defined method, instrument or procedure. Duration measured from media timestamps is different from an estimated duration derived from incomplete footage. Both may be useful, but they have different origins and limitations.

**Estimation** infers a value that is not directly established. Examples include predicted subject visibility, inferred emotional intensity or estimated semantic relevance. Estimates should preserve uncertainty and model provenance.

**Feature extraction** transforms raw information or existing properties into a representation relevant to a task. A feature may be directly observed, derived from multiple measurements or learned from media. It is not necessarily a domain attribute and should not be mistaken for an objective truth about the entity.

## 3. Feature definitions need semantic contracts

A feature should be defined beyond its name. Its meaning, represented subject, value domain, unit, extraction method, scale, applicable context and intended use must be established.

For example, “subject visibility” could mean the proportion of frames in which a subject is detectable, the proportion of image area occupied by that subject, or an assessment of how clearly the subject can be recognized. These are different features. Giving them the same name creates an apparently consistent vector whose coordinates do not have consistent meanings.

Feature definitions must also establish whether a value is continuous, discrete, categorical, ordinal, Boolean, probabilistic or composite. Mixed types are legitimate, but their mathematical operations must respect their semantics.

## 4. Normalization makes values comparable only under conditions

Different features can have incompatible scales and units. Normalization can support comparison, retrieval and mathematical operations, but it does not automatically make different concepts semantically equivalent.

Min-max scaling, standardization, robust scaling and domain-defined transformations have different assumptions. A normalized value depends on its reference population, time period, transformation and treatment of outliers. Changing that reference can change the meaning of the resulting coordinates.

The system should preserve original values alongside transformed values where interpretation, auditing or future recalibration requires them. Normalization must not erase units, hide outliers or turn ordinal categories into apparently precise continuous measurements.

## 5. Missing, conflicting and uncertain information

Unknown information must not be represented as zero by default. Zero can be a valid measured value; missingness means the value has not been established. Other conditions may include not applicable, not observed, withheld, censored, stale or unresolved.

Conflicting observations should remain identifiable with their sources and validity conditions. The system should not silently average incompatible assertions or select one simply because it is newer.

Uncertainty also has several forms. Measurement noise, natural variability, incomplete evidence and limitations in the model's knowledge are not identical. A prediction score should not be called a probability unless its probabilistic interpretation and calibration are established. Uncertainty may apply to an individual measurement, a feature extraction process, an entire vector or a downstream decision.

## 6. Uncertainty must survive transformation

Derived features inherit limitations from their inputs and can acquire additional uncertainty through extraction or modeling. When several measurements are combined, their dependence matters: correlated errors cannot safely be treated as independent.

Where appropriate, numerical representations can carry uncertainty intervals or covariance information. Categorical and semantic representations need their own uncertainty treatment; forcing all uncertainty into a single numerical confidence value would be misleading.

The architecture should therefore preserve uncertainty at the level where it originates and propagate it through transformations when mathematically justified. It should also distinguish uncertainty from quality: a measurement can be precise but irrelevant, or uncertain yet useful for exploratory retrieval.

## 7. Activative application and architectural conclusion

Consider a scene containing a craftsperson making a product. Its duration may come from media timestamps; subject visibility may be estimated by a computer-vision model; its narrative role may be classified; semantic relevance may be derived from an embedding comparison; and evidence fidelity may require human or source-based verification.

These values can coexist in a representation, but they are not equivalent forms of knowledge. The system must know which are measurements, predictions, classifications, derived features or verified assertions before deciding how they may influence a treatment.

The future architecture should make feature definitions, transformation lineage, units, validity, missingness and uncertainty explicit. This is not a requirement to impose one universal feature schema or confidence model. It is a requirement that every representation explain what its values mean, where they came from and what limitations accompany them.

The goal is not to eliminate uncertainty. It is to prevent uncertainty from becoming invisible as information travels through the decision system.

Core chapter: approximately 670 words. The following mathematical and implementation illustrations are supplementary.

## 1\. The transformation pipeline

I recommend treating the path from source information to decision representation as an explicit transformation chain.

This chain is logical rather than necessarily sequential in implementation. Different extraction processes may run in parallel, and a feature may be revised when new evidence arrives.

## 2\. Mathematical illustration - values with uncertainty

Consider a numerical feature vector\:

$$
\mathbf{x}=
\begin{bmatrix}
x_1\\x_2\\x_3
\end{bmatrix}
$$

Suppose its coordinates represent subject visibility, scene duration and visual stability.

A conventional vector stores only the values. A richer numerical representation could also retain\:

$$
R(\mathbf{x})=
(\mathbf{x},M,\Sigma,Q,P)
$$

Where\:

- $M$\: availability or validity information for each coordinate.
- $\Sigma$\: uncertainty covariance matrix, where appropriate.
- $Q$\: quality information about the measurements or extraction methods.
- $P$\: provenance and transformation lineage.

This is a conceptual representation, not a mandatory object schema. Covariance is appropriate for some numerical features, but not a universal representation of uncertainty for categorical or semantic values.

### A. Normalization

For a numerical feature, standardization may be expressed as\:

$$
z_i=\frac{x_i-\mu_i}{\sigma_i}
$$

Where $\mu_i$ and $\sigma_i$ describe a declared reference population.

This operation is only meaningful when the feature and reference distribution justify it. The original measurement and its unit should remain recoverable.

### B. Uncertainty propagation

For a differentiable transformation\:

$$
\mathbf{z}=f(\mathbf{x})
$$

A first-order approximation of covariance propagation is\:

$$
\Sigma_z\approx J\Sigma_xJ^T
$$

Where $J$ is the Jacobian of the transformation.

This matters because transformations can amplify or reduce uncertainty. It also exposes a limitation: assuming independent inputs when they are correlated can produce misleading uncertainty estimates.

### C. Confidence versus probability

A model output of `0.85` is not automatically an 85% probability that a classification is correct.

That interpretation requires a defined probabilistic model and appropriate calibration evidence. Otherwise, it should remain a model-specific score with a clearly stated meaning.

## 3\. Worked Activative example - the craft scene
[![The Art of Handmade Furniture: Spotlight on Indian Craftsmanship -  – Maravi](https://images.openai.com/static-rsc-4/ajY3qDcwA_jlS8TUca5lM9kITBFscankD8w7se0OkezRAHq52w1L7q5yqC5vxrNGEdA5rFEE7miz7Kv4zNUUczfLugWIECrb9I43WrmrKYfqb8sWt1vPSGsI_4KHsBE-G3ElGigezqqBUxlGrs1UsDXNayH5xQgDGjZwWcEB7s-tuMuyzmMaUKcNhNH-mJSK?purpose=fullsize)](https://maravi.co.uk/blogs/news/the-art-of-handmade-furniture-spotlight-on-indian-craftsmanship)

[![Carpenter working in his workshop, wide shot](https://images.openai.com/static-rsc-4/2kpe9pfJVaT4tERXR3MS4GKw2Ev3X4eXFv3EZVNXS41gxGRDi9lUGiz-Eb7i06UT69TSpEQUWjd75vwg7PNnmxQOnuU0AXDMp2NKC4oVYNomRc9_ofYS7GI-JnCgHhOTZPGd9ZcnH1Pen5uwcWHF5PR9z7-b6YNPVTEt0HmFwa6J_aef2C82ivYU_CCppFvI?purpose=fullsize)](https://media.gettyimages.com/id/641205584/photo/carpenter-working-in-his-workshop-wide-shot.jpg?b=1&s=612x612&w=0&k=20&c=o65cQqXD0bYnti53hNsaooKbLALQUF_R81JAQxPHj-s=)

[![Hand-Carved Wood Bowl Box – www.thewitchesmoon.com](https://images.openai.com/static-rsc-4/D4MYUdEWC5gzqqwTNdrlSA_EX3It7nTK8E6Fe04GlzkNy1eCLqDh8-0czaacvI-y1vchIfh7JNi_FhPSPKjO-oQsT3Tsg5-50bN6Ok9hksZrabAnD27Id69YX88JjvUGk7C6Jc8mYoXPnzkb0vAziNoaqxmf9VKxA5nyFzI-s1mDdKNJiJL1FtaKnlBT0Ldo?purpose=fullsize)](https://thewitchesmoon.com/products/hand-carved-wood-bowl-box)

[![The Artisan Atelier](https://images.openai.com/static-rsc-4/ZxldMHrjTBJ6B5W9JSYvo2qpyebcJGnLeAJa-mp-TayJqv7n0lPlV-ZTubLKT04zVAxIdjD-LTXZX9ykeFC-Htv4HYscgDwDl2_EMv3E4N5enJtonJvh-3KXhs-cAKIVBo55P1Egi698nQYBNgQ1YOxldx9vZ5XJojF3_rt3KU7KCyyaY83KNLhGBEElJPjb?purpose=fullsize)](https://ideal.house/es/profile/14052)

[![Blog  — WOODPULSE](https://images.openai.com/static-rsc-4/bOF2mwdelr-SPn5vW3YAIF4cZVkFSBg37l4rJOrbHx6wf--dzFE5MI6yATtZ0d4E3anh3d4JwVW6kSgBVoc-KPJFpWoLDLcGqeP97ZrK-AE68DuYuKYr0yzHJ2Cd2sC6oqNRVqG-jMgIC1Eg4Gts3iHnG1AgWJVOsWnQSlWNzRItRtc2HjI0CEV7YgbbnqJW?purpose=fullsize)](https://woodpulse.de/blog)

[![Detailed view of a handcrafted wooden bowl featuring a prominent polished knot and rich grain textures, resting on a wooden surface](https://images.openai.com/static-rsc-4/hpHZ3YoDjY7BfBX7JLMyKo9u8Vj4lGXF7NTOksE7nJbLwvozlwtvdPnVFA0q-EYRD433yCmlD3Eacbpq6TT8jIDF-n80H9RIl_1xXixtENKT1tFNx_RZnfaInYtm_TGYw5-5Oiw3GSb_LFksTmxX0vzVec84CaGnULhRcDFDc-3NMfzTxUF6F68kOOvB4etW?purpose=fullsize)](https://media.gettyimages.com/id/2259839537/photo/detailed-view-of-a-handcrafted-wooden-bowl-featuring-a-prominent-polished-knot-and-rich-grain.jpg?b=1&s=612x612&w=0&k=20&c=d3ayzfNbkjOmV-3fNvW7vG4G_iqkZksuol48I16bBGQ=)

[![About](https://images.openai.com/static-rsc-4/dMTtgy8At5Z2azRtzw8Jpm29p9A0CpSKIM1R6XTCZHE9g-_A7zRA0ymTwrarVusLxh6gxptmjeUHkmVPC0cdyRBQkE8zN2AvT2V2A6aid_9L3I-8s4TelRL6WbgrIEjr15nw_T1bydQ1098MPNM1F4Rm0eYf2eRco5Vkx1zdDYm1UceeAlZNiSRnUfvGBNyh?purpose=fullsize)](https://www.sbjoinery.co.uk/about)

[![VRT MAX](https://images.openai.com/static-rsc-4/g_BXXBj8Q1tZu8JFUQhNtZC-HdhaG8Us6nDI4oDP7hCXwCvRe2NNcULo4mVANJk6QD_YiO6jltx00dSatrE10eABgopZZORjClAmXqqB0qrc7gyRuiieNmNYYhGW6NC3pf9I2ApvqgDy_eXKGirAFcooPxb4-Vh_jTqcUjPDEQf3OXqd6bOiQACHRJuJ2anJ?purpose=fullsize)](https://www.vrt.be/vrtmax/a-z/de-repair-shop/1/de-repair-shop-s1a1/)

[![Jarrón decorativo hecho a mano florero de madera tallado objeto de decoración  613729073 - BUY HANDMADE GOODS at MADEHEART.COM](https://images.openai.com/static-rsc-4/f5fl7bbmTSEGJOOOXld3EHIOqUexwnb13J8s8ilJSUGi3FRt_FzIUtc2T4S65jVKb3WhS8txBzJVZI0jgKltWpmRBqQgJsV8yM0C3A2VDxZrR-aAoJ_FmW2JYHYfvqPvC6_flgE10Caz6m7ulIAxbkXPYR40VUggSq0MBwPST9KbC8KAGGJAjJYbqFPInNFG?purpose=fullsize)](https://madeheart.com/es/product/613729073/jarron-decorativo-hecho-a-mano-florero-de-madera-tallado-objeto-de-decoracion.html)

[![3 làng nghề truyền thống ở Đồng Nai lưu giữ tinh hoa Việt](https://images.openai.com/static-rsc-4/ORHI8fPbTk9rRG3kQqMVTiDtrI3iXVBD82e_qk1luP4PW4tEu9HXT4yN441twIIL8rPJaQadXOrsGE-_L_KfgEvWAWWmbrl-UIisgh20DrQuw5rMhFa33Q29Kwuu-Domc_ORXm8sq06jTwj6bpM0CywoghFhQshdC1a8X2i9202vAftvxaB8Yvv0fiBw3_O_?purpose=fullsize)](https://dulichvietnam.com.vn/lang-nghe-truyen-thong-o-dong-nai.html)

Consider one scene used to demonstrate craftsmanship.

| Information | Result type | What must be preserved |
|--------|--------|--------|
| Clip duration | Measured value | Milliseconds, timestamp source and measurement method |
| Subject visibility | Model estimate | Model version, frame sampling and uncertainty |
| Craft process category | Classification | Taxonomy, predicted class and classification provenance |
| Semantic relationship to craftsmanship | Embedding-derived similarity | Embedding model, space and comparison target |
| Claim supported by footage | Evidence assessment | Source references, claim scope and verification status |
| Visual stability | Measured or estimated feature | Operational definition and extraction method |

The critical insight is that these six results must not automatically be treated as six equally trustworthy numerical dimensions.

For example, a high semantic similarity between footage and the concept of craftsmanship does not prove that the footage demonstrates the claimed process. Semantic retrieval can find relevant footage; evidence verification establishes whether the claim is supported.

## 4\. Coding illustration - preserving epistemic status

This is illustrative Python, not an approved project schema.

```python
from dataclasses import dataclass
from typing import Optional, Literal

ValueStatus = Literal[
    "OBSERVED",
    "MEASURED",
    "ESTIMATED",
    "PREDICTED",
    "MISSING",
    "NOT_APPLICABLE",
    "CONFLICTED",
]

@dataclass(frozen=True)
class FeatureValue:
    feature_id: str
    value: Optional[float]
    unit: Optional[str]
    status: ValueStatus
    source_ref: Optional[str]
    method_version: Optional[str]
    uncertainty: Optional[float] = None

subject_visibility = FeatureValue(
    feature_id="subject_visibility",
    value=0.82,
    unit="ratio",
    status="ESTIMATED",
    source_ref="asset_001",
    method_version="visibility_model_v2",
    uncertainty=0.06,
)
```

The example keeps the value separate from its epistemic status and provenance. In a real implementation, uncertainty would require a declared interpretation: for instance, a standard deviation, interval width or model-specific uncertainty measure. Those are not interchangeable.

## 5\. Design principles to carry forward

I recommend six principles for the future representation architecture\:

1. **Semantic identity\:** a feature name must have a stable and explicit meaning.
2. **Traceable derivation\:** every derived feature must have a discoverable path to its inputs and transformation.
3. **Epistemic preservation\:** observed, measured, inferred, predicted and verified values remain distinguishable.
4. **Missingness integrity\:** unknown, zero, not applicable and conflicting values remain different states.
5. **Contextual comparability\:** normalized values must declare the reference population and transformation.
6. **Uncertainty propagation\:** transformation must not silently erase uncertainty or invent precision.

These principles should be tested against existing implementations and improved where necessary. They are design requirements, not an instruction to preserve every current feature definition.

## 6\. How this connects to the existing architecture

The updated Phase 0 inventory and current source material provide useful starting points\:

| Existing source | Contribution to investigate |
|--------|--------|
| `V2_Activative_Domain_Contracts_and_State_Machines.md` | Evidence, provenance, observations, state transitions and domain contracts. |
| `V2_Conscious_Sequencing_and_Expression_Acquisition_Engine.md` | Ingredient quality dimensions, acquisition and evaluation processes. |
| `V2_Semantic_Discernment_Architecture_Artifact_Taxonomy.md` | Distinct semantic evaluation metrics and artifact categories. |
| `V2_Matrix_of_Edging.md` | Evidence fidelity and candidate evaluation dimensions. |
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | Runtime measurement units and compiled representations. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Bounded judgments, evidence checks and separation of confidence from probability. |

These sources are prior implementations and domain-specific approaches. They should be tested against the new requirements, not used to define all future feature and uncertainty semantics.

## 7\. Chapter 06 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **MAPPER** | Trace features and measurement definitions to source documents, methods and owners. |
| **CLASSIFIER** | Distinguish types of values, classifications, estimates and missingness. |
| **PLANNER** | Define the transformation and dependency pipeline. |
| **EXECUTOR** | Test feature extraction and numerical transformations in bounded examples. |
| **AUDITOR** | Check provenance, units, validity, authority and epistemic-status preservation. |
| **VERIFIER** | Test uncertainty, missing data, normalization and transformation correctness. |
| **HUMAN\_COMMANDER** | Approve the conceptual standards and proposed architectural changes. |

---

## What Chapter 06 establishes for Chapter 07

**Chapter 07 - Multidimensional Vectors, Matrices &amp; Weighted Scoring**

Now we have defined how values are produced and how their meaning and uncertainty should be retained.

Chapter 07 can concentrate on the mathematics of comparing and combining dimensions.

I recommend examining\:

- Weighted linear scoring and its assumptions.
- Vector similarity, distance and geometric interpretation.
- Dimension weighting versus dimension importance.
- Negative contributions versus hard exclusion constraints.
- Separate category-level and objective-level scores.
- Normalization and weight sensitivity.
- Non-compensatory and compensatory evaluation.
- When a vector should remain a vector instead of becoming one scalar.

One particularly important question will be whether a dimension's weight represents its importance, the decision-maker's preference, its reliability or some combination of these. Those concepts should not be collapsed into one number.

That distinction will become foundational when we begin designing the Preference &amp; Decision Ontology.
