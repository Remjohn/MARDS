# Chapter 15 - Temporal Entities, Events, Feedback & Preference Learning

*How a decision system understands change, learns from experience and preserves the integrity of its history.*

## 1. Intelligence must understand change

A static representation describes an entity at a particular point or under a particular interpretation. It cannot, by itself, explain how that entity evolved, why its properties changed or which information was available when a decision occurred.

A business can change its identity, an audience segment can evolve, a preference can be revised, and a video asset can acquire new versions. These are not necessarily new entities. They may be changes in the state, properties, relationships or interpretations of existing entities.

The architecture must therefore distinguish identity from state and historical information from the latest applicable information. It must preserve the conditions under which observations, measurements, preferences and decisions were established.

## 2. Entities, states and events

An **entity** is the identifiable subject whose history is being represented. A **state** describes its condition at a particular time or during a period. An **event** records an occurrence, assertion or transition relevant to that entity.

A business remains the same business when its brand preferences change. Its identity persists while its state and preference profile evolve. A video asset may retain its identity across processing stages while acquiring new versions, measurements and execution relationships.

Events should record what happened, when it happened, its source and the relevant causal references. They should not automatically be interpreted as verified truth. An event can record a disputed assertion, an inferred observation or a failed operation without making that information authoritative.

## 3. Time has more than one meaning

The time at which something happened may differ from when it was observed, recorded or processed. Information may also have a period during which it is considered valid.

The architecture should distinguish at least the following:

- **Event time:** when the represented occurrence happened.
- **Observation time:** when the occurrence or condition was observed.
- **Record time:** when the information entered the system.
- **Valid time:** the period during which the information applies in the represented world.
- **Processing time:** when a system operation used or transformed the information.

These distinctions matter when information arrives late, is corrected or becomes applicable retrospectively. A newly recorded fact about an earlier period must not automatically be mistaken for knowledge available to an earlier decision.

## 4. Historical truth and current projections

The system needs both an immutable history of relevant records and efficient views of the current applicable state.

An event history allows the system to reconstruct how an entity or decision context evolved. A projection interprets that history to produce a current view for retrieval or execution. Projections may be recalculated as rules and schemas evolve, but doing so must not silently rewrite the underlying historical records.

Corrections should be represented with explicit provenance and relationships to the information being corrected. The system should distinguish an original assertion, a subsequent correction and the currently accepted interpretation.

This supports historical reconstruction: what was known, what was believed, which policies applied and which information was available when a decision was made.

## 5. Feedback is evidence, not automatic learning truth

After an action, the system may receive feedback from human approval, audience response, engagement, business outcomes, production evaluation or other sources.

These signals have different meanings. Selection does not necessarily mean satisfaction. Engagement does not necessarily mean that the intended audience understood the message. A successful render does not prove that the creative decision was appropriate.

Feedback must therefore be attributed to the outcome it actually measures. The architecture should distinguish decision quality, execution quality and outcome quality. A poor outcome may result from an incorrect decision, an execution failure, changed external circumstances or an unsuitable measurement method.

The system should not update a preference merely because one observed outcome was positive or negative.

## 6. Preference learning must be contextual

Historical choices and responses can refine preference estimates. A model may discover that a business consistently favors particular visual treatments in a specific format or that an audience responds differently under different circumstances.

However, repeated behavior does not automatically establish a universal preference. Availability, presentation, prior selections and external conditions can influence observed choices. Feedback should update an estimate only under a declared learning method, with the original evidence and uncertainty preserved.

Bayesian updating, statistical estimation, ranking models and other learning approaches may be appropriate for different signals. The method must reflect the evidence and the question being answered.

## 7. Drift, revision and temporal validity

A preference model or feature extractor can become outdated. Audience behavior may shift, business identity may change and a previously reliable model may perform poorly under new conditions.

The architecture should monitor model drift, preference drift, contextual change and data-quality degradation. A detected change should trigger reassessment or an authorized model update, not an unexplained alteration of historical results.

Versioned models and temporal validity allow the system to distinguish the model used for an earlier decision from the model currently approved for new decisions.

## 8. Activative application and architectural conclusion

