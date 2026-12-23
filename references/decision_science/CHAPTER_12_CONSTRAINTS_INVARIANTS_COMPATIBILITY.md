# Chapter 12 - Constraints, Invariants, Compatibility & Preference Boundaries

*Establishing what a decision system must preserve, what it may negotiate and what it is permitted to choose.*

## 1. Desirability is not permissibility

A candidate may be highly desirable and still be impermissible. A scene treatment may score exceptionally well for emotional impact and brand expression while relying on an unsupported claim, incompatible source footage or an unauthorized asset.

A preference model evaluates what a subject favors. A constraint establishes a condition that a solution must satisfy. An invariant establishes a property that must remain true across a defined set of operations or states. Compatibility determines whether entities, components, requirements or choices can coexist under declared conditions.

These concepts establish different boundaries around a decision. A system that converts every requirement into a weighted score allows attractive results to compensate for unacceptable violations. A responsible architecture must establish admissibility independently of desirability.

## 2. Constraints define the feasible decision space

A constraint is a condition applied to a candidate, configuration or process. It may concern evidence, permissions, format requirements, available resources, technical compatibility, timing or operational authority.

Constraints can apply to individual candidates or to combinations of candidates. A single shot may be valid independently, while a sequence containing that shot may violate a duration or repetition limit.

A constraint must have a defined scope, subject, evaluation method, validity period and authority. The architecture must distinguish mandatory requirements from recommendations and configurable boundaries. A constraint should not become mandatory simply because it has a large numerical weight.

## 3. Invariants protect properties across transformations

An invariant is a property that must remain true throughout a specified process or state transition. It can protect evidence integrity, entity identity, provenance, authorization boundaries or other fundamental conditions.

Constraints and invariants overlap, but are not identical. A constraint may apply to one selection or execution decision. An invariant may apply across many decisions and transformations.

For example, a scene recipe may impose a requirement that a particular claim be supported by approved evidence. Evidence lineage may be an invariant that must remain intact through extraction, editing, rendering and verification. The system should identify what must be checked once, what must be checked repeatedly and what must never be altered by a downstream operation.

An invariant needs an explicit scope. Calling every rule an invariant would obscure which properties genuinely require continuous preservation.

## 4. Compatibility is relational, not simply individual quality

Compatibility assesses whether two or more elements can work together under a specified context. A visual treatment may be compatible with a source asset but incompatible with a required caption layout. Two scenes may work independently but create repetition when placed consecutively.

Compatibility is often asymmetric and contextual. A recipe may accept a particular asset, while the asset cannot satisfy every requirement of the recipe. A scene may be compatible with one format and incompatible with another.

Pairwise compatibility checks are useful, but they are insufficient when interactions exist across larger configurations. The complete solution may need a global compatibility assessment that considers dependencies and cumulative effects.

## 5. Preference boundaries distinguish flexible from non-negotiable conditions

Preferences can define ideal values, acceptable ranges, tolerances or conditions that a subject strongly wishes to avoid. Some can be negotiated; others have been explicitly elevated into mandatory rules through authorized governance.

The system must preserve the distinction between an undesirable condition and a prohibited one. A deviation from a soft preference may reduce suitability, while a violation of a mandatory constraint may invalidate the candidate entirely.

Exceptions also require discipline. An exception is not an implicit weakening of a rule. It is an authorized, scoped departure with a reason, provenance, validity and applicable approval. A downstream model or optimizer must not manufacture exceptions to improve its result.

## 6. Constraint interactions and infeasibility

Constraints can depend on one another. A duration limit may depend on the selected format; caption placement may depend on subject visibility; subject visibility may depend on crop; and crop may depend on the composition template.

This produces a constraint and dependency structure rather than a flat list of checks.

A candidate set can become infeasible when mandatory requirements conflict or available alternatives cannot satisfy them. The system must identify the conflict and its causes, not silently relax the least convenient rule.

Where multiple feasible configurations exist, preference evaluation and optimization can proceed. Where none exists, the legitimate outcomes include abstention, requesting additional resources, seeking an authorized exception or escalating the conflict for review.

## 7. Activative application and architectural conclusion

Consider a local-business evidence-reveal sequence. The system must preserve claim fidelity, respect source and usage permissions, satisfy the selected format, maintain required subject visibility and keep within the production duration. It must also respect brand preferences and narrative requirements.

