# Chapter 09 - Preference Subjects, Ownership & Scope

*Establishing whose preferences matter, who may express or change them, and where they apply.*

## 1. A preference must belong to a defined perspective

A preference is not simply a positive or negative value attached to an entity. It expresses how a particular subject favors one condition, alternative or outcome over another, under a particular context.

The same creative treatment may be preferred by a business owner, rejected by a brand manager, considered appropriate by an editor and predicted to appeal to a particular audience segment. These are not necessarily contradictions. They represent different perspectives with different interests, knowledge and authority.

A preference architecture must therefore establish who the preference concerns, who expressed or inferred it, which decisions it applies to, and who is entitled to approve or change it. Without these distinctions, preference data becomes an undifferentiated collection of opinions and model predictions.

## 2. Distinguish preference subject, source and authority

The **preference subject** is the person, organization, collective or defined entity whose preferences are represented. The **asserting actor** expresses a preference on that subject's behalf or provides an assertion about it. The **evidence source** supplies observations or information from which a preference may be inferred.

The **custodian** maintains the relevant preference information, while an **authorizing actor** determines whether it may govern a particular decision. The **beneficiary** is the person or group whose interests an intended decision is expected to serve.

These roles can overlap, but must not be assumed to be identical. A research system may infer an audience preference without having authority to declare it an organizational preference. An editor may manage a creative profile without being entitled to override a business owner's mandatory policy. A model may estimate what viewers prefer, but its prediction does not become an authorized audience instruction.

This distinction replaces the dangerously ambiguous idea that one person or system simply owns every preference associated with an entity.

## 3. Preference subjects exist at different levels

A decision system may represent preferences belonging to individuals, businesses, brands, teams, projects, audiences, communities or other defined collectives.

These subjects must not be treated as interchangeable. A business preference is not necessarily the personal preference of its owner. A brand preference is not automatically equivalent to a campaign preference. An audience segment's observed behavior does not establish that every member shares the same preference.

Collective preferences may be distributions, segments, competing viewpoints or explicitly negotiated positions rather than one averaged profile. The system should preserve meaningful differences when aggregating would conceal disagreement or minority requirements.

A system-level policy also needs a separate conceptual status. Mandatory safety, authorization or evidence rules are not ordinary preferences merely because they influence which alternatives can be chosen.

## 4. Scope determines where a preference applies

Preferences need explicit scope. A preference may apply globally to a subject, within a business domain, project, objective, content format, channel, narrative arc or individual scene. It may also be limited by locality, audience, asset, time period or operating condition.

Scope should be multidimensional. A brand may prefer restrained motion for documentary storytelling but allow more energetic expression in promotional formats. An editor may prefer a particular visual treatment for one project without changing the business's global identity.

A preference that applies in one context must not silently become universal. Conversely, an explicitly global preference should not be weakened by an accidental local interpretation. When multiple scopes intersect, the applicable inheritance and precedence policy must be resolved rather than guessed.

## 5. Inheritance and conflict require explicit governance

Preferences can be inherited, narrowed, overridden or excluded. Inheritance carries an applicable preference into a more specific context. Narrowing restricts its permitted range. An override changes a soft preference within authorized limits. A prohibition excludes an option. An exception permits a specifically approved departure with provenance.

These operations must not be treated as interchangeable. In particular, a local preference cannot silently override a mandatory global invariant. Conflicts between two legitimate preference subjects may require negotiation, precedence rules, multi-objective analysis or human review.

The system should preserve the original assertions and their sources when creating a resolved preference view. A resolved view is the result of applying policy to preferences, not evidence that the underlying disagreement never existed.

## 6. Preferences change over time

A preference has a context and a validity period. A business can change its creative direction; an individual can express a new preference; an audience response can vary with circumstances; and an inferred preference can become outdated.

The architecture must distinguish historical assertions from currently applicable preferences. It should preserve when a preference was expressed, when it became valid, when it was superseded and which decisions relied on it.

New observations may justify reassessment, but must not silently rewrite an explicitly approved preference. Inferred preferences should retain their epistemic status and should not become approved preferences merely through repetition.

## 7. Activative application and architectural conclusion

