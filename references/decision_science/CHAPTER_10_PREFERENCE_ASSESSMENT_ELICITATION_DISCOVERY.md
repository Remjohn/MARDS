# Chapter 10 - Preference Assessment, Elicitation & Discovery

*How a system discovers what subjects value and establishes the strength and reliability of preference evidence.*

## 1. Preferences must be discovered, not invented

A preference model is only useful when it has a defensible basis. A system cannot simply assign weights to dimensions and claim that those numbers represent what a business, individual or audience values.

Preferences can be explicitly expressed, revealed through choices, inferred from observed behavior or estimated from contextual information. Each route provides different evidence. A direct declaration may be clear but incomplete; an observed choice may be genuine but constrained by availability; an inferred preference may reveal a useful pattern but remain uncertain.

The architecture must preserve how a preference was obtained, whose preference it represents, the circumstances of the assessment and the strength of the evidence. A prediction must not quietly become an approved preference, and a single behavior must not be treated as a permanent value judgment.

## 2. Explicit preference elicitation

Explicit elicitation asks a subject to communicate what they value. Methods include direct statements, ratings, rankings, pairwise comparisons, trade-off questions and selection between alternatives.

These methods do not provide identical information. A rating expresses an assessment on a declared scale; a ranking establishes relative order; a pairwise comparison establishes a preference between two alternatives; and a trade-off question explores what a subject would sacrifice to obtain something else.

The method should match the question. Asking someone to rate visual energy does not necessarily reveal how much visual energy matters relative to evidence fidelity. Likewise, asking for a single favorite does not reveal the acceptable range of alternatives.

Elicitation should allow uncertainty, indifference, conditional answers and refusal to express a preference. It should not force every subject to produce precise numerical weights when they cannot meaningfully do so.

## 3. Observed behavior and revealed preference

Choices and repeated behavior can provide evidence of preference. A subject who repeatedly selects restrained visual treatments may be expressing a consistent preference, even without explicitly describing it.

However, behavior is not a transparent window into values. Choices can reflect availability, price, time pressure, limited alternatives, social expectations, habit or mandatory conditions. A selected option does not necessarily represent the most preferred option among all possible alternatives.

The system must distinguish the observed action from the preference interpretation derived from it. Repeated, contextually comparable choices provide stronger evidence than isolated events, but do not automatically prove a universal or permanent preference.

## 4. Inferred and contextual preferences

A system may infer preferences by combining evidence from behavior, declarations, context and relationships. It can estimate that a particular audience segment responds favorably to process demonstrations or that a business consistently favors natural visual treatments.

Such estimates must retain their inferred status. The model, data, context, population and validity period should be identifiable. Audience-level predictions must not be attributed to every individual, and an inferred preference must not silently become an organizational instruction.

Conflicting signals are useful information. A subject may explicitly prefer one approach while repeatedly choosing another in a constrained situation. The system should investigate the discrepancy rather than arbitrarily discarding either source.

## 5. Comparative assessment and trade-offs

Preference becomes especially informative when alternatives are compared under controlled conditions. Pairwise comparison, ranking, best-worst selection and structured trade-off exercises can reveal relative priorities that isolated ratings cannot.

For example, a business may prefer both strong storytelling and restrained visual expression. Asking which alternative it favors when those qualities conflict can reveal a trade-off that two independent ratings would hide.

Comparisons must declare which characteristics vary and which remain fixed. Otherwise, a subject may choose an alternative for a reason unrelated to the dimension being assessed. The system should also recognize indifference and incomparable alternatives rather than manufacturing a strict order.

## 6. Adaptive elicitation and learning

Not every preference question needs to be asked. Adaptive elicitation selects questions that are expected to reduce relevant uncertainty or distinguish between competing preference models.

A system may ask about a specific trade-off when two models would produce different recommendations. Once sufficient evidence exists for the current decision, it can stop asking and proceed with the permitted level of uncertainty.