The brand may prefer restrained motion, but that preference can be flexible. A mandatory evidence condition cannot be traded away for a more dramatic result. Multiple individually admissible scenes must also be assessed for compatibility when assembled into a sequence.

The future architecture should therefore model constraints, invariants, compatibility relationships and preference boundaries explicitly. It should establish feasible solutions before applying compensatory scoring, while supporting global configuration checks where dependencies require them.

Existing rules and inheritance mechanisms offer valuable implementation experience, but the new architecture must test whether their definitions, scopes and resolution methods are sufficient. The objective is a system that can distinguish what it wants, what it may choose, what must remain true and why a proposed solution is admissible.

Core chapter: approximately 670 words. The diagrams, mathematical examples and implementation illustration below are supplementary.

## 1\. Four different architectural questions

(Preference)

**What would we like?**

The desirable direction, target value, acceptable range or trade-off.

---

(Constraint)

**What must a solution satisfy?**

Conditions defining which candidates or configurations are admissible.

---

(Invariant)

**What must remain true?**

Properties that must survive specified transformations, state changes or execution stages.

---

(Compatibility)

**Can these elements work together?**

Relationships between assets, components, requirements and configurations.

Consider four statements\:

- "We prefer natural lighting." - preference.
- "The source footage must be authorized for this use." - constraint.
- "Every edited claim must retain its evidence lineage." - invariant.
- "This caption template must work with the selected crop." - compatibility condition.

One requirement may involve more than one concept, but the concepts should remain separately identifiable.

## 2\. Mathematical illustration - the feasible decision space

Suppose $z$ represents a proposed configuration. It might be one scene treatment or an entire sequence of scenes.

Let the decision context define a collection of mandatory constraints\:

$$
H_j(z\mid Q)\in\{\mathrm{true},\mathrm{false}\}
$$

The feasible set is\:

$$
\mathcal F(Q)=
\left\{
z\in\mathcal Z:
H_j(z\mid Q)=\mathrm{true},
\quad \forall j
\right\}
$$

Where $\mathcal Z$ is the space of possible configurations.

Preference evaluation takes place within this feasible set\:

$$
z^*=\arg\max_{z\in\mathcal F(Q)}U(z\mid Q)
$$

This equation expresses an important principle: the system optimizes desirability only among admissible solutions.

If\:

$$
\mathcal F(Q)=\varnothing
$$

there is no feasible solution under the current requirements.

The correct response is not to return the highest-scoring invalid candidate. The process must identify the infeasibility and follow an authorized resolution path.

### Constraint versus penalty

A soft preference penalty can be represented as\:

$$
U'(z)=U(z)-\lambda P(z)
$$

This allows a deviation to reduce desirability.

But a hard constraint is different\:

$$
H(z)=\mathrm{false}
\Rightarrow z\notin\mathcal F
$$

Increasing or decreasing $\lambda$ cannot change that rule. A mandatory condition is not a penalty with a large enough coefficient.

## 3\. Compatibility - from individual elements to complete configurations

This is where the architecture becomes more interesting.

Suppose three components are individually valid\:

- Scene footage.
- Caption treatment.
- Composition template.

Pairwise compatibility can be represented as\:

$$
C_{ij}(a_i,a_j\mid Q)
$$

A simple configuration may require\:

$$
C_{12}=1,\quad C_{13}=1,\quad C_{23}=1
$$

However, a configuration can pass all pairwise checks and still fail globally.

For example, several scenes may each fit the format duration individually, yet their combined duration may exceed the total runtime. Or individually compatible shots may create an unacceptable repetition pattern when arranged together.

Therefore, the future architecture needs both\:

**Local compatibility\:** checks between individual entities or components.

**Global compatibility\:** checks on the complete configuration, including cumulative constraints, dependencies and interaction effects.

Compatibility should not automatically be represented by one universal similarity score. Some relationships are Boolean, some conditional, some directional and some quantitative.

## 4\. Constraint dependencies and propagation

Consider this simplified editing dependency\:

**Scene and source asset**

**Crop and composition**

**Subject visibility**

**Caption placement**

**Template and animation**

Simplified dependency illustration. Actual dependencies may be bidirectional or involve several upstream inputs.

A change in crop can affect subject visibility, which can affect caption placement and template suitability.

This means constraint resolution should not be limited to checking rules once at the beginning. When an upstream decision changes, affected downstream checks may need to be recalculated.