In a local-business video, the business, brand, creative team and intended audience may all have relevant but different preferences. The business may require authentic representation, the brand may prefer a restrained visual identity, the editor may favor a particular narrative treatment, and audience research may suggest that close process footage improves interest.

The system should preserve each perspective, establish its scope and authority, and resolve conflicts through declared policy. It must not turn audience predictions into brand instructions or allow an editor's aesthetic preference to override a mandatory evidence condition.

The future preference architecture should therefore model subjects, assertions, sources, custodians, authority, beneficiaries, scope and validity separately. Existing preference inheritance mechanisms provide useful prior art, but the new model must be evaluated against the broader requirements of multidimensional decision-making. The objective is not to collect more weights. It is to understand whose values those weights represent, when they apply and who may legitimately change them.

Core chapter: approximately 680 words. The conceptual and mathematical illustrations below are supplementary.

## 1\. The preference ownership model

I recommend that we stop using the word *owner* as if it described one relationship. It can hide several distinct responsibilities.

## A preference assertion

**Preference subject**

Whose preference does this represent?

(Business / Brand / Individual / Audience)

**Asserting actor**

Who expressed it?

**Evidence source**

What supports it?

**Custodian**

Who maintains it?

**Authorizing actor**

Who permits it to govern decisions?

**Decision beneficiary**

Whose interests should the decision serve?

---

**Applicability**

Domain and entity

Project and objective

Format and channel

Scene and asset

Audience and locality

Time and validity

The important point is that these are conceptual relationships, not necessarily six separate database objects. One actor can occupy several roles, but every role should be identifiable when the distinction affects authority or interpretation.

## 2\. Mathematical illustration - preferences are subject-relative

Let $s$ represent a preference subject, $x$ an alternative, and $Q$ a decision context.

A preference function can be expressed as\:

$$
U_s(x\mid Q)
$$

It describes how subject $s$ evaluates alternative $x$ under context $Q$\.

Two subjects can legitimately have different evaluations\:

$$
U_{s_1}(x\mid Q)\ne U_{s_2}(x\mid Q)
$$

A combined decision involving several subjects should not automatically average their values.

For example, a business and its audience have different interests and roles. A decision policy might require mandatory business constraints to be satisfied, while also considering an audience-relevance objective.

This could be represented as\:

$$
\max_x \ U_{\mathrm{audience}}(x\mid Q)
$$

subject to\:

$$
H_{\mathrm{business}}(x\mid Q)=1
$$

The audience objective is optimized within the business's admissible boundaries. The equation is illustrative, not a universal rule that business interests must always outrank audience interests. Actual precedence must be established by the relevant authority and purpose.

## 3\. Preference is not the same as policy

This distinction deserves particular attention.

| Concept | Meaning | Example |
|--------|--------|--------|
| Preference | A favored condition or alternative | Prefers restrained camera movement |
| Strong preference | A highly valued but potentially negotiable condition | Strongly favors natural lighting |
| Constraint | A mandatory admissibility condition | A claim must be supported by source evidence |
| Policy | A governing rule for resolving or restricting decisions | Mandatory evidence verification |
| Authority | The right to approve or change a governing condition | Authorized brand representative |

A strong preference does not become a constraint merely because its weight is high.

Likewise, an explicit constraint should not become a soft preference simply because a model represents it numerically.

## 4\. Scope and inheritance

I recommend investigating a scope model that combines hierarchical and contextual applicability.

**Subject-level preferences**

The broadest applicable preferences.

**Domain / brand preferences**

**Project / objective preferences**

**Format / narrative preferences**

**Scene / asset preferences**

Illustrative inheritance path. Not every preference must pass through every level, and this sequence does not grant lower levels authority to override higher-level hard constraints.

Five inheritance operations are worth distinguishing\:

| Operation | Meaning |
|--------|--------|
| `INHERIT` | Apply an applicable parent preference |
| `NARROW` | Restrict the allowed range or choices |
| `OVERRIDE` | Replace a soft preference where authorized |
| `FORBID` | Exclude a condition or alternative |
| `EXCEPTION` | Permit a specific approved departure with provenance |

