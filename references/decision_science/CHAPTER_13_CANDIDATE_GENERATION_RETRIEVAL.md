# Chapter 13 - Candidate Generation, Retrieval & Creative Search

*How a decision system discovers, constructs and preserves alternatives before evaluating and choosing between them.*

## 1. Decisions depend on the alternatives discovered

A decision process can only choose among the alternatives it considers. If candidate generation is narrow, retrieval is biased or creative search repeatedly produces familiar solutions, even an excellent evaluation model may return a poor result.

Candidate generation establishes the possibilities available for consideration. Retrieval finds relevant existing entities or solutions from available knowledge. Creative search constructs or transforms alternatives that may not already exist as complete objects.

These operations are related but distinct. Retrieving a scene from a media vault does not create a new scene treatment. Generating a treatment does not establish that the required footage exists. A semantically similar asset is not necessarily a suitable candidate. The architecture must preserve these distinctions while allowing different discovery methods to cooperate.

## 2. Multiple sources can generate candidates

Candidate sources can include structured registries, taxonomies, deterministic rules, semantic retrieval, embeddings, relationship graphs, temporal records, existing creative recipes, human submissions and generative models.

Different sources discover different kinds of possibilities. A taxonomy can retrieve every asset assigned to a category. An embedding can discover semantically related footage that lacks an exact category match. A dependency graph can identify components compatible with a scene. A generative process can propose a new combination of ingredients or a different narrative treatment.

No single method should be assumed to provide complete coverage. Hybrid retrieval can combine methods while retaining the source and reasoning behind each candidate.

## 3. Retrieval is not evaluation

Retrieval identifies candidates that appear relevant to a query or decision context. Its primary purpose is discovery and coverage, not final judgment.

A candidate retrieved because it resembles an evidence-reveal scene may still fail evidence requirements. A candidate matching a brand's visual language may be unsuitable for the current audience or format. Retrieval relevance is therefore not equivalent to preference value, eligibility or recommendation quality.

The architecture should preserve separate measures for retrieval relevance, evidence support, feasibility and contextual suitability. A candidate should not receive final authority merely because it was returned near the top of a search result.

## 4. Creative search constructs possibilities

Creative search explores combinations, transformations and alternatives. It can recombine existing ingredients, vary selected dimensions, substitute compatible components, explore different narrative sequences or propose new treatments.

The search space may be combinatorial. With many possible scenes, treatments, effects, transitions and audio choices, exhaustive generation becomes impractical. The system needs structured exploration, bounded variation, search heuristics and pruning.

Creative diversity must also be intentional. Producing many superficial variations does not create meaningful alternatives. Candidates should differ along dimensions relevant to the objective, such as narrative role, evidence strategy, composition, emotional route or execution approach.

## 5. Candidate diversity and coverage

A useful candidate set should balance relevance with diversity. If every candidate is nearly identical, the system cannot explore meaningful alternatives. If candidates are unrelated to the decision, diversity becomes noise.

Candidate selection should therefore consider both individual relevance and set-level coverage. It may preserve several distinct solution families, maintain alternatives across important objectives or use controlled variation to avoid premature convergence.

Diversity should not override mandatory requirements. Nor should a representation's geometric distance be treated as proof of creative difference. Distinctness must be evaluated using dimensions that reflect the decision's actual meaning.

## 6. Constraints shape search without silently narrowing possibility

Some constraints can be applied during candidate generation to avoid impossible or prohibited possibilities. Others require complete candidate information and should be checked after generation or retrieval.

Early pruning improves efficiency but can create false exclusions if context is incomplete or a filter is overly restrictive. The system should therefore distinguish confirmed rejection, provisional filtering and unresolved eligibility. Where necessary, it should preserve exclusion reasons and allow controlled re-evaluation when context changes.

An important principle is to avoid using soft preferences as hard retrieval filters. A preference for restrained motion should not eliminate every energetic alternative unless an authorized policy makes that condition mandatory.

## 7. Candidate provenance and search traceability

Every candidate should retain enough lineage to explain how it entered the decision process. Was it retrieved from an existing registry, derived from an asset, assembled from components, generated by a model or submitted by a human?

For transformed or generated alternatives, the architecture should preserve source references, transformation methods, model versions, relevant parameters and dependency relationships. Generated creative proposals must not become fabricated source evidence. A proposed scene treatment can be new; the factual claims and source material supporting it must remain traceable.