Feedback and later outcomes can refine preference estimates, but they do not automatically prove that an earlier choice was mistaken. Satisfaction, selection, engagement and task success are different signals. Their relevance depends on the objective being assessed.

## 7. Uncertainty, stability and responsible use

A preference may be strongly established, weakly inferred, context-dependent, outdated or unresolved. Assessment should preserve these conditions and distinguish confidence in the evidence from the strength of the preference itself.

The system must also consider whether the subject was represented fairly, whether sufficient alternatives were available and whether the assessment context supports the conclusion. For audience research, aggregation must not conceal meaningful differences between groups or imply that a segment represents every individual.

Preference discovery should be proportionate to its purpose. The system should use relevant information, respect applicable permissions and avoid inferring sensitive personal characteristics merely to improve recommendation performance.

## 8. Activative application and architectural conclusion

A local business may explicitly request restrained visual expression, consistently approve natural-light treatments and receive audience feedback favoring close demonstrations of craftsmanship. These signals can inform the preference model, but they have different origins and authority.

The system should preserve the explicit business declaration, the observed approval history and the audience response separately. It can then assess which preferences apply to the current objective and identify trade-offs requiring review.

The future architecture should support multiple assessment methods, contextual preference estimates, comparative discovery, uncertainty and governed updating. The goal is not to ask more questions or infer more behavior. It is to obtain sufficient, relevant evidence to represent preferences accurately, explain their limitations and use them within the correct decision authority.

Core chapter: approximately 680 words. The following mathematical and implementation illustrations are supplementary.

## 1\. Five routes to preference evidence

Preference discovery should not be one generic operation. I recommend five distinct evidence routes, with a sixth mechanism for resolving conflicts.

An important distinction: observed approval is not always a preference. It can be a consequence of limited options, time pressure or compliance with another requirement. The system should retain the circumstances around the observed choice.

## 2\. Mathematical illustration - pairwise preference assessment

Suppose a business is comparing two possible visual treatments, $A$ and $B$\.

A pairwise assessment records\:

$$
A\succ B
$$

This means that the subject expressed a preference for $A$ over $B$ in the specific comparison context.

A model such as Bradley-Terry can estimate relative preference strength\:

$$
P(A\succ B)=
\frac{\exp(u_A)}
{\exp(u_A)+\exp(u_B)}
$$

Where $u_A$ and $u_B$ are latent utility parameters inferred from comparison observations.

This can be useful when many alternatives must be compared. But several qualifications matter\:

- The result is a model-based preference estimate, not a directly declared numerical weight.
- It depends on the comparison population, context and assumptions.
- It does not automatically capture indifference or contradictory preferences.
- A probability estimated by the model is not a guarantee of how the subject will choose next time.

### A second example: stated versus observed preference

Suppose the business explicitly states a preference for restrained movement, but its approval history includes several high-motion sequences.

We should not simply average the two signals.

A useful representation is\:

$$
P_{\mathrm{explicit}} \ne P_{\mathrm{observed}}
$$

The discrepancy becomes a reason for further assessment. Perhaps the business prefers restrained movement generally but accepts energetic movement for product launches. Context may resolve the apparent conflict.

## 3\. Adaptive elicitation - ask questions that change the decision

Imagine two plausible preference models\:

- Model A favors evidence clarity over emotional intensity.
- Model B favors emotional intensity over evidence clarity.

If both models recommend the same candidate, asking the business another question may add little value.

But if they recommend different treatments, a focused comparison may be valuable.

This can be described through expected information gain\:

$$
IG(q)=H(\Theta)-\mathbb E_{a\sim q}[H(\Theta\mid a)]
$$

Where\:

- $\Theta$ represents the uncertain preference model.
- $q$ is a proposed question.
- $a$ is a possible answer.
- $H$ is entropy.

A question with high expected information gain may help distinguish between competing models.