The precedence direction and exact semantics need to be established through the new ontology and the governing architecture. The ordering shown in the existing JIT materials is valuable prior art, not automatically the final universal hierarchy.

## 5\. Worked Activative example - competing preference subjects
[![Female small business owner working in her leatherwork studio](https://images.openai.com/static-rsc-4/O3ZRfxXp_8KEm7HcmK8uiN-t9xjFRh8CXLoTzM5c2aVNuPux9VkHmg0s0Skocnwg42pQuAZit5FVeW2lMKe5V6B4L5fU1vvFaLgbB07mXkWgCJv4N_d6XZH5TCkNTHU7hFWWHmpPwGxZG5GLtIFem811sBGXX7O3zLtOhr-VnPSn6gWI5wMLOBNWYa8ciBNB?purpose=fullsize)](https://media.gettyimages.com/id/1372280824/photo/female-small-business-owner-working-in-her-leatherwork-studio.jpg?b=1&s=612x612&w=0&k=20&c=Pf6MncMACYYoRqdfquAaOg43PgxUodIY9PASI6QivbU=)

[![Brand Style Guide, Brand Identity, Brand Guide, Branding Guidelines, Brand Strategy, Brand Board, Brand Colors, Brand Kit, Canva Template - Etsy](https://images.openai.com/static-rsc-4/k3CgmPthhx4ztvtlXhy--ezMbJM_jByCn3ndoguNXNCaavlwUaOA6oyMUFBPhhvQqWaoLl6X7PzKxqaswLthEtJy26tmsZ9ENFqxpZbyV1vYfcQC85Luco3Su5yC_YtqnbdfGMzQuMDGFAlZkRLAIJpX1mYJgHmjlWpDoYaBwBjrWV3KMVdhb2DFEEZlfCHL?purpose=fullsize)](https://www.etsy.com/listing/1536021958/brand-style-guide-brand-identity-brand)

[![SHIBBY STYLEE-LEXUS HAWAII - ARTISANS](https://images.openai.com/static-rsc-4/lRVsgrKuMJ86L6qezKA8KjYoXN9WX8-yuxJr-nAVSh01D8RGIFlaDODI1zbsIXpvXQCMx2mB2VHXGnuirMJhurX5CLYzpD1G69v_CZ7F6YBjPSzJZVz9Cw4NFGmklwSeKQVMoQcut9ekXkdxXAPMXgBqD768hoov-6aPCfX_KLQ0DUhUmBYnXZ_5z7N8A_NQ?purpose=fullsize)](https://www.shibbystylee.com/artisans)

[![Casa Flor Ixcaco Weaving Cooperative — Top of the Lake Coffee](https://images.openai.com/static-rsc-4/XLbfPlxc4zdRJsHETU-C-E8Oa5yObSrRyzIwGPBzIoOIq46UbAdvZZSC4R4cHN_1L9TNJ06qGxT1aVmw1Ud0c-IQBrj5KpufKAJCVHoMdJK0i5uFHRPsResR6UdzVZCLgMcfAepy_ImY4kjT0kDv_xjEQxXtl18oY622WAE8yhVoYEwvMmvqoKKkW0h-sPHo?purpose=fullsize)](https://www.topofthelakecoffee.com/blog/2021/9/28/casa-flor-ixcaco-weaving-cooperative)

[![HUGS | Brand Guidelines :: Behance](https://images.openai.com/static-rsc-4/krFj5yGmiuLHV-g0TaNUwr0PBiYhibN1zX55jpvUWiYPpA-7atxmQEtSc-H9cz5pdBw623f13OmYR7EGRcwoS3Vq_RQ__0TcSy5zMzlK7Rp_CM45hl-uPStviDqhuSmLlKf7iio2Suh1pRoRwlRsaa64iLD6z9ZqomwXdSBvL9JJdSCdMMoLf8X5gyRjOo5P?purpose=fullsize)](https://www.behance.net/gallery/138792659/HUGS-Brand-Guidelines)

[![Video shooting in leather workshop.](https://images.openai.com/static-rsc-4/-LjAWZHN5JskcuRPxl-wF55OeznZxlxpn7TsAFQHxKMDcdJ9Ym5BFqlg6PIanHOmMt94xH0xcnTOz63zoPIKxLBdmcXBA3OQE9owqTYHFCsq8DVT5kDUktCxfLN8z2oWAiiVsgLKPUgwYX3RgFxiA7EOHHmA3PPBmTK2ds0612TOPOy12wZxFeU3H2yr0wVU?purpose=fullsize)](https://media.gettyimages.com/id/2159670185/photo/video-shooting-in-leather-workshop.jpg?b=1&s=612x612&w=0&k=20&c=bsJdPFEi3dCES1DptVJ7xKLpNxqB2sqMIaMfKjPWr9s=)

[![UNFICYP | UNFICYP](https://images.openai.com/static-rsc-4/y6K2cKmr7vQd7bljmz-1zYjFB0LnjM1pT7AuEQ6OSWfDKk99l_6aY3V4Na6228vuSNr0MA33EyeTfbTs4dda51ug4-EXORdO5ow-IRlzxyye8LGVDKRgryhAXoUsrZXHGjZDhzcg_D2WuHGZhTZ5JX60OZhlraMbpPp2_4z9bF-_YBWOgkP5yFfY2MwHbnor?purpose=fullsize)](https://unficyp.unmissions.org/en)

[![Warriner Leather | Handcrafted British Leather Belts, Bags & Equestrian Wares](https://images.openai.com/static-rsc-4/HlzH9Isf60BwbzYcAc2Uvcom4uQHO1JVIOsDbrmFBSWdE_yChN_rL4lUJOR4MKIy4zfEZWSskDgwOnF-hbBNTsNrMQG7m6WTps8UQHALumFF4J0Dfi68AgnVAfpHmE7VyOyo98SLqzZjbTzEenTV43A5RGSb7wCE8swOBllMQsd1qUBqQJrpiSlBj9tASbv-?purpose=fullsize)](https://www.warrinerleather.co.uk/)

[![Videoproduktion / Filmproduktion Stuttgart](https://images.openai.com/static-rsc-4/JuWP5CEepZZuFRBybpy4fKCQOHLDILmLZxRe7-mjUGjjpRBQO_YJ0tFkrBLu9S1rCJtzbJC_ql496vRyg153QT8CkwsNaHFnaF-ipJ36v6r6mZRXFh0PD1thGUERfgrzdkCy7ZJ48O78HKwDKV5orvT_PfI1DlZp-CEWqxnwHja1cxgThqSFXtMMRbxypSVk?purpose=fullsize)](https://www.filmkey.de/videoproduktion/stuttgart)

[![«Buño, como pobo oleiro, segue a ser a referencia da artesanía de Galicia»](https://images.openai.com/static-rsc-4/Wa2E-atLscXdakAgkSdMlc0yGn2HpCQWEwXk-WovcnIsTTTDUULzopskG6kK5Of1pEmDdcwq59IUDubOHE8VobCk5VhloD7tBYp7mZ3Sf0Iwe8MJXTwnhmgqVZm2etpZVbjti3_TIQ0_2kcDj1fHGduze4Gvhm26bubFz0AK7Nhfxfp99J6PLQpK-R03aL4J?purpose=fullsize)](https://www.lavozdegalicia.es/noticia/carballo/2025/08/03/span-langglbuno-pobo-oleiro-segue-referencia-da-artesania-galiciaspan/0003_202508C3C3991.htm)

Suppose a business is creating a film about its craft.

| Subject | Preference or assessment | Role in the decision |
|--------|--------|--------|
| Business | Authentic representation of the process | Business identity and purpose |
| Brand | Restrained, natural visual language | Brand expression |
| Creative editor | Strong visual rhythm | Creative treatment |
| Audience research | Interest in close process demonstrations | Evidence about audience response |
| Production team | Feasible sequence within available footage | Execution conditions |

These perspectives are not five weights to be averaged.

The system must determine which are explicit requirements, which are flexible preferences, which are predictions about other people and which represent operational limitations.

A strong creative recommendation may satisfy the editor while conflicting with the brand. An audience signal may favor a more dramatic treatment while the available evidence requires a restrained one.

The system should preserve the conflict and resolve it through the declared decision process.

## 6\. Coding illustration - conceptual preference assertion

This is illustrative Python, not an approved schema.

```python
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class PreferenceAssertion:
    subject_ref: str
    expressed_by_ref: Optional[str]
    source_ref: Optional[str]

    preference_dimension: str
    preferred_condition: str

    scope_ref: str
    context_ref: Optional[str]

    epistemic_status: str
    authority_status: str

    valid_from: str
    valid_until: Optional[str]

brand_preference = PreferenceAssertion(
    subject_ref="brand_001",
    expressed_by_ref="authorized_representative_001",
    source_ref="brand_guideline_001",
    preference_dimension="camera_motion",
    preferred_condition="restrained",
    scope_ref="documentary_format",
    context_ref="project_001",
    epistemic_status="EXPLICIT",
    authority_status="APPROVED",
    valid_from="2026-01-01",
    valid_until=None,
)
```

Notice that the preference is not just a numerical weight. It contains a subject, assertion source, scope, context and status.

The actual representation of preference strength, alternatives and mathematical value functions belongs to Chapters 10 and 11.

## 7\. What I recommend building beyond existing preference systems

Five capabilities should guide the future architecture\:

1. **Multi-subject preference representation\:** preserve individual and organizational viewpoints independently.
2. **Scope-aware resolution\:** establish exactly where a preference applies and how different scopes interact.
3. **Epistemic separation\:** distinguish explicit, observed, inferred, inherited and approved preferences.
4. **Conflict-preserving resolution\:** retain disagreement rather than automatically averaging it away.
5. **Temporal preference management\:** preserve history, validity and changes without rewriting previous decisions.

I would also add a sixth capability: **preference explainability**\. Every resolved preference should be traceable to its source, subject, scope and applicable resolution policy.

## 8\. Existing architecture to examine

The Phase 0 inventory and archived documents give us useful starting points\:

| Existing source | What it contributes |
|--------|--------|
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | Per-entity preference vaults, preference inheritance and explicit resolution operations. |
| `V2_Activative_Domain_Contracts_and_State_Machines.md` | Domain ownership, immutable references, state transitions and authority. |
| `20_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAMS.md` | Separation between objectives, decisions and downstream actions. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Bounded decisions and existing AIR ownership boundaries. |
| `V2_CCV_Combinatorial_Controlled_Variation.md` | Multiple dimensions and structured variation rather than one undifferentiated creative preference. |

These are reference points for comparison and improvement. In particular, the Class 8 per-entity preference vault concept is useful, but we should not assume that a single vault structure is sufficient for every preference subject or collective.

The broader ontology should determine what must be represented before we settle the implementation architecture.

## 9\. Chapter 09 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **MAPPER** | Identifies preference subjects, existing vaults, assertions and ownership references. |
| **CLASSIFIER** | Distinguishes subject, source, custodian, authority and beneficiary. |
| **PLANNER** | Establishes scope, inheritance and conflict-resolution dependencies. |
| **AUDITOR** | Checks authority, provenance, scope and unauthorized overrides. |
| **VERIFIER** | Tests multi-subject conflicts, collective preferences and temporal validity. |
| **COORDINATOR** | Manages the chapter review and architectural handoffs. |
| **HUMAN\_COMMANDER** | Approves the conceptual ownership and authority model. |

---

## What Chapter 09 establishes for Chapter 10

**Chapter 10 - Preference Assessment, Elicitation &amp; Discovery**

We have now established whose preferences are being represented and where they apply.

The next question is\:

**How does the system actually discover what a subject prefers, and how reliably can it establish that preference?**

I recommend examining five routes\:

1. **Explicit elicitation\:** direct declarations, selections, ratings and trade-off questions.
2. **Observed behavior\:** choices, repeated actions, acceptance and rejection patterns.
3. **Contextual inference\:** deriving likely preferences from behavior and circumstances.
4. **Comparative assessment\:** pairwise comparisons, rankings and alternative selection.
5. **Feedback-based refinement\:** updating preference estimates from later responses and outcomes.

A particularly important design decision will be distinguishing what someone says they prefer, what they repeatedly choose and what the system predicts they might prefer.

Those three forms of information can disagree. The future system should be able to represent that disagreement rather than deciding that one automatically invalidates the others.