Search decisions also matter. Relevant exclusions, pruning operations and unresolved conditions may need to be recorded so that the system can explain why certain possibilities were not considered.

## 8. Activative application and architectural conclusion

An evidence-reveal decision may begin with a business objective and retrieve relevant source footage, existing scene recipes and compatible creative ingredients. Semantic search can discover related material, while structured rules establish asset categories and dependencies. Creative search can then propose several distinct treatments and narrative sequences.

The resulting alternatives are assessed for relevance, feasibility, evidence fidelity and preference alignment. Only then should ranking, selection or optimization occur.

The future architecture should support multiple candidate sources, controlled creative generation, meaningful diversification, context-aware search, provenance and explainable pruning. Existing retrieval and variation systems provide prior art, but they must be evaluated against the broader requirement: discovering a sufficiently rich and defensible set of possibilities for the decision at hand.

The objective is not maximum candidate volume. It is a useful, diverse, traceable and admissible search space from which a justified decision can be made.

Core chapter: approximately 680 words. The following architecture, mathematics and implementation illustrations are supplementary.

## 1\. Separate the three discovery operations

These three operations should be distinguishable in the future architecture.

(Retrieval)

**Find what already exists.**

Search existing assets, recipes, components, knowledge, events and other registered entities.

Output: references to existing candidates, with retrieval provenance.

---

(Generation)

**Construct new possibilities.**

Create candidate combinations, configurations or proposals using declared ingredients and rules.

Output: proposed alternatives, with source and transformation lineage.

---

(Creative search)

**Explore different directions.**

Vary, recombine, transform and expand alternatives to discover meaningfully different solutions.

Output: a diverse collection of candidate approaches for subsequent assessment.

An embedding search may retrieve relevant footage. A generative process may propose a three-shot sequence using that footage. A creative search process may then explore alternative narrative structures for the same objective.

These operations should not be collapsed into one generic `generate_candidates` operation because they have different inputs, outputs, failure modes and provenance requirements.

## 2\. The candidate discovery architecture

I recommend a multi-source discovery process with a shared candidate interpretation layer.

## Candidate discovery pipeline

**Decision frame**

Question, objectives, context, constraints and available authority.

**Structured retrieval**

Taxonomies, registries and rules

**Semantic retrieval**

Embeddings and similarity search

**Relationship search**

Graphs and dependencies

**Human submissions**

Editorial and domain expertise

**Recipe retrieval**

Existing scene and treatment recipes

**Creative generation**

Recombination and model proposals

**Candidate normalization and lineage**

Identity, type, source, derivation, context, version and unresolved information.

**Search-space management**

Deduplication, diversity, relevance, provisional pruning and coverage checks.

**Candidate set for assessment**

A traceable set of alternatives passed to eligibility, evaluation and decision processes.

This pipeline is a conceptual model. Individual retrieval and generation mechanisms may operate in parallel, and candidate discovery may be repeated when assessment exposes a gap.

## 3\. Mathematical illustration - candidate relevance and set diversity

There are two distinct problems\:

1. Is an individual candidate relevant?
2. Does the complete candidate set provide enough meaningful variety?

Let $q$ represent a decision query and $x$ a candidate.

A retrieval system may calculate\:

$$
R(x\mid q)=\operatorname{sim}(E(q),E(x))
$$

Where $E$ maps the query and candidate into a compatible embedding space.

This measures a particular form of semantic similarity. It does not establish evidence validity or eligibility.

### Set-level diversity

Let $C$ be a candidate set and $d(x_i,x_j)$ a suitable distance or dissimilarity measure.

One simple diversity measure is average pairwise dissimilarity\:

$$
D(C)=
\frac{2}{|C|(|C|-1)}
\sum_{i<j}d(x_i,x_j)
$$

This can help detect a candidate set containing many near-duplicates.

However, maximizing this value alone could produce irrelevant alternatives. A useful candidate-selection objective must balance relevance and diversity\:

$$
\max_{C'\subseteq C}
\left[
\sum_{x\in C'}R(x\mid q)
+
\lambda D(C')
\right]
$$

Subject to a candidate-set size limit and applicable constraints.

Here, $\lambda$ determines the trade-off between relevance and diversity. It is a design parameter, not a universal constant.

**Important limitation\:** the distance function must represent meaningful creative or semantic differences. Large embedding distance does not necessarily mean that two treatments are creatively distinct in the dimension that matters.

### A second approach: maximum marginal relevance

A useful retrieval strategy is Maximum Marginal Relevance (MMR)\:

$$
x^*=
\arg\max_{x\in C\setminus S}
\left[
\lambda R(x\mid q)
-
(1-\lambda)
\max_{s\in S}\operatorname{sim}(x,s)
\right]
$$

Where $S$ is the set of candidates already selected.

This balances query relevance against similarity to already selected candidates. It is useful for constructing a diverse shortlist from a larger retrieval pool.

## 4\. Search-space growth and combinatorial complexity

Creative generation can become expensive very quickly.

Suppose a scene treatment has five independent choices\:

- Four narrative structures.
- Three composition treatments.
- Four visual treatments.
- Three motion treatments.
- Three audio treatments.

The naive configuration count is\:

$$
N=4\times3\times4\times3\times3=432
$$

With more components, combinations grow multiplicatively.

The system should therefore avoid generating every possible combination before checking whether it is meaningful or feasible.

I recommend investigating\:

- **Hierarchical search\:** explore broad solution families before detailed configurations.
- **Constraint-aware pruning\:** remove combinations that are provably impossible.
- **Progressive expansion\:** increase detail only for promising alternatives.
- **Controlled variation\:** deliberately vary selected dimensions rather than randomly changing everything.
- **Search budgets\:** establish bounded computational and creative exploration.
- **Coverage tests\:** check whether important solution families were represented.

A crucial caution: early pruning must not remove a candidate merely because it conflicts with a soft preference. That would prematurely narrow the creative search space.

## 5\. Worked Activative example - discovering evidence-reveal treatments
[![Mastering Timeless Sheepskin Coats and Leather Jackets in Turkey](https://images.openai.com/static-rsc-4/heSbMvLUZCiEFtSixmaVe-ANWxP20Q_td0YVAuAGwDRCL0WSlJZfYdNRIugF5Xxh5PQw8tfCLgrfckVF1nEVl2NMBpIz4v2cr1TD1B2wtfUek3lWLlHwxW7bar-5ypiqv3tloWKPWuch8BwGaK4SZUXNAyqBNznU4fFWTrUYrBVpSe3Adn5svNhv3SD0UIWb?purpose=fullsize)](https://www.bykani.com/post/the-art-of-crafting-timeless-sheepskin-coats-and-leather-jackets-in-turkey)

[![Macro Art Of Handcrafted Details Leonardo Ai Prompt | PromptBase](https://images.openai.com/static-rsc-4/xahmVP005sr8-ik937S-SLdmAqN-f8TcD86GieNcr-vshN9NIjtxyPquK24H4P1eXulcelvA2QRairL0gDigPcLnbAch2dXD8gyAmLVRLNN_kwe2uWBsWzLyZlOCAFEsnZzsiMJZ7OzrtHHKimqKCuN4sQvH7GRJfYD7uD6QBrUBaNnG2p_eFqbgtiR0NMTq?purpose=fullsize)](https://promptbase.com/prompt/macro-art-of-handcrafted-details-2?srsltid=AfmBOorvJs3zFzGiQ0ex1F-iAHDXoEDvNlHbFmvd_2cXCPCFluUOs-ch)

[![Craftsmanship & Manufacturing Process | Master Leather Atelier | UNICON LEATHER](https://images.openai.com/static-rsc-4/svks17cjWCmObhwTAlJ_wWSLd1hz2kwxt41foyN4Q-dGms7RYdIKisrifarq29yg5yhZNckpKuaG_LLp3optkuXI6l6BbQN-qqC3fqeA7ifh-Y21nraVt8JT3iDLZObOT-72a4ADM9dOM97TCo-OSux77ur7hVqy1lBKRPHY6HXqJyyOjyQXmJBwnF_W3ZTt?purpose=fullsize)](https://www.uniconleather.com/craftsmanship)

[![About Theodoros | Handmade Leather Wallets & Timeless Design  – Theodoros Leather](https://images.openai.com/static-rsc-4/8QAMEGoPOATQCSfa35KNEhcbaezwYEjI8YZ_W2x8PoPpLN2YrTybxMRajHHyHLaHCcezGfU8KAbIKIzjWDDNXOqFn6u37Mg2fO72Drxr6AidAQMFAgtUBB3mXObQav-hoKKUhZqFADlQyad7SDQynF2WFs1iT96eLFGUOTZEHx8vK0_Z8IPRvGJsb9AtkYof?purpose=fullsize)](https://theodorosleather.com/pages/about-us)

[![Production of our Leather Accessories](https://images.openai.com/static-rsc-4/H4YnTFj1e8j6MNcIMPiDO69KGZ90sNgQJG-PR8Djx-krsSNiefO7ZUHfYu6nRrBswYL5hwaWxQwf1lSnqzKhssImGOmtuxNGgsugsxlU5W2XQ-C9OQlx_mtAlcGyVlsDSXWk54WCWc6VeJquxlByK9XPYJkuT1csOU7tZhK3ZtQ96dvmhpLpIV6NiLgQZ0c8?purpose=fullsize)](https://www.graf-von-faber-castell.com/production-leather-accessories)

[![【 Descubre el arte inigualable del artesano del cuero 】 - Santomar](https://images.openai.com/static-rsc-4/Vy-nXW_xsdAkSLQdItJDuHC0rLfSVKpSv-4JVdVZRgNDl8wedfYt39t8NEkv1DzjEOlV_YVZOSTDhioU1Mv3AqCh_gEYUl8q_uTQsALjpAyASyuLm3RAXg5VGcyYkHTKNoz14-jtbVif8eIA8bi3t3J9-4nTY222WDNNdl7uEM4FLzVm7ZZ9dOWf8nAHwG8L?purpose=fullsize)](https://carterasdepiel.es/blog/news/el-legado-inigualable-del-artesano-del-cuero)

[![Guida al cuoio fiorentino: artigiani e botteghe | Homelink De' Medici](https://images.openai.com/static-rsc-4/c1ao81sB5etSdgQq8rAdW9X7U-1bQrxcfQjK04UL5oeNZV8JpnwCi4VG65C2GndDPkIM_03_faXTzMpR1JkdSJBA96eZuU9D7ZN1OxmSlZYwq0SKkBvfrCmYuCiG3OVI_T3qR96DdQZXLPKP-5Al3X0_kT36ckYOXPwD9I-3L2ASwKfjloKHTFiEztqGke4_?purpose=fullsize)](https://homelink-demedici.eu/guida-al-territorio/firenze-cuoio-artigianato-guida)

[![Book Poble Espanyol Tickets | Spanish Villages](https://images.openai.com/static-rsc-4/bwfMwnFkfrjBVQfr55CwndU-3LnRfjVa2QESfCmiMAjCkAb9BJNUqQEnG3Q3zuPeR7quKd1hFjusMNN8VQ4hIIU3d6Wl-EkiJYRi9DP2onDoA2G8LX-uDkLC4Cd_YtcLWrvfezdiQ5IR5g7rYvtaEJe8DFb9aXOhUq92CIs6EfTnLgowAPejNu7hI8v7rK1y?purpose=fullsize)](https://www.headout.com/poble-espanyol-tickets/poble-espanyol-e-17255/)

[![Gifting  – Jeengar](https://images.openai.com/static-rsc-4/ObMP1nCpSyKEct3Zx5EtmduNQIDgZ8beYkgwltefjOZwqUkIt5gFaur2mPdrtZbJH8W1i45z24IdEc3_N-GL99S70tXAmezj7XFSMVvPrlm9YvwSxvTPbd6XztuSmXTSNa1FjRuSCpu5ef4lliJdQitGc0pZY0H7jV7zrst37S3mle30pFt968VJJOHS113M?purpose=fullsize)](https://jeengar.com/pages/gifting?srsltid=AfmBOor5tBHkHOisZnQK0kOEnlwoKH5LF2loVCMnaqb30sxUy65KWbxU)

[![Artisan working with leather](https://images.openai.com/static-rsc-4/ujASuNRjwy2bBxgmZSesX1uNdQG1V6X2qybl35ih-g9lq6c_qAL_CM4hrorCntSTaXPZxevZaMNrO0FbnNrH70jeWHceuq0PQUZ0GPL0XeNXpDPr-RnO1rlpLYxRZaCkWKHRpsnw99Ezdwi_C0M5U-37cUySKm4ASTjDEFFAw1dDlWiy5vHlbLjv03kVHld4?purpose=fullsize)](https://media.gettyimages.com/id/459965015/photo/artisan-working-with-leather.jpg?b=1&s=612x612&w=0&k=20&c=5yQjRDOVOW1Yik3xP3ahurt0f1doWuG-wnrynhglXHA=)

[![Why Artisan Leather Craftsmanship Makes Handmade Leather Goods Worth It](https://images.openai.com/static-rsc-4/W4Q0GrSWJmyYw3ZW0DWzLWFHPQs4iYI9pM1s1o9xenaE4eFZGO-sf7npJ-ChxZXGq_4BMlSORL51EASmnQLKBuaK1Lleuz0vpbgGaOj1TI2PhRf6GOHlNX4rR7Ujxq-a9pSmpTebxAtWOSCIWugVgii6N2KSHGH96MJbnNo7xeUDpoh9KmJe89b0Y4P1eETF?purpose=fullsize)](https://www.rlrleather.com/post/why-artisan-leather-craftsmanship-makes-handmade-leather-goods-worth-it)

[![León Handicrafts Tour - Book Online at Civitatis.com](https://images.openai.com/static-rsc-4/6vJy_9Nqpp9Mggk-xWHlplnTeq2XS7VQKeYRoxgyhgbOR1o6lEMqlUQWrUV2s8Do0VEDalSxzeeTOek1w3A3zFawRJVwzBmKjWsvvFyhd3VzDy2L_yj7ziN6Y2itE3vrL25oFGXup6HCPDJ88zSGU4cRtWcMFl-s2al99JJPsIcge7YXTEz9PEgNCQXODTQb?purpose=fullsize)](https://www.civitatis.com/en/leon-mexico/handicrafts-tour/)

Suppose a local business wants to communicate the quality of its craft process.

The system has access to\:

- Workshop video.
- Product detail footage.
- Spoken explanations.
- Existing scene recipes.
- Brand and format requirements.
- A declared Activative objective.

It might discover three different solution families\:

**A. Process-led treatment**

The viewer sees the sequence of making.

Source footage, action continuity and process visibility are the primary ingredients.

---

**B. Detail-led treatment**

The viewer recognizes the specific craft details.

Close-up imagery, descriptive evidence and precise visual emphasis are central.

---

**C. Transformation-led treatment**

The viewer understands the relationship between process and finished product.

Before-and-after relationships, temporal progression and visual continuity are emphasized.

These are meaningfully different creative approaches, not merely three different transition effects.

The system can retrieve footage for each treatment, identify missing evidence, generate compatible configurations and preserve their distinct narrative strategies for later comparison.

A candidate might be creatively interesting but lack the source evidence needed to execute it. That should remain a visible candidate deficiency, not be covered up by generating fictional footage references.

## 6\. Candidate provenance - the minimum conceptual information

I recommend investigating a candidate lineage model containing these conceptual fields\:

| Information | Purpose |
|--------|--------|
| Candidate identity | Distinguishes this alternative from other alternatives |
| Candidate type | Identifies whether it is an asset, recipe, configuration or proposal |
| Source references | Establishes where its ingredients or information originated |
| Discovery method | Retrieval, generation, human submission or transformation |
| Derivation lineage | Explains how it was constructed |
| Context reference | Identifies the decision context in which it was considered |
| Representation references | Identifies relevant features or semantic representations |
| Search status | Discovered, provisional, retained, excluded or unresolved |
| Exclusion reason | Explains why a candidate was removed from consideration |
| Version information | Preserves transformation and generator versions |

This is a conceptual checklist, not a proposal to create a new `Candidate` database table or registry without first resolving ownership.

An important additional distinction: a generated candidate can have a valid generation history without having validated evidence. The lineage of the proposal and the truth of its claims are separate matters.

## 7\. Coding illustration - hybrid discovery and diversification

This simplified example illustrates combining multiple retrieval sources and removing duplicate candidate references. It is not an approved project implementation.

```python
from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Candidate:
    candidate_ref: str
    discovery_method: str
    source_refs: tuple[str, ...]
    relevance: float
    family: str

def merge_candidates(
    source_results: Iterable[Iterable[Candidate]],
) -> list[Candidate]:
    merged: dict[str, Candidate] = {}

    for results in source_results:
        for candidate in results:
            existing = merged.get(candidate.candidate_ref)

            if existing is None or candidate.relevance > existing.relevance:
                merged[candidate.candidate_ref] = candidate

    return list(merged.values())

def retain_solution_families(
    candidates: list[Candidate],
    max_per_family: int = 2,
) -> list[Candidate]:
    if max_per_family < 1:
        raise ValueError("max_per_family must be positive")

    ordered = sorted(
        candidates,
        key=lambda c: c.relevance,
        reverse=True,
    )

    counts: dict[str, int] = {}
    selected = []

    for candidate in ordered:
        count = counts.get(candidate.family, 0)

        if count >= max_per_family:
            continue

        selected.append(candidate)
        counts[candidate.family] = count + 1

    return selected
```

This example uses solution families as a simple diversity mechanism. A real system would need richer semantic distance, candidate compatibility and objective coverage checks.

## 8\. What I recommend improving in the new architecture

I would prioritize seven capabilities\:

1. **Hybrid candidate discovery\:** structured, semantic, graph-based, temporal, human and generative sources.
2. **Candidate normalization\:** common interpretation of candidate identity, type, context and lineage without erasing source-specific information.
3. **Purpose-driven diversity\:** ensure different meaningful solution families are explored.
4. **Progressive search\:** expand and refine the search space based on evidence and decision needs.
5. **Constraint-aware pruning\:** reject only what is demonstrably inadmissible; preserve uncertain exclusions.
6. **Candidate coverage measurement\:** identify whether the search explored the relevant dimensions and alternatives.
7. **Search explainability\:** retain discovery methods, transformations, exclusions and reasons.

I would also investigate whether different decision types deserve different search strategies. Finding a matching source asset, discovering an alternative narrative structure and optimizing an entire sequence are not the same search problem.

## 9\. Existing architecture to examine

The reference archive provides several useful prior approaches\:

| Existing source | What it contributes |
|--------|--------|
| `V2_CCV_Combinatorial_Controlled_Variation.md` | Controlled variation, multiple vectors and structured creative alternatives. |
| `V2_Matrix_of_Edging.md` | Candidate construction, meaning primitives and candidate survival evaluation. |
| `V2_Conscious_Movement_Alchemy_and_Craft_Doctrine.md` | Creative recombination and quality assessment. |
| `V2_Conscious_Sequencing_and_Expression_Acquisition_Engine.md` | Ingredient roles, acquisition, sequencing and evaluation gates. |
| `scene_intelligence/CMF_Master_Scene_Intelligence.md` | Containers, components, templates, effects and existing scene-building knowledge. |
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | How discovered and resolved ingredients eventually become bounded execution capsules. |

These models should be compared against the capabilities proposed here. In particular, we should examine whether their candidate discovery is sufficiently diverse, whether retrieval relevance is kept separate from eligibility and whether search provenance is adequate for future evaluation and learning.

## 10\. Chapter 13 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **MAPPER** | Identifies candidate sources, repositories, taxonomies and existing generation mechanisms. |
| **CLASSIFIER** | Establishes candidate types, discovery methods and solution families. |
| **PLANNER** | Designs the search strategy, dependencies, budgets and coverage requirements. |
| **EXECUTOR** | Tests retrieval, recombination, variation and candidate normalization. |
| **AUDITOR** | Checks source provenance, permissions, scope and unsupported candidate claims. |
| **VERIFIER** | Tests diversity, duplication, search coverage, pruning and candidate lineage. |
| **COORDINATOR** | Manages discovery stages and handoffs to subsequent assessment. |
| **HUMAN\_COMMANDER** | Approves creative directions or decisions requiring human authority. |

---

## What Chapter 13 establishes for Chapter 14

**Chapter 14 - MCDA, Ranking &amp; Optimization**

Chapter 13 gives the system a meaningful set of alternatives. Chapter 14 must establish how those alternatives are compared and how the preferred solutions are determined.

I recommend concentrating on\:

1. Multi-Criteria Decision Analysis (MCDA) and its different model families.
2. Ranking versus selection versus optimization.
3. Compensatory, non-compensatory and outranking methods.
4. Pairwise comparison and preference aggregation.
5. Pareto analysis and multiple acceptable solutions.
6. Sequence-level and portfolio-level optimization.
7. Sensitivity, robustness and uncertainty in rankings.
8. Decision explanations and justified abstention.

One particularly important distinction should carry forward\:

**The best individual candidate is not necessarily the best combination of candidates.**

That distinction will become essential when the architecture starts choosing complete scene sequences, creative portfolios and multi-stage production plans rather than isolated ingredients.