A local business approves a restrained documentary treatment. The video is executed and published. Later, the business provides feedback, audience responses become available and new production evidence is collected.

The system should retain the original preference assertions, decision context, selected treatment, approval, execution record and subsequent outcome evidence. It may use the new information to refine future preference estimates, but must not rewrite the original decision or claim that audience engagement proves the treatment fulfilled its Activative purpose.

The future architecture should combine stable entity identity, temporal state, attributable events, historical reconstruction, feedback interpretation and governed learning. Its purpose is not merely to remember what happened. It is to learn from change while preserving what was known, what was decided and why it was justified at the time.

Core chapter: approximately 680 words. The following temporal model, mathematical illustrations and implementation examples are supplementary.

## 1\. The temporal architecture

I recommend distinguishing five connected concepts.

## Entity identity

The persistent subject whose history is being represented.

**Business · Brand · Audience · Asset · Scene · Preference subject**

---

## Events

Recorded occurrences, assertions, observations and transitions.

**Created · Observed · Approved · Changed · Executed · Evaluated**

---

## Temporal state

The condition of an entity at a declared point or period.

**Current state · Historical state · Validity period · Version**

---

## Feedback and outcomes

Information received after an action or decision.

**Human feedback · Audience response · Execution result · Business outcome**

---

## Learning and refinement

Governed updates to estimates, models, preferences and policies.

**Preference refinement · Model revision · Drift detection · Reassessment**

The architecture should support reconstruction from historical information and efficient current-state views. These are different requirements and should not be confused.

## 2\. Mathematical illustration - reconstructing state over time

Let $E_e$ be the event history associated with entity $e$\.

Its state at time $t$, under a declared interpretation and policy version $v$, can be expressed conceptually as\:

$$
S_e(t\mid v)=
\operatorname{Project}(E_e,\ t,\ v)
$$

This means that the current state is a projection of applicable historical information, not an independently authoritative replacement for that history.

### A. Valid time versus record time

Consider an example\:

| Occurrence | Valid from | Recorded on |
|--------|--------|--------|
| Business adopts a new visual preference | December 10 | December 10 |
| Earlier assertion is corrected | December 8 | December 15 |

The second record was entered later but refers to an earlier period.

This distinction is essential for historical reconstruction. A system answering what it believed on December 12 must not automatically use information first recorded on December 15.

A bitemporal representation can model two time axes\:

$$
T=(T_{\mathrm{valid}},T_{\mathrm{record}})
$$

More detailed processing and observation timestamps may also be retained where required.

### B. Event history and projections

The following conceptual relationship is important\:

$$
\text{Event history}
\longrightarrow
\text{Versioned projection}
\longrightarrow
\text{Decision context}
$$

A projection may be rebuilt using a newer interpretation rule, while the original events and their historical relationships remain preserved.

## 3\. Decision-time knowledge versus later knowledge

This is one of the most important safeguards in the entire system.

## Illustrative decision timeline

1. **T1 - Information resolved**
   
   Objective, preferences, available evidence and constraints are established.
2. **T2 - Decision made**
   
   Candidate assessed, proposal approved and decision recorded.
3. **T3 - Execution**
   
   Scene compiled, rendered and verified.
4. **T4 - Outcome observed**
   
   Business feedback and audience response become available.
5. **T5 - Future model refinement**
   
   New information may improve future decisions under an approved learning method.

A decision made at T2 must be evaluated using the evidence and context that were available at T2.

Information received at T4 can change the future model. It must not be inserted retrospectively into the T2 decision context as though it had been known then.

This prevents hindsight bias and protects the integrity of historical evaluation.

## 4\. Preference learning - updating estimates without rewriting assertions

Suppose a system has a hypothesis about a subject's preference\:

$$
\theta=\text{preference for restrained motion}
$$

After new evidence $D$ becomes available, a Bayesian model can update its estimate\:

$$
P(\theta\mid D)=
\frac{P(D\mid\theta)P(\theta)}
{P(D)}
$$

The interpretation depends on the likelihood model, evidence quality and contextual assumptions.

For example, repeated approval of restrained motion in documentary projects may strengthen the estimate that a business prefers it for that format.

It does not prove that the business prefers restrained motion in every format.

