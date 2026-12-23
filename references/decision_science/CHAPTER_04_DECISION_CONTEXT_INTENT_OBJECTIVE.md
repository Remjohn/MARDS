# Chapter 04 - Decision Context, Intent & Objective Architecture

*Why the same information can justify different decisions.*

## 1. Decisions require a frame of reference

A decision cannot be understood independently of the conditions under which it is made. The same entity, evidence and measurements can produce different legitimate conclusions when the objective, audience, circumstances, available resources or applicable authority changes.

A video clip may be excellent evidence of craftsmanship, but unsuitable for introducing a business to an unfamiliar audience. A customer signal may indicate interest, but not justify a commercial action. A visual treatment may fit a brand's identity while failing the immediate purpose of a particular scene.

The missing element is a declared decision frame: the combination of question, objective, relevant context, alternatives, constraints, policy and authority that gives an assessment its meaning.

Context is therefore not a collection of supplementary metadata. It establishes the conditions under which information is relevant, valid and actionable.

## 2. Purpose, intent, objective and decision question

These concepts are related but should not become synonyms.

**Purpose** describes the fundamental reason an activity or piece of content exists. It establishes its broader contribution and meaning.

**Intent** describes the direction of the particular intervention: what the system is trying to communicate, establish, reveal, change or enable through an action.

**Objective** defines the intended outcome or target state against which progress can be assessed. It should be explicit, scoped and established by an authorized source.

**Decision question** identifies the specific uncertainty that must be resolved. For example: which available scene treatment best demonstrates the craftsmanship claim without exceeding the evidence?

**Desired outcome** describes what should actually be observable after an authorized action. It must not be confused with the objective itself or assumed to have occurred simply because a decision was made.

This distinction creates a traceable relationship between why an activity exists, what it intends to accomplish, what outcome it targets, and which question must be answered next.

## 3. Objectives are structured, not merely labels

A complex system may serve several objectives simultaneously. Some objectives contribute to a larger objective; others protect mandatory conditions or describe competing outcomes.

The architecture should therefore support objective relationships rather than assume that every decision has one isolated goal. Useful conceptual relationships include supports, contributes to, depends on, conflicts with, is conditional on and is subordinate to.

For example, an Activative video may aim to establish local recognition, demonstrate a product's craftsmanship and encourage an appropriate next interaction. These objectives can support one another, but they are not interchangeable. Demonstrating craftsmanship must not be sacrificed merely to increase attention.

A useful design hypothesis is to distinguish primary objectives, supporting objectives, guardrail objectives and explicitly excluded objectives. These are proposed conceptual roles, not approved schema fields. Each objective needs an owner, scope, validity period, intended outcome and criteria for assessment. Priority and conflict resolution must come from an authorized policy or human decision, not an arbitrary model preference.

## 4. Context has multiple dimensions

A useful decision context can draw from several domains:

- **Entity and source context:** what the subject is, its identity, source material and evidence.
- **Business and identity context:** the business's declared objectives, identity, voice and operating conditions.
- **Audience context:** relevant audience reality, relationship, needs, expectations and known interaction state.
- **Local and environmental context:** locality, community, market conditions and surrounding circumstances.
- **Narrative context:** the story's current position, preceding information, intended progression and unresolved questions.
- **Format and channel context:** duration, composition, platform, delivery requirements and format constraints.
- **Temporal context:** when information was observed, its freshness, validity and the time horizon of the objective.
- **Operational context:** available assets, permissions, resources, runtime capabilities and execution restrictions.

Not every decision requires every domain. Context should be resolved according to the decision question rather than accumulated indiscriminately.

## 5. Context must be selected, validated and bounded

Raw information is not automatically usable context. The system must establish provenance, ownership, relevance, scope, freshness and applicable permissions.

A context snapshot should make clear what was included, what was excluded and why. Conflicting, missing or stale information should remain visible rather than being silently reconciled. The same applies to inferred audience conditions: an estimate cannot quietly become an approved fact.

Three meanings of context must also remain distinct:

**Domain context** describes relevant conditions in the represented world.

**Decision context** establishes the scope and conditions of a particular decision.

**Computational context** is the information actually supplied to a model or processing operation.

A fourth, runtime context, concerns the execution environment and available permissions. A computational context may contain only a selected part of the decision context. Neither should be mistaken for the complete reality or granted authority merely because it was supplied to a model.

## 6. Multiple objectives require explicit conflict resolution

When objectives compete, the architecture must not silently resolve the conflict by adding arbitrary weights.

A decision may require mandatory precedence, lexicographic priority, conditional rules, negotiated trade-offs or multi-objective optimization. Some objectives should be protected as invariants; others may allow alternatives along a trade-off frontier.

The appropriate method depends on the objective's meaning and authority. A primary objective does not automatically override every supporting or guardrail objective. Nor should a model invent priorities because one candidate produces a higher aggregate score.

When the conflict cannot be resolved under the declared policy, the system should expose the alternatives and request review or abstain.

## 7. Architectural conclusion

The future system should treat purpose, intent, objectives and context as first-class conceptual foundations of decision-making. Their relationships must be traceable, version-aware and scoped to the decision being made.

Existing AIR and JIT documents provide useful implementation experience, but they are not the limit of the architecture we should design. Their contracts and ownership boundaries must be respected while we determine what needs improvement. In particular, a runtime designed around one resolved objective reference does not prove that the future decision ontology must support only one objective.

The objective is to build a system that understands not just what it knows, but why that knowledge matters now, for which purpose, under which conditions, and within whose authority.

Core chapter: approximately 680 words. The following architecture illustrations are supplementary.

## 1\. A proposed decision-frame model

I recommend a conceptual model with six elements. This is a design model for the papers, **not a new schema or registry contract**\.

## Decision frame

The declared conditions under which a decision is meaningful.

**Question**

What must be resolved?

**Objectives**

What outcomes matter?

**Context**

Which conditions apply?

**Alternatives**

What can be considered?

**Constraints and policy**

What is permissible, and how are trade-offs resolved?

**Authority**

Who or what may propose, select and authorize?

**Bounded decision result**

Proposal · No action · Review · Abstention · Authorized selection

The key idea is that the elements must resolve together. For example, an objective without context may be too broad to evaluate; context without an objective may produce interesting information without a decision purpose.

## 2\. Mathematical illustration - objectives and context

Let a decision frame be\:

$$
D=(Q,O,C,A,K,P)
$$

Where\:

- $Q$\: decision question.
- $O$\: declared objective set.
- $C$\: resolved context.
- $A$\: decision authority.
- $K$\: constraints.
- $P$\: applicable decision policy.

The relevant context is not necessarily the complete available context. It is a selected subset\:

$$
C_Q(t)=
\operatorname{Resolve}
(C_{\mathrm{available}},Q,t)
$$

The resolver must consider scope, ownership, relevance, freshness and permissions. Its output should retain provenance and make omissions visible.

For multiple objectives, represent their evaluations separately\:

$$
\mathbf U(z)=
\begin{bmatrix}
U_1(z\mid C_Q)\\
U_2(z\mid C_Q)\\
\vdots\\
U_n(z\mid C_Q)
\end{bmatrix}
$$

Here $z$ represents a candidate or configuration.

We do not automatically reduce this vector to\:

$$
S(z)=\sum_i w_iU_i(z)
$$

That transformation is appropriate only where the objectives are genuinely commensurable and the weighting policy is authorized. Otherwise, precedence rules, constraints or Pareto analysis may be more appropriate.