However, information gain alone should not decide which question to ask. Relevance, subject burden, privacy, permissions and the value of the resulting decision must also be considered.

## 4\. Preference evidence should remain separated

I recommend maintaining a conceptual distinction between these evidence states\:

| Evidence condition | Meaning |
|--------|--------|
| Explicit | Directly stated by the subject |
| Elicited | Obtained through a structured assessment |
| Observed | Derived from recorded behavior or choices |
| Inferred | Estimated through a model |
| Inherited | Applied from an applicable parent scope |
| Confirmed | Subsequently acknowledged or approved by an authorized subject |
| Contested | Conflicting evidence or assertions remain unresolved |
| Expired | No longer valid for the current context or period |

These describe evidence and authority conditions, not preference strength.

For example, a subject may explicitly express a weak preference or an inferred preference may have strong supporting evidence. The source of a preference and the strength of a preference must be separate dimensions.

## 5\. Worked Activative example - discovering a brand's visual preferences
[![53 Atelier idées à enregistrer en 2025 | interieur, atelier ceramique, atelier poterie et bien plus encore](https://images.openai.com/static-rsc-4/ft7xWZoebZ1hkCrWjoGmiovXzz4x7LMpFrIU6VYtnNYyiOUgFnYeYqk3e-n0fF_mBkpORpx8TlQB1TYIf_qv_qHxubAbFZ8t6oFmdqoF0Bo6OWanush2tcPFGYXXLfXsg0WItlgGS2TRAxKMGqxIjwJKWxBDyj-b42MX2pa0_Y88B9GS3ACPiB8PmTF4chPJ?purpose=fullsize)](https://fr.pinterest.com/christellewery/atelier/)

[![WADN London | We Are Design Nxtion](https://images.openai.com/static-rsc-4/CLMMXuHik7xNRhg-mPhnwLYpqUH9lWQnS_pcQYt4C3BFCvb7wDVKc3qPirDgaGwwpTNozSQD1KmKZ9h6Qp01iOj98hmbIGu60D8l7A4mmBFHCtlpH4eV8LD7OB5cm4I9s6j0L8bL6dJdjF78O-1u1S72i2NHbRjRABqsY5Z7UGToAFEVc3NdKCzNjZLMRZi-?purpose=fullsize)](https://www.wearedesignnation.com/about)

[![品牌故事与匠心传承 - 鸿锦高端实木定制家具 | Hongjin Furniture](https://images.openai.com/static-rsc-4/5hEz5wVQzq64U8m6qYg95rKQNDSYxEMzxGxHuG-P2wIJ2zugahd--FiNuwQNMTZhcbIdRgTLDuxxHskom1xbn3wdx4hHgGHMQIO7mTd4PGM9r7HUpeqy25Q9ZY-GYtt-PBtJzGvgFpBmALl8ZvOx5GKTJdn61hrgl-kOX1x5i6hQvl_iw3dbjD_dOumw6wGU?purpose=fullsize)](https://www.leesartliving.com/zh/about)

[![Behind the scenes of Mira Kaua'i — Mira](https://images.openai.com/static-rsc-4/3Wd6D3hURtIJa_VRTkQYx6qI-Qt2IPgYXHwaDafc18BsGA_w3OsVMX48GnNnT_Ejq9K3V4oSD2KyX8S52IARpb4o1dHCLSrFyc29xcFLIcnHyJZ0McodkhGrwhy6bciBWkp0gDgl_Olw8OjFGHCv9iuWORGOzCGwCAptlAaZpDTQTH2-K-p8SMP4Ev1aB1HR?purpose=fullsize)](https://www.mirakauai.com/blog)

[![Custom Jewelry Design in Colorado Springs](https://images.openai.com/static-rsc-4/O6POlx0Ms22fmH5VdrTrg5csghnHBgK7P8kx3qu9sgVOcBziizqGgqNnQOQ19ZQXTY-XMX4p9SmrdyrTQoCv5wWhYxneKISnTfFPJ96mvvT5btcEJecZqjHsBeZsD8qKECnnXuR2Pb5C7FYupSueGlkUrkqzCHlQQhwR259aUFZTtYdRxptMn9VlajJvIYGM?purpose=fullsize)](https://www.ccspermanentjewelry.com/post/discover-the-art-of-custom-jewelry-design-in-colorado-springs)

[![Scale in Legno Artigianali - Produzione Italiana di Qualità](https://images.openai.com/static-rsc-4/iw6HCrEhPFkbkIWY5etj6Z8DoSWs1aw52wDesw653XsaUUc9DRGIY692gJCSAUS0aT39VeOeOQHthjtse4x37yZuA_pQYOwT-_6KtZ4_-zKHQgz5DqAokdtQgwXrdhWHQrdz67KIaUbWIjFjgDOZ8aBoi230x-P5NhfjeqGiNWTuB9BotDbgqmCPlphuTQGs?purpose=fullsize)](https://vectorvaultprime.click/)

[![Female Artisan in Sunlit Shop](https://images.openai.com/static-rsc-4/t2cZH4b0S8He_I_AxDCYTtPT0YFO9yegX1-SY6fUDYDgYOBIXiUpDDUhL79v5iVnqmA4JNwxgjz-3TGh1F75X5p78yeES1-LnFPsCFOjLYsmAhUPi7NeU78knwx9G0t3SVDkgetsG84s0HOD4BEhSCUeXKvGkpQugPeaDi7C8V7szT-TO7JhasRrZJQE6PaR?purpose=fullsize)](https://media.gettyimages.com/id/1146296316/photo/female-artisan-in-sunlit-shop.jpg?b=1&s=612x612&w=0&k=20&c=BIK6eh46g-_l7MZayGdFZizQglQI-619-L5WZjGsPLk=)

[![Belong to Yourself: The Story Behind Poelle Atelier’s Brand Philosophy](https://images.openai.com/static-rsc-4/t6ps5cn83aOgpgpQPFZE5FiUfWrwv0CDuZjfIMXIHbptmnOMncZKh3XOckjJZRITSikWRQK_iYwBTWUrmqeq2kOLa_3gtsuLH3Z6VDh9MBPzusoC_OeY8nldohMx8A_V98ztAaOqdkVl1TBLvulvSAbSx0Mm1QRYYiAW5V-vKC7xtuLSN6GKOFivqY1UHT59?purpose=fullsize)](https://poelle.com/blogs/about/belong-to-yourself-the-story-behind-poelle-atelier-s-brand-philosophy)

[![嘖嘖zeczec群眾集資平台集眾人之力，打造創生舞台 相挺地方好物好事 - 微笑季刊：2023夏季號《我們的生活在地方》 - 微笑台灣 - 用深度旅遊體驗鄉鎮魅力](https://images.openai.com/static-rsc-4/Dex0-Crb-WO45dAcW7Fh05efstKbEETZJKWuolSP40cfXldW-x6ZvHBkjuILjxFFXvTQDKDgLFEqjyZOUv5vVgASHJaF7dWwYH-uqnVkRsucOr56SQu-AXJTpBCxtoLo6h2rRkKYHQGFra_jWLwB0AkAUGdf5UtdFGZ72hou8RHIO2UEfHEwyjjOfkBVkOdl?purpose=fullsize)](https://smiletaiwan.cw.com.tw/article/6451)

[![Woman Artisan Working with a Press](https://images.openai.com/static-rsc-4/XjpdvXZ2sbUbhChMA4xeYr-g5fojcVPsOYheV2cMVo-dEE1XgOnVSJLdj_VqnXNXNtiBR63X-kC4Ilr5inJq9HNutVuReOfXNy6IWRsYZIwv8doX3ZW5N4he_cEYOAmlZSPcXxkBTRUOYBIWgWMfCRUrthYiMTFugIwKrptWCpoPNuWz0kJGWSxLBnZZR1i1?purpose=fullsize)](https://media.gettyimages.com/id/1251099585/photo/woman-artisan-working-with-a-press.jpg?b=1&s=612x612&w=0&k=20&c=rmHQjInumrJAjeFx8oHYBIFUjFrmQlRti09T3P-rht4=)

[![A woodworker is making a craft out of wood. Creating crafts using Japanese joinery techniques.](https://images.openai.com/static-rsc-4/_wCblwMUkQEPARVCBsXRk7aizNrU7Pnmxoaorvb0Lw3b6eHxHgXanDLc_dajkBr0FiYl2l8My-dzL1iBGG-6OJbgCwkCwRb8w1LdZ2oAtbxQGcki-AfuFfv_0gT0Xwpw9EHyxAR7OpLxMFKFi3DBnetnRPU_J8-DrqrBf8oM75nsPxa8r6FuH-fximKrsHA7?purpose=fullsize)](https://media.gettyimages.com/id/2285748011/photo/a-woodworker-is-making-a-craft-out-of-wood-creating-crafts-using-japanese-joinery-techniques.jpg?b=1&s=612x612&w=0&k=20&c=n83PNIJS3bXHUcWv1su4hAbFtKDTJM2IydF2fnECLf8=)

[![Atelier du Cuivre - VILLEDIEU-LES-POELES-ROUFFIGNY : Normandie Tourisme](https://images.openai.com/static-rsc-4/uNRH4Y_lVZGhYqUesMq24e2eiBDOgeh3IIQCbVYbger1jvedxMafiirKtUq8U9chTS2iNgMx8Dotd7CwY02d6tpvSpqpv3bFQ3Csl7KUfGS_rIfOPr2Ei4aENXU1kaZWk5H7Gk8DSKhvzx8aLWhd_VnWtXjS2Yql4aPCjwMJtBdJ5Qj2DH6ycFrVvWNi6s7Y?purpose=fullsize)](https://www.normandie-tourisme.fr/sites-lieux-de-visites/atelier-du-cuivre/)

Suppose a business wants to develop a reusable visual preference profile.

We begin with three possible visual treatments\:

| Treatment | Characteristics |
|--------|--------|
| A | Natural light, restrained motion, wide process coverage |
| B | Strong contrast, dynamic close-ups, energetic movement |
| C | Balanced lighting, moderate motion, detailed craft emphasis |

The system could assess preference through several stages.

**First\:** record the business's explicit creative declarations.

**Second\:** show controlled comparisons where only one or two relevant visual characteristics change.

**Third\:** analyze past approvals, while preserving the original project and objective context.

**Fourth\:** compare the evidence. Does the business consistently favor natural lighting, or was that preference specific to documentary work?

**Fifth\:** present unresolved disagreements rather than automatically generating weights.

The resulting profile may reveal that the business prefers treatment A for documentary storytelling but treatment C for promotional content. That is a more useful outcome than assigning one permanent visual preference score.

## 6\. Coding illustration - keeping preference evidence distinct

This example illustrates the distinction between an assertion, an observed choice and a model inference. It is not an approved project schema.

```python
from dataclasses import dataclass
from typing import Optional, Literal

EvidenceKind = Literal[
    "EXPLICIT",
    "ELICITED",
    "OBSERVED",
    "INFERRED",
    "FEEDBACK",
]

@dataclass(frozen=True)
class PreferenceEvidence:
    subject_ref: str
    dimension: str
    evidence_kind: EvidenceKind

    preferred_condition: Optional[str]
    context_ref: str
    source_ref: str

    confidence: Optional[float]
    observed_at: str

evidence = [
    PreferenceEvidence(
        subject_ref="business_001",
        dimension="camera_motion",
        evidence_kind="EXPLICIT",
        preferred_condition="restrained",
        context_ref="documentary_format",
        source_ref="brand_declaration_001",
        confidence=None,
        observed_at="2026-12-01",
    ),
    PreferenceEvidence(
        subject_ref="business_001",
        dimension="camera_motion",
        evidence_kind="OBSERVED",
        preferred_condition="energetic",
        context_ref="product_launch_project",
        source_ref="approval_event_018",
        confidence=None,
        observed_at="2026-12-12",
    ),
]
```

Notice that the example does not automatically calculate a single preference value from the two records. It preserves their differences so a later assessment can determine whether they reflect contextual preferences, a genuine conflict or insufficient evidence.

## 7\. What I recommend developing beyond basic preference models

The next architecture should support\:

1. **Multi-method elicitation\:** ratings, rankings, pairwise comparisons, trade-off exercises and direct declarations.
2. **Evidence-aware preference assessment\:** keep the source and epistemic status of every preference signal.
3. **Contextual preference discovery\:** understand that preferences can change with objectives, formats, audiences and circumstances.
4. **Adaptive questioning\:** ask only questions that can materially improve the current decision.
5. **Preference conflict analysis\:** identify discrepancies between explicit declarations, behavior and inferred results.
6. **Temporal refinement\:** update estimates without rewriting historical assertions.
7. **Human confirmation\:** provide an authorized path to confirm, correct or reject inferred preferences.

One further recommendation: preference assessment should measure not just what the subject favors, but also what they consider acceptable, unacceptable, negotiable or uncertain. This will become important in Chapter 11 when we develop preference profiles and value functions.

## 8\. Existing architecture to examine

The relevant prior material includes\:

| Existing source | What it can contribute |
|--------|--------|
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | Preference profiles, entity-specific vaults and preference inheritance. |
| `V2_Conscious_Sequencing_and_Expression_Acquisition_Engine.md` | Assessment instruments, evaluation gates and feedback processes. |
| `V2_CCV_Combinatorial_Controlled_Variation.md` | Structured alternatives and controlled variation for comparative assessment. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Bounded judgments and the distinction between model evidence and decision authority. |
| `V2_Activative_Domain_Contracts_and_State_Machines.md` | Event history, provenance and governed state transitions. |

These sources should be evaluated as previous approaches. The new design needs to establish which assessment methods are missing and whether the current mechanisms support contextual, multi-subject and uncertainty-aware preference discovery.

## 9\. Chapter 10 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **MAPPER** | Maps existing preference evidence, assessment processes and feedback sources. |
| **CLASSIFIER** | Distinguishes explicit, elicited, observed, inferred and confirmed preference evidence. |
| **PLANNER** | Designs the assessment flow and adaptive question strategy. |
| **EXECUTOR** | Tests comparison methods, preference inference and controlled assessment examples. |
| **AUDITOR** | Checks attribution, permissions, scope and evidence integrity. |
| **VERIFIER** | Tests conflicting signals, uncertainty, bias and assessment reliability. |
| **HUMAN\_COMMANDER** | Approves preference assessment principles and authorized confirmation rules. |

---

## What Chapter 10 establishes for Chapter 11

**Chapter 11 - Preference Profiles, Value Functions &amp; Contextual Weights**

We now know whose preference is being represented, where it applies and how evidence about it can be obtained.

Chapter 11 should finally address the mathematical representation of preference itself.

I recommend concentrating on\:

1. Preference dimensions and multi-dimensional preference profiles.
2. Preference strength, indifference, tolerance and acceptable ranges.
3. Value functions and transformations from raw criteria into preference value.
4. Contextual weights and conditional priorities.
5. Trade-offs, preference curves and diminishing or increasing marginal value.
6. Separate representations for importance, preference, confidence and reliability.
7. How individual and collective preferences become decision-ready without erasing disagreement.

The most important question is not simply how to calculate weights. It is **how to translate what a subject values into a mathematically defensible decision model while preserving the meaning, source and uncertainty of those values.**