A sound learning process therefore retains\:

- The original explicit preference assertion.
- The observed behavior and its circumstances.
- The inference method and model version.
- The updated estimate and uncertainty.
- The applicable context and validity period.

**Learning changes the estimate, not the historical source record.**

## 5\. Feedback attribution - what exactly improved?

One of the biggest risks in feedback systems is assigning a result to the wrong cause.

Consider a video that receives substantial audience engagement.

Possible explanations include\:

- The creative treatment was effective.
- The topic was especially relevant.
- Distribution reached an unusually interested audience.
- External circumstances drove the response.
- The presentation generated attention without achieving the intended understanding.

A useful conceptual separation is\:

| Evaluation domain | Question |
|--------|--------|
| Decision quality | Was the choice justified using information available at decision time? |
| Execution quality | Was the approved treatment correctly executed? |
| Outcome quality | Did the observed result achieve the intended objective? |
| Measurement quality | Does the evidence reliably measure the outcome? |
| Learning quality | Does the feedback support a justified change to a future estimate or model? |

A positive outcome does not prove the decision was correct, just as a negative outcome does not automatically prove it was wrong.

Determining whether a decision caused an outcome may require a causal evaluation, appropriate comparison groups or other evidence beyond simple engagement correlations.

## 6\. Drift detection - recognize when models stop representing reality

A model can work well and later become less reliable.

I recommend monitoring four types of change\:

| Drift type | Example |
|--------|--------|
| Data drift | The distribution of source footage changes. |
| Concept drift | What counts as relevant audience content changes over time. |
| Preference drift | A business changes its creative direction. |
| Measurement drift | A new model version produces systematically different feature values. |

Drift detection should trigger investigation, validation and potentially an update.

It should not automatically rewrite approved preference profiles or alter decision policies.

A useful architecture will distinguish between\:

- Detecting a possible change.
- Confirming that the change is meaningful.
- Updating an estimate or model.
- Obtaining required approval.
- Making the updated version effective for future decisions.