I recommend investigating constraint propagation and dependency-aware solving as core capabilities, rather than relying exclusively on sequential validation.

## 5\. Worked Activative example - an admissible evidence-reveal sequence
[![Potter at work.](https://images.openai.com/static-rsc-4/Sww0_Tu2xE7zFyoM4yz1fb_wYEnJUwyEwUhnJcXAfRebR6fOVLMp3TnqZOLM06PJBCdUFn_mVNBTwQswfv7AjcrBXW8MHK6kdAPxQhvllli72LgqD_tWh3I1_h1Iv0LqCi85kgZBJ31yPFmjW64_2QfXyulvBrF6GjNjilUVyQCwQ1Whf7a6V5HKw57VPjzg?purpose=fullsize)](https://media.gettyimages.com/id/167684882/photo/potter-at-work.jpg?b=1&s=612x612&w=0&k=20&c=vHm3drZpdivpfEVeUbT07uw4h-bl-dtB_j2rxCmgvMU=)

[![Tekara Studio | Direct Sourcing Gateway for Bali Furniture](https://images.openai.com/static-rsc-4/KHZzryBItVCqQHu5woohsdfP0h0fVIhWomowAJcJZa_2mx310hf5WicsCuTylBoN-gUJddwjNEJqlng_-uK_zuOJ3kBhEhIl5IY0GMsCBS2Iv5f0um-nIeqqYu8pPRQg-qr3NIBMnBX_GLHt6x1z6znB8aNu3Yrgf99je2MLllZGy-Ys1jEYx2ijLSzYrTfJ?purpose=fullsize)](https://tekarastudio.com/)

[![Plantain Fibre Aqillu Basket | Handmade Colombia — Casa Bonita – Casa Bonita Lifestyle](https://images.openai.com/static-rsc-4/N3_Hpo2GXMvYGBt6c-tMf_U63AbwZrPlYQt-uekFQmaUYbrBUNyDliSRt7EGNo34VnrORmH0hx6u2wKrlL94pPGda64_7gMwQ-2VzoL_3yOMRj4qSR18THllojMNd6JDvcbbldWRcZOpCUDAAownoWvIeB0Y_qzjmiEVV6WfBOYQjc6vRiAC0K7u8GCgj7pF?purpose=fullsize)](https://casabonita.com.au/products/basket-calceta-de-platano)

[![How a US fashion designer teamed up with Chinese ethnic minorities to recreate their traditional clothing | South China Morning Post](https://images.openai.com/static-rsc-4/dzEhStMXaEOcr53BGOKQ7qOh4UG0zdxqbIGPwaPkm-cRUVPWPYcQJCPr77A5Zy_Zm8J0YvOXMxpwMVKL0zJNuZiqWI9bZpgrfY9CzBr-BKxD9a6R_IGMXCEIeSMhz5_zLzNPfEv4TC3yAIXJWht4WhsEicZgdHilP14PDOMUjIXCqy519E0K638IBxo2nJz8?purpose=fullsize)](https://www.scmp.com/magazines/post-magazine/long-reads/article/3247293/how-us-fashion-designer-teamed-chinese-ethnic-minorities-recreate-their-traditional-clothing)

[![Guida al cuoio fiorentino: artigiani e botteghe | Homelink De' Medici](https://images.openai.com/static-rsc-4/c1ao81sB5etSdgQq8rAdW9X7U-1bQrxcfQjK04UL5oeNZV8JpnwCi4VG65C2GndDPkIM_03_faXTzMpR1JkdSJBA96eZuU9D7ZN1OxmSlZYwq0SKkBvfrCmYuCiG3OVI_T3qR96DdQZXLPKP-5Al3X0_kT36ckYOXPwD9I-3L2ASwKfjloKHTFiEztqGke4_?purpose=fullsize)](https://homelink-demedici.eu/guida-al-territorio/firenze-cuoio-artigianato-guida)

[![Nokosi Handwoven Mendong Grass Basket – KULALA Living](https://images.openai.com/static-rsc-4/Gt1eu4jZonkxg44sFrKowe4iK4NRUWXdqcQC_3hdl-X6v19lAWVIWmX2hObo9M5cgy3aAUIaezcueEzTkdtk1p2Ac9xAoWvmatp3WmIJ9JsHh1IqRmiLw_BID1WS7oafNlDtMlYdb3DVjb2u_fP7Z16u4VlfY0RhhboOxKS1r1YlSYaeh30RO5JOiqo1lL15?purpose=fullsize)](https://www.kulalaliving.com.au/products/nokosi-handwoven-mendong-grass-basket)

[![Tomás Alía talks about the España Artesana platform | Salone del Mobile](https://images.openai.com/static-rsc-4/FcGmkhlS3o5eA8oSwi6776kjwbwkNkT0CKRktXyGhbp_z8D8upq7h1aX_7HfkKeICiD3dZh_RF_iZNvANhi8290WtFyJNfKzwye0GkNV4aUtdhecf_ggXhEv5Wo7YFKn4WptRB6vjbz4A5ZI5OqBQkgAhnM2R0vPnh6OqnCf9yTj_KQh1ZzssTwuhJ0fKqMf?purpose=fullsize)](https://www.salonemilano.it/en/articles/tomas-alia-talks-about-espana-artesana-platform)

[![Come to discover our headquarters | SICIS](https://images.openai.com/static-rsc-4/aIoz4fudqDqNgh8RQXUOnIFfiRLLJXme9agFITBQg3yi_kMh41IjhdXJCojjiLPZjn5hFaJTfMWaj_LaEjPWOnymSKTlzjNj9rVFCKbzbU84Bx8eDZLp9wxqDeaggMNsOEmZECtSboF4NoKTp-aPOgcKJXaZJ2KEzyTsWpMC5sehkU7mNBSGThA65jw5zzYd?purpose=fullsize)](https://www.sicis.com/GR/en/sicis-village)

[![Top 5 Benefits of Choosing Handmade Woven Products](https://images.openai.com/static-rsc-4/BCYCOXt9-iRR6oopl3u-YXJnpuCPRQBehVVm0IAjKAPDT4RFzdWKWFprDAODAT-vPkNAJib2vTiLSMfc5YU9zbRkGZeHwTG7Mt2aeLj8oFguRWZnFktGnlWzz0GVri-U6IgAYswPQ6A8xY8BkRT_Ist1vaAoN7U-NVKHbIBB2eb2qQKrf2iLs1JiZg-DAej-?purpose=fullsize)](https://www.eastandmarket.com/post/top-5-benefits-of-choosing-handmade-woven-products)

[![Moynat s travelling boutique begins world tour at Galeries Lafayette, Paris | Wallpaper*](https://images.openai.com/static-rsc-4/Gh-PmZlp82evkF2hBu5a88eeLtdKv_THSGc9BgL0c_FsrcB-kuU4_sO5xUEzwOcLUNWzeCQa5Cn-4qJnm3x7mC6dsLnmOGJdhADcuEyYP59wLgovtP-KWD5FgZnFh-rr_nOeAyFpgIk4fALskBYqxZEZB6buSWIR3ImSZ04tYEnWlzzoH1coYjS8iMWOaVTc?purpose=fullsize)](https://www.wallpaper.com/fashion/moynats-travelling-boutique-begins-world-tour-at-galeries-lafayette-paris)

Suppose a business wants to demonstrate how a product is made.

The system has several possible shots and creative treatments.

| Requirement | Type | Resolution |
|--------|--------|--------|
| Claim must be supported by source footage | Hard constraint | Verify evidence |
| Usage permission must be valid | Hard constraint | Verify authorization |
| Evidence lineage must survive editing | Invariant | Preserve references through transformations |
| Caption must not obscure the process | Compatibility condition | Check against composition |
| Total sequence must fit 20 seconds | Global constraint | Evaluate complete sequence |
| Prefer restrained movement | Soft preference | Assess through preference model |
| Avoid repetitive imagery | Preference or policy condition, depending on governance | Evaluate sequence diversity |
| Exceptional use of an alternative shot | Authorized exception | Record approval and scope |

The distinction is important because these requirements have different resolutions.

A sequence can be visually excellent and still be rejected because the source does not substantiate its claim. A shot may satisfy evidence requirements but be excluded because it cannot accommodate the required caption. A slightly less preferred treatment may be selected because it is the only one that satisfies all mandatory requirements.

## 6\. Coding illustration - feasibility before preference scoring

The following example illustrates the distinction between admissibility and desirability. It is not an approved project schema.

```python
from dataclasses import dataclass
from typing import Callable, Sequence

@dataclass(frozen=True)
class Constraint:
    name: str
    check: Callable[[dict], bool]

def resolve_candidate(
    candidate: dict,
    constraints: Sequence[Constraint],
    preference_score: Callable[[dict], float],
) -> dict:
    violations = [
        rule.name
        for rule in constraints
        if not rule.check(candidate)
    ]

    if violations:
        return {
            "status": "INELIGIBLE",
            "violations": violations,
            "preference_score": None,
        }

    return {
        "status": "ELIGIBLE",
        "violations": [],
        "preference_score": preference_score(candidate),
    }
```

The implementation deliberately does not convert violations into negative weights.

A complete implementation would also distinguish constraint evaluation scope, provenance, validity, exception handling and global configuration checks.

## 7\. What the new architecture should support

I recommend developing six capabilities\:

1. **Typed constraint definitions\:** explicit scope, condition, evaluation method, authority and validity.
2. **Invariant preservation\:** checks at relevant transformation and execution boundaries.
3. **Compatibility modelling\:** pairwise, conditional and global compatibility.
4. **Dependency-aware resolution\:** propagate changes through connected requirements and components.
5. **Infeasibility diagnosis\:** explain which constraints conflict and why no solution exists.
6. **Governed exceptions\:** support approved departures without silently altering the original rule.

One further capability is particularly important: **constraint provenance**\. The system should be able to explain not only that a candidate was rejected, but which authority established the requirement, what evidence demonstrated the violation and which version of the rule was applied.

## 8\. Existing architecture to examine

The reference archive gives us useful starting points\:

| Existing source | What it contributes |
|--------|--------|
| `STRATEGIC_DIRECTION_JIT_CAPSULE_COMPILER.md` | Hard negatives, measurement profiles, decision policies, tolerance classes and preference inheritance. |
| `V3_JIT_Skill_Compiler_and_Execution_Capsule_Architecture.md` | Hard constraints, soft preferences, adaptive decisions and bounded execution. |
| `V2_Activative_Domain_Contracts_and_State_Machines.md` | State transitions, domain contracts, authority and invariant-oriented governance. |
| `M0127_ACTIVATIVE_INTELLIGENCE_AND_DECISION_PROGRAM_RUNTIME.md` | Evidence requirements, eligibility, precedence, bounded results and abstention. |
| `V2_Matrix_of_Edging.md` | Non-compensatory grounding requirements within a domain-specific evaluation model. |
| `scene_intelligence/CMF_Master_Scene_Intelligence.md` | Scene dependencies and validation mechanisms. |

These are useful prior implementations to evaluate. We should not assume their constraint model is complete simply because it already exists. In particular, compatibility across complete scene configurations and systematic infeasibility diagnosis deserve explicit investigation.

## 9\. Chapter 12 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **PLANNER** | Defines constraint structure, dependency relationships and resolution logic. |
| **MAPPER** | Maps existing rules, invariants, hard negatives and compatibility requirements. |
| **CLASSIFIER** | Distinguishes mandatory conditions, preferences, invariants and exceptions. |
| **EXECUTOR** | Tests candidate feasibility and dependency propagation. |
| **AUDITOR** | Checks rule authority, scope, provenance and exception permissions. |
| **VERIFIER** | Tests infeasible cases, compatibility failures and invariant preservation. |
| **HUMAN\_COMMANDER** | Approves the conceptual boundaries and changes to governed requirements. |

---

## What Chapter 12 establishes for Chapter 13

**Chapter 13 - Candidate Generation, Retrieval &amp; Creative Search**

We have now established what a candidate must satisfy before it can become a viable decision alternative.

Part IV now begins: Decision &amp; Runtime.

Chapter 13 should investigate how the system discovers and creates the alternatives that enter the decision process.

I recommend exploring\:

1. Candidate generation from structured knowledge, taxonomies and semantic retrieval.
2. Embedding-based retrieval versus deterministic category and rule-based retrieval.
3. Creative recombination and controlled variation.
4. Candidate diversification and avoidance of repetitive solutions.
5. Retrieval under constraints and contextual requirements.
6. Candidate provenance and evidence traceability.
7. Search-space expansion, pruning and adaptive candidate generation.
8. The separation between discovering possibilities and authorizing their use.

The central principle for Chapter 13 should be\:

**The system must be capable of discovering alternatives beyond those it has already seen, while ensuring that every proposed alternative can be traced, assessed and checked against the requirements of the decision.**