## 3\. Worked Activative example - one business, three different decisions
[![EP1 CAP Boulanger : Tout savoir sur l’épreuve pratique](https://images.openai.com/static-rsc-4/8EfnbB8sAfZWw9he5YKpnj4gduSR_MNBKq5ioZY6xhJq1nJwOQeVJEpA7sPDLNQRG6DEZgbP6__q5aU5erMEx09KWJLU_5vmm6xGA2ITcN08A6C9P1xXPUkk7IuLdmr6dG8hoKQtblWgLHBjvoWwjJBoil4ds1Af627V0aVzshSOV1yzh_OpM_g9-0wdmiKr?purpose=fullsize)](https://www.espace-concours.fr/faire-formation-boulanger/les-epreuves-generales-du-cap-boulanger/ep1-cap-boulanger-tout-savoir-sur-lepreuve-pratique)

[![Tren Bakery 2026 yang Dicari Konsumen, Dari Clean Label hingga Konsistensi - Filmapro.co.id](https://images.openai.com/static-rsc-4/tSGdmgOuAeJOzfSy9H8U-CdEuq8OBigFI6WelLqeEiTE6jz24APyq53RQZdDkk3oTCVfxu8Ww3PTViW44g3zVcODydma9-xl0s2nuKp-NT9Nq5MpgJG3rjeEa9XcxRcaLypKmyHt0Ajz5V6zeNkRpqacNW8ELMYZhb9vI-syo7Kvzz5grGptZi5ym3933vbd?purpose=fullsize)](https://filmapro.co.id/post/trend-update/news/tren-bakery-2026-yang-dicari-konsumen-dari-clean-label-hingga-konsistensi)

[![Baker employee of bakery in the workshop workshop of artisan bakery baking loaves in the oven](https://images.openai.com/static-rsc-4/HILTh4mmiMFdsPceUj0xKTOG1cMPlCuHdVOgWn5X5hps1usP99swj_VQs8ecwcz8-WXtsb2qftEqL3SdQlcD127fBef3GjYAXhxEwbinyWh7ZCkh76In4iT0cOI-tDnPqpCL6x92UYO13s38iiKk_130GGKiZNOGDKWfjRk5d0O-5AWbtw7QrNR9gzJqKUh7?purpose=fullsize)](https://media.gettyimages.com/id/1515770624/photo/baker-employee-of-bakery-in-the-workshop-workshop-of-artisan-bakery-baking-loaves-in-the-oven.jpg?b=1&s=612x612&w=0&k=20&c=isKan_vUshf99_Dkwmx85bkS0pyxW6kmtPQ-XblMbf4=)

[![Cómo consulta un autónomo recibos de la Seguridad Social | BBVA](https://images.openai.com/static-rsc-4/exH0MUQ5LBVb7DXHcVGpyM2Jk-30kA61OmgWmKoM8ZorVZDGUpFVZpOXFh4YXSZzs7o_7Zh7Can5YyQn959y1zKAfWQ8fEc-P13TV3nA0UJRnY_m-q1s9UWw99j4dl6MoqvjKRYGvwH3urdDljTniPEIWubHwW0fMoX818dsqxRM90YjKcvvrpXez1fFNDwM?purpose=fullsize)](https://www.bbva.es/finanzas-vistazo/ae/cuentas/recibos-autonomos-seguridad-social.html)

[![New Things Coming From Driftwood’s Oven | Pittsburgh Magazine](https://images.openai.com/static-rsc-4/q3SY4-k6nCOXnUyKVfO4Wqi4HEs5KR_osfaVCUXVz_JNTMZCBTHFhK4hncDWG8jQwkLHrY0ynq9MWLeiop3RynIopbJOTc5Ax8JvWT4T1A0laM3z9KhE-qg0d-rC--e_v4AikygXBygO9eNtHT6m5lROWTkRdrCmb48nprEMyqj3i2n9RkAU9kY2_fmuMOms?purpose=fullsize)](https://www.pittsburghmagazine.com/new-things-coming-from-driftwoods-oven/)

[![クルマで行く！おいしいパン屋さんめぐり旅vol.2【鎌倉】 - カエライフ ～ クルマとカスタムで暮らしをカエるーCUSTOM ENJOY LIFE](https://images.openai.com/static-rsc-4/R_F7DPGltZOxrqq1FelAU_Qsm4nzinShnNfQAFdJr2UzfH8a8j6hFsMu_gYxpvLUGIdiePJ2co3yc_IY5anBjPLkIb7G4OiOBROD8oCAfpkoXZdHnQvBJVl96ixutPHiD5uHF4Jv-hnvAN1E8fVZ-xlKhvjMdwBACMLwJEgHql0Yf8vtEA4DutrjfSawnYyo?purpose=fullsize)](https://kaelife.hondaaccess.jp/entry/20220405_01)

[![Bäckerei in Hohenmocker - Hofbäckerei Klee und Wäschle GbR](https://images.openai.com/static-rsc-4/D0keg0BP1ELUm896Mfrd9sMjqhE5C21WajNn3PO478e0sw33m0mgeREjmgepy4J_xlJf1pUtmx7FNuG6zCNaND32zBTzp-U6-MxPUJcBXd8Mkwg9943jyaBzGidlIMHst07-qz2sMvmZsOoa7OMvH_vCTF6vH3mwdw5uWeyLDhX40NyTNuWJvnBlVDSbTAHk?purpose=fullsize)](https://www.hofbaeckerei-klee.de/)

[![La boulangerie artisanale bio de Patrick Gomez](https://images.openai.com/static-rsc-4/ONrUeL7Dw5xZVRRaHv_xcMymkj7ekrft5vH78bn8BJxvWNCcDRAqOJfDDRbyQi0WGPPRz7-VXnUm549VUB6leOPnyRbv7P2iqcvLqDVz8rUSkvSLtcUj9RmNPcPdRLMpQNs63QSwhrmZUbnCJn-oTLPaP25-gR986xL0gT9PduATD-yHa3M0R9uac38YQFEi?purpose=fullsize)](https://www.latoque.fr/produits-ingredients/article/832327/la-boulangerie-artisanale-bio-de-patrick-gomez)

[![Minibakeriet (bakery) | Visit Nordfjord](https://images.openai.com/static-rsc-4/bCexe6YLOnLKIEYW_icwi36FH4BU2UeUA_SNbMFw0T3uOmm9VT9ssL5VOxeAUfA9E-8m4c5DP65aUdCi-eHI2MX9O0Zos-389DemfuJ9KGke_CM8_e131qT6_Udmq7c84_jT2hnyIf2eyddJ1u23594yWSqhvOZD-GN9Vbm1AFxL_m4HrcXx7yYQGtaeqhJx?purpose=fullsize)](https://www.nordfjord.no/en/minibakeriet-bakery)

[![Groundbake Bakery, Cronulla - Bakery Restaurant Menu, Phone, Reviews | AGFG](https://images.openai.com/static-rsc-4/7of8FzRZribLBi0Nfoc3cYsIXiXT_KiHHkdTa-KTX3blaKuNFzilHU6gBLYuwaFS60KQN-WE-HHB9Fpva2g4vS2WY0gRHwxBE0Ast8qgOJ6vdNF_qlLlOfOHTsCl_sOJzwYwE6VoyxHaQZmPmf9yo4d3JTeVFN8xTDXo905ooM2R6sDSSVqs87V59pHqqAIM?purpose=fullsize)](https://www.agfg.com.au/restaurant/groundbake-bakery-89768)

Consider a local bakery with authentic footage of its production process, its products and customers.

The underlying entity and evidence remain the same, but the decision frame changes\:

| Decision | Objective | Context that becomes especially relevant |
|--------|--------|--------|
| Establish craftsmanship | Demonstrate a verifiable production practice | Source footage, process details, owner evidence and visual clarity |
| Introduce the business | Help unfamiliar viewers recognize the business and what it offers | Local identity, audience familiarity and format |
| Encourage a visit | Communicate a relevant reason to visit | Current offer, locality, audience relationship, availability and approved CTA |

The same close-up of dough preparation may be central to the first decision, supporting material for the second and insufficient by itself for the third.

This is why the architecture must not establish a permanent universal relevance score for every asset. Relevance is conditional on the decision frame.

## 4\. Coding illustration - context resolution before evaluation

The following example illustrates the architecture only. It is not an approved implementation contract.

```python
def resolve_decision_frame(
    question,
    objective_refs,
    context_refs,
    constraints,
    authority,
    resolver
):
    objectives = resolver.resolve_authorized_objectives(
        objective_refs
    )

    context = resolver.resolve_context(
        refs=context_refs,
        question=question,
        required_scope=objectives.scope,
        validate_ownership=True,
        validate_freshness=True,
        validate_permissions=True
    )

    if objectives.has_unresolved_conflict:
        return {"status": "REQUIRES_REVIEW"}

    if context.has_missing_mandatory_evidence:
        return {"status": "ABSTAINED"}

    if not authority.permits_decision(question):
        return {"status": "BLOCKED"}

    return {
        "status": "RESOLVED",
        "question": question,
        "objectives": objectives,
        "context": context,
        "constraints": constraints,
        "authority": authority
    }
```

The important principle is that the system resolves its purpose and conditions before attempting to evaluate alternatives. The model cannot invent an objective or silently fill a missing context reference.

## 5\. How the existing archive informs the design

The source documents reveal useful mechanisms, but I would give them different evidential roles\:

| Existing document | What we can learn from it | Important qualification |
|--------|--------|--------|
| `20_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAMS.md` | The chain from observation and signal through objective to content decision and outcome | Existing semantic distinctions should be preserved and tested as we develop the wider model. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Exact objective, audience and locality references; bounded question and abstention | M0127 is a specific runtime mandate, not the complete future objective ontology. Its acceptance requires implementation evidence. |
| `09_CONTEXT_PREMISE_AND_AMPLIFICATION_RESEARCH.md` | Audience reality as a structured substrate, and research directed by an activation gap | This is V1 bundle material; it is useful prior art, not automatically current normative authority. |
| `activative_intelligence_pack_compiler/.../context-requirements.md` | Required context references, edge pressure, format goal, desired reaction and wrong-reading locks | A specific compiler context contract, not a universal list for every decision. |
| V3 JIT Skill Compiler | Separated global grammar, entity-specific vaults and ephemeral context artifacts | Existing architecture to learn from and reassess, not a limitation on future design. |

One particularly important distinction: the inventory identifies `TS-AIR-009`'s `DecisionContext` as `CANDIDATE_NOT_CURRENT`\. I therefore use *decision frame* here as a conceptual term, not as an instruction to adopt that proposed schema.

## 6\. Chapter 04 responsibilities

| Role | Responsibility |
|--------|--------|
| **PLANNER** | Develops objective relationships, context dependencies and decision-frame logic. |
| **MAPPER** | Maps relevant context and objective concepts to existing owners and source evidence. |
| **CLASSIFIER** | Identifies contextual categories and typed objective relationships. |
| **AUDITOR** | Checks objective authority, freshness, scope and ownership conflicts. |
| **VERIFIER** | Tests conflicting objectives, irrelevant context and stale-evidence scenarios. |
| **COORDINATOR** | Manages the chapter's review and handoffs. |
| **HUMAN\_COMMANDER** | Approves the conceptual direction and any changes requiring human authority. |

---

## What Chapter 04 establishes for Chapter 05

**Chapter 05 - Mathematical Representation Landscape**

Now we have established what the system represents, why it makes decisions and under which conditions those decisions have meaning.

The next question is\:

**What mathematical representations can express that knowledge without destroying its structure?**

I recommend comparing at least these families\:

1. Scalar representations and normalized measures.
2. Ordinal and categorical representations.
3. Feature vectors and multidimensional spaces.
4. Matrices and relationship representations.
5. Graphs and dependency structures.
6. Semantic embeddings and latent representations.
7. Temporal and state-space representations.
8. Probabilistic representations and uncertainty.

Crucially, we should not assume that one family is the foundation and all others are extensions. We should investigate what information each preserves, what it loses, what operations it supports and where combining representations becomes valuable.

That will let us design the mathematics around the new decision architecture rather than adapting the architecture to whichever mathematical model happens to be easiest to implement.