## 7\. Worked Activative example - learning across video productions
[![Best EditStock Projects For Documentary Editing Practice](https://images.openai.com/static-rsc-4/k-4AS7O2n98gL1N6XT8vTjlSY-4mNWXCtVXC73ULcV1w-9D2WWVREMrQB0eEPWJCU5Co0Ij6FzNbqwhl7AgVkybQATnqCcyXM5pJKY7NF0FN5S0CXGRVLT1l-aIze_2fmQFaiF84iWLdQstij-ZLvOHxYU71gVIsgQmfHdghTp78GGHIU4hPoFflkezR6hyT?purpose=fullsize)](https://editstock.com/blogs/editstock-blog/best-editstock-projects-for-documentary-editing-practice)

[![Importance of Post-Production in Filmmaking](https://images.openai.com/static-rsc-4/aKxLmn9J_OXsczyENY7DjYmdWHC5S0UoiO41YaWwpkJX7XMdzQw-uoy66denli8hmixZ-2mNIQHSP6Sgcu_vcQCyPxKyShBU4-l-T4BUT-hb8COFnLpd66lhhrHNJERdxHN2s0S0bJwfM1Rw43qu8jJcRnZseNumyVsEFZp7xPoQu4otrFUxtpwAzyzQ24nA?purpose=fullsize)](https://www.indievisual.in/blog/importance-of-post-production-in-filmmaking)

[![Dark-haired woman making photos of handmade bags](https://images.openai.com/static-rsc-4/LG-UrSN5nz0-PeI2masouofqc1Fo7bQed__Eaj5FyHGQ2h0L5ODbvak3cY_uJXZi45Au3sr1I3KZ_Llqtq_R-uSEUSr9o2X1_HTKlu3piIu9siRq-irUxAJg-4J_IB7ajQ0N8CL42kh4CbD8XuPs_CudIhVvZzt5ZHaa7zsAA6X9Iegk65xGAmf06O_1QlQN?purpose=fullsize)](https://media.gettyimages.com/id/1476267699/photo/dark-haired-woman-making-photos-of-handmade-bags.jpg?b=1&s=612x612&w=0&k=20&c=jL1dE7z3fjSpTBykuFHSBn8XIBxJkFiLe1EZEQ7oYSw=)

[![【Lemon Films 檸檬職人】｜傳說藝品](https://images.openai.com/static-rsc-4/b5_BNMEXPaCRAYrla8YzG4LbBYPtwbQNXclvq_UIisTJNzC1McTilS24sjxkf8WO0s4t49Fi4WHc8571IbGv1WRvLIZYrdCSC4sZz034gDq3NNefbnL1S_QcsvBpSeXHZN77psvjtJWHxiEYCTisGxcD0VIwuN1TBCh-U1mYRmCr5pMuyiBepLfvHo5Q1Lvt?purpose=fullsize)](https://www.chuanso.com.tw/news-detail.aspx?Id=80)

[![Best TV Commercial Production Company Washington DC, VA & MD](https://images.openai.com/static-rsc-4/dvOaqCYXXx5rJxzyajTalZE4oh1V1b4NyzqsZDbSyElng9gddgpRA7V6cUsa4-L0WNzDuTNKbR0AJfFuePHsZO_qZrt2cEpxZKDF1HXIrROcqtO1JBQ0-toUmCc8XJ1eoVTq9VDd3sA3k7HDhDtR7nJAl9eqy5RSVNwfvS3fD6ywpwRTF0tJH81lJ_RA3pPK?purpose=fullsize)](https://www.raffertyweiss.com/our-work/tv-spots)

[![Female craft pottery shop owner taking photo of product for upload to website online shop. Online selling, E-commerce concept.](https://images.openai.com/static-rsc-4/YE29PvGALP64x-A0m4sEgZBzlL-ekUa5rzwVH3ai7tYzv7IG3A1bovkAx7ZXfllVk2ozgfCfVhnxWweeXz61L_rYIj-gE6QkuNbOzCXPqAoImn32yWBGqhAtT2j0G5RSwDQFeCm-gGu3G8kpd4L-Bm_6LJidlsci8oZpxDMq4HsmaO1UmmzurDoaCbaJFdYv?purpose=fullsize)](https://media.gettyimages.com/id/1405567568/photo/female-craft-pottery-shop-owner-taking-photo-of-product-for-upload-to-website-online-shop.jpg?b=1&s=612x612&w=0&k=20&c=Zvsg_jb-qxP39tCmxJrAukNKMMd4P1oz-eGv_urhiys=)

[![What is live-action video? | LV Productions Blog](https://images.openai.com/static-rsc-4/sZ5V_bJk8BTixYk47D05JmwN5cL94_YNDDhgAtixKmwiWDYzgUujpI2SY6UBM-K8yzP0ms0L4scUZPi1Xfqi86HpK1pjzqcq7OV0VjqaO9hXze72VJh9bD-mRWfm8q5dG-pEJ2qZCn5shb-CT4kf2kplbH4TNJQY7SPVCQfAKIpvfzFHxCo63wnQLc2qruDc?purpose=fullsize)](https://www.lv-prod.com/blog/what-is-live-action-video/)

[![Media | Blackmagic Design](https://images.openai.com/static-rsc-4/oG_9RTDyyOzk0uVoP8vtDhCjtTwOvAUNocaz4lkEmeMtxgI9-x6AmEvtWZH59PaLSkM4k2r1738V0I82HCYC8k-Fzvai8cz-9ZJ8iA9WTz5w3Q4zSwShC2EQ3ZSTUR1b5hdkOoNKhP1nl3vY1csB4huMakBSf9N24xSWJViGqWPtnZi1tjkzOP6Lpoy_H7br?purpose=fullsize)](https://www.blackmagicdesign.com/jp/media/release/20250617-01)

[![#rebrand #sustainabledesign #circulareconomy #biosintering #greentech #deakinbio | DeKiln](https://images.openai.com/static-rsc-4/Z0hF3VDTtvF-ZppeDP0y7L_S9AyZ_GtuV_pyh42XQT3IlRw2F0tHTrSa6jt00Y5WViVAhtnH1Txn8g2xxl8RoeQ6LC2S99NpB6Sb0CGvwzM6ET1n47Qeg7gL2KZd8XRm7T7VZyi4Gs9LJFh9p4thVYyJRNxnfZgz6UsptXh-5euLcxGo63eWyNxj0HkEjKWL?purpose=fullsize)](https://www.linkedin.com/posts/dekiln_rebrand-sustainabledesign-circulareconomy-activity-7326522233625980928-KI3z)

[![Filming the Forgotten Art of Scagliola: A Slow TV Film for the V&A — William Scothern](https://images.openai.com/static-rsc-4/AzBWr3xntG4yNaUs4IUm6j3R4ncjCWWhYdHAfO8E83zuR0o_yw8vIpT5ZOo8yMZVuHK8h1hbPHK85YEA8tjne6Skiof8K3QyUxFXmPCJveM5KZuv5So7MRaa_G2u0W9huGo0rXUINI4gkRjOSyoPojw4kzd1EQOIAsLT0qIQebJ3hewGmQEz0N_AaZWy5Rp5?purpose=fullsize)](https://www.williamscothern.com/willsblog/va-slow-tv-scagliola-bianco-bianchi-film)

[![News & Events - Made in NYC](https://images.openai.com/static-rsc-4/c9Qn-Yfu_M8BVoWpLHNh0v7AqBNlQDB385LoBqQhh1OpeCQ8rp6pGxYZqNkZrLH-iiVTvOsR_4Pqbdjw_7H6nE11y817FW2NoLZhR98kk9ljsDTcYlu5JOVL7MNmKRLsgdn8X6rlX2WllU9Rbm9wm28z-M4oCSWyq-b6ZwNFEa5Om4AI9BgDHG6BbTFnAPpd?purpose=fullsize)](https://www.madeinnyc.org/news-events)

[![Music for Social Issue Documentaries and Advocacy Films](https://images.openai.com/static-rsc-4/odjP7CZYKkwCcYMLoqXjPj2wMxlkL0CUBYljiKTHU8fgDf1pnmD-gx79dauPrJRCwBC16mPagUUTZqI5BvDrQBQ5tnqcqsgHSYnNjlR9gUdafL6Nl_TnY-U8CFsg2NWxqQlDk9MowVnnMmKj-hxrfb-vq5rBk0XsVSkl-gTSJS1FWR7EFimxugpQdn4n9wxB?purpose=fullsize)](https://audiodrome.net/use-cases/music-for-social-issue-documentaries/)

[![Handmade Future: A New Documentary Film Championing Artisans — AOW Insider](https://images.openai.com/static-rsc-4/XRQgD2jOZyZEjeQXJkr4s1pDiqlfU54OULwurb7cJyBdhmAceQ5oyrwmYwxxtuxB3eAlv-iF4qetejK5AvUGef5pvTtLuBwuFFZvqCBMX1TkRIIOHhYZxazDQgNaQsNUtKHJIrs2BVrHFlUkJEJN0eo-9o_q4e9djNXcB5C2FHYHeVapuULKxrSKoLnlEClA?purpose=fullsize)](https://members.aowhandmade.com/post/handmade-future-a-new-documentary-film-championing-artisans)

Imagine the business has produced several videos over time.

During the first project, the business explicitly approved restrained visual expression.

During the second, it approved a more dynamic treatment for a product launch.

After publication, audience feedback indicated strong interest in close demonstrations of the process. The business subsequently confirmed that detailed process footage should receive greater emphasis in future documentary videos.

The system should preserve three different forms of information\:

**Original preference\:** restrained visual expression for the original documentary context.

**Observed and contextual behavior\:** approval of dynamic expression in the launch project.

**New explicit preference\:** greater emphasis on process detail in future documentary work.

These are not contradictory records that need to be averaged into one permanent preference vector. They describe a subject whose preferences are contextual and evolving.

The future model may become more accurate while the historical record remains intact.

## 8\. Coding illustration - events, projections and learning

The following is an illustrative design, not an approved project schema or a proposal for a new ledger.

```python
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class TemporalEvent:
    event_ref: str
    entity_ref: str
    event_type: str

    occurred_at: str
    recorded_at: str
    valid_from: Optional[str]

    source_ref: str
    related_event_refs: tuple[str, ...]

def build_current_projection(
    events: list[TemporalEvent],
    as_of: str,
) -> dict:
    applicable = [
        event for event in events
        if event.recorded_at <= as_of
        and (
            event.valid_from is None
            or event.valid_from <= as_of
        )
    ]

    # Actual state-resolution rules must be domain-owned.
    return {
        "as_of": as_of,
        "event_refs": [event.event_ref for event in applicable],
    }
```

The example illustrates an important distinction: the projection is derived from historical events and an `as_of` time. A production system would also need explicit valid-time intervals, correction relationships, timezone handling, deterministic conflict resolution and domain-specific state transitions.

## 9\. Recommendations for the new architecture

I recommend prioritizing eight capabilities\:

1. **Persistent identity\:** preserve entity identity across state changes and versions.
2. **Temporal semantics\:** distinguish event, observation, record, valid and processing time.
3. **Historical reconstruction\:** reproduce what was known and applicable at a past decision time.
4. **Append-only decision lineage\:** preserve historical decisions and their causal references.
5. **Feedback attribution\:** distinguish human preference feedback, execution results, audience responses and objective outcomes.
6. **Contextual preference learning\:** update estimates without overwriting explicit historical assertions.
7. **Drift and model lifecycle management\:** detect, assess, validate and approve changes.
8. **Governed adaptation\:** make model updates and preference changes traceable to their source, method and authority.

One additional capability is worth investigating: **decision replay**\. Given a historical decision context and the exact versions of the applicable models and policies, the system should be able to reproduce the original decision evaluation or explain why exact reproduction is no longer possible.

## 10\. Existing architecture to examine

The archive already contains useful foundations\:

| Existing source | What it contributes |
|--------|--------|
| `V2_Activative_Domain_Contracts_and_State_Machines.md` | Events, state transitions, causal references and temporal domain relationships. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Decision sequence, evidence checks, bounded results and UDR recording. |
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | Immutable receipts and separation of operational, epistemic and preference history. |
| Chapter 13 Data Process Engineering material | Historical transformation lineage and governed refinement stages. |
| CSEAE | Evaluation and learning processes involving expression ingredients. |

These sources are prior architectural foundations to build upon and reassess. In particular, we should use the existing UniversalDecisionRecord and ledger ownership rather than introducing a duplicate decision-history or preference-learning ledger.

The future ontology may require richer temporal semantics and projections, but that does not automatically mean introducing a new persistence authority.

## 11\. Chapter 15 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **MAPPER** | Maps existing event structures, decision records, state histories and feedback sources. |
| **CLASSIFIER** | Distinguishes event types, temporal semantics, outcome categories and feedback types. |
| **PLANNER** | Designs temporal dependencies, historical reconstruction and learning flows. |
| **EXECUTOR** | Tests projections, temporal queries and controlled preference updates. |
| **AUDITOR** | Checks record integrity, provenance, authority and retrospective changes. |
| **VERIFIER** | Tests historical replay, time-bound validity, drift and learning correctness. |
| **COORDINATOR** | Manages the sequence from execution evidence to governed model refinement. |
| **LEDGER\_STEWARD** | Maintains existing receipt and record lineage under established ownership. |
| **HUMAN\_COMMANDER** | Approves changes requiring human authority, including relevant preference and policy revisions. |

---

## What Chapter 15 establishes for Chapter 16

**Chapter 16 - Integration: From Multidimensional Knowledge to Executable Decisions**

This is the final chapter of the 16-paper series.

We have now developed the conceptual foundations, representation mathematics, preference architecture, candidate discovery, optimization and temporal learning.

Chapter 16 should bring them together into one coherent operating architecture.

I recommend that it address\:

1. The end-to-end transformation from source information to decision-ready representations.
2. How different mathematical representations cooperate.
3. How objectives and context resolve the relevant information.
4. How preference profiles and constraints govern candidate evaluation.
5. How retrieval, generation and optimization work together.
6. How decisions become bounded executable instructions.
7. How verification, evidence lineage and decision records preserve accountability.
8. How outcomes inform future versions without rewriting history.

The most important question will be whether we can design a system in which **knowledge, representation, preference, decision, execution and learning operate as one connected architecture without becoming one undifferentiated model.**
