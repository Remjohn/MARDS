# Chapter 11 - Preference Profiles, Value Functions & Contextual Weights

*Translating what a subject values into a multidimensional mathematical representation.*

## 1. A preference profile is more than a vector

A preference profile represents what a subject values across a defined set of dimensions and circumstances. It may contain preferred directions, relative priorities, acceptable ranges, thresholds, indifference regions, conditional preferences and trade-offs.

A vector can represent part of this information, but cannot necessarily express the whole profile. A business may prefer natural lighting, tolerate moderate motion, strongly favor authentic process footage and reject visual treatments that obscure important evidence. These are different preference structures, not simply four numerical weights.

A profile must also preserve the subject, scope, context, evidence status and validity established in the preceding chapters. An inferred preference profile should remain distinguishable from an explicitly approved one.

## 2. Value functions translate properties into preference

A value function describes how a subject values different levels of a particular property. It transforms a criterion's raw measurement into a preference-relevant value.

For example, increasing visual clarity may improve a scene's suitability until an acceptable level is reached. Beyond that point, additional clarity may add little value. Conversely, increasing visual intensity may initially be desirable but eventually become distracting.

A value function can therefore be linear, nonlinear, threshold-based, piecewise or context-dependent. It must reflect the subject's actual preference structure rather than an arbitrary normalization convention.

A normalized value between zero and one can be convenient, but does not automatically represent probability, percentage satisfaction or universal quality. Its meaning must be declared.

## 3. Preference weights represent trade-offs

Weights can combine multiple value functions when the decision model supports an additive structure. In that setting, a weight represents the relative trade-off assigned to a change in one criterion's value compared with changes in others.

This is more specific than saying that a dimension is important. The meaning of a weight depends on the value functions and ranges to which it applies. Changing those ranges can change the implied trade-offs even when the numerical weights remain unchanged.

Weights must therefore be associated with a defined subject, context, objective, criterion set and model version. They should not be transferred indiscriminately between businesses, formats or decision types.

## 4. Preference strength, importance and confidence are different

A subject may strongly prefer a certain treatment, but the system may have weak evidence that the preference applies in the current context. Conversely, a model may have strong evidence about a subject's preference without that preference being especially strong.

The architecture must distinguish preference strength from confidence in the assessment. It must also distinguish importance, which describes the significance of an objective or criterion, from a numerical weight representing a trade-off in a particular model.

Measurement reliability is different again. A highly valued criterion can be assessed using unreliable evidence, and a reliable measurement can concern a relatively unimportant criterion.

Combining these concepts into one number would conceal rather than solve the underlying problem.

## 5. Context changes the preference function

Preferences can change with the objective, audience, format, locality, project and available alternatives. A business may prefer restrained expression for a documentary but accept energetic expression for a launch video.

Consequently, a preference profile should support conditional value functions and context-dependent weights. It should also allow different preference profiles to coexist for the same subject without creating the false impression that one is globally authoritative.

When the relevant context cannot be resolved, the system should not silently select whichever profile produces the highest score. It should request clarification, apply a properly authorized default or abstain.

## 6. Not every preference can be represented by compensation

Additive value models allow one criterion's strength to compensate for another criterion's weakness. This is appropriate for some flexible trade-offs, but not every preference works this way.

Some preferences express acceptable ranges, veto conditions, thresholds or strict priorities. Others represent indifference between alternatives. These structures require more than a weighted sum.

A preference profile should therefore preserve the type of preference being expressed. Mandatory constraints must remain separate from value functions, while soft preferences can be compared through suitable mathematical models.

## 7. Collective preferences require additional care

A business, team or audience may contain multiple perspectives. Averaging individual preference vectors can conceal disagreement, minority interests and differences in authority.

Collective preference models may need distributions, segments, negotiated objectives or explicit aggregation policies. The aggregation method must be declared rather than assumed. An inferred audience preference must not become an organizational instruction simply because it has a high estimated average value.

## 8. Activative application and architectural conclusion

For a local-business video, the business may value authentic process representation, restrained expression and clear product visibility. Those values may interact differently across documentary, promotional and introductory formats.

The system should build context-specific value functions and preference assessments while preserving their sources and uncertainty. It may then compare candidate treatments without confusing a high preference value with evidence validity or execution permission.

The future architecture should support multidimensional preference profiles, nonlinear value functions, conditional priorities, contextual trade-offs and explicit uncertainty. Weighted addition remains useful where its assumptions hold, but it should be one decision mechanism among several.

The objective is to represent what a subject values faithfully enough that mathematical optimization serves the preference model rather than silently redefining it.

Core chapter: approximately 660 words. The following mathematical and implementation illustrations are supplementary.

## 1\. The anatomy of a preference profile

I recommend thinking of a preference profile as a structured collection of related information, not one flat vector.

## Conceptual preference profile

**Subject and scope**

Whose preference? Which business, project, format, objective or scene?

**Preference dimensions**

What properties matter?

**Value functions**

How are different property levels valued?

**Weights and priorities**

Which trade-offs apply?

**Acceptability**

Which conditions are preferred, tolerated or rejected?

**Contextual conditions**

When do preferences change?

**Evidence and uncertainty**

How well is the profile established?

**Resolved preference model**

The applicable interpretation for a particular decision context, under declared resolution rules.

This structure is a conceptual proposal. It does not imply that every element needs a separate database object or registry.

## 2\. Mathematical illustration - value functions before weights

Let $x$ be a candidate and $Q$ a resolved decision context.

For subject $s$, define a value function for criterion $i$\:

$$
v_{s,i}(x\mid Q)=f_{s,i}(m_i(x),Q)
$$

Here, $m_i(x)$ is the relevant measured or assessed property, while $f_{s,i}$ transforms it into a preference-relevant value.

For example, consider visual intensity. A subject may prefer a moderate level rather than the maximum possible level.

The profile may then use an additive model\:

$$
U_s(x\mid Q)=
\sum_{i=1}^{n}w_{s,i}(Q)v_{s,i}(x\mid Q)
$$

With\:

$$
w_{s,i}(Q)\geq0,\qquad
\sum_iw_{s,i}(Q)=1
$$

These weight conditions apply to this particular normalized additive model, not to all possible preference representations.

**An important mathematical qualification\:** the additive model requires appropriate independence assumptions between preferences for the different criteria. If those assumptions do not hold, interactions or a different value model may be required.

## 3\. Why weights depend on value ranges

Suppose a business considers both evidence clarity and visual elegance.

If evidence clarity improves from poor to acceptable, that change may be much more valuable than an improvement from already-good to excellent. A linear scale would not capture this unless its value function or criterion range were designed accordingly.

The importance of a weight is therefore inseparable from the change represented by its criterion's value function.

In multi-attribute value theory, a useful way to elicit weights is through *swing weighting*\: ask how valuable it would be to move each criterion from its defined worst level to its best level, relative to the corresponding changes in other criteria.

This is more meaningful than asking someone to assign an importance score to each dimension without defining the ranges.

## 4\. Four distinct concepts that must remain separate

| Concept | Question it answers |
|--------|--------|
| Preference value | How much does the subject favor this condition? |
| Weight | What trade-off does this criterion have in this model? |
| Confidence | How strongly is the preference assessment supported? |
| Importance | How significant is this criterion or objective to the broader purpose? |

Consider a business that strongly prefers natural lighting.

The system may have high confidence in this preference because it was explicitly approved. That does not automatically mean natural lighting should receive the highest weight in every scene decision.

For an evidence-reveal scene, source visibility might matter more. In a brand-introduction sequence, lighting character might matter more.

The context changes the trade-off, not necessarily the underlying preference.

## 5\. Preference profiles can contain more than smooth curves

Not every preference is a simple monotonic or smooth value function.

I recommend supporting several mathematical shapes\:

**A. Increasing preference**

More of a property is preferred, within the defined range.

---

**B. Preferred range**

A middle range is preferred; both extremes are less desirable.

---

**C. Threshold with saturation**

The property has to reach an acceptable level; further improvement adds little.

These are preference functions, not mandatory constraints. A minimum acceptable evidence-fidelity threshold, for example, belongs in the eligibility and constraint architecture developed in Chapter 12.

## 6\. Contextual weighting - one subject, different decisions

Consider a local craft business.

[![Why Environmental Portraiture Matters for Brand Storytelling](https://images.openai.com/static-rsc-4/ofAHYbvyaUKAEc26eF71hXjCFBsM4ADUreMRAdzmPRE7bVZs6Oym-3m61X8RJwtlw3nlpVkXisH5MfKOyj3OMoJnce8IWGRkNPXolzc0QKhOdExz7hyE_8V3E74qhiTAiXfjKvgSksuwM9xv2LIunp1AwES163_CTKUl5ROdjaFx4j6lugwhaO3gONH8khcy?purpose=fullsize)](https://www.fredsalinas.com/post/why-environmental-portraiture-matters-for-brand-storytelling)

[![Merci Global](https://images.openai.com/static-rsc-4/FL_LkzfWzFKd9Z9QnkSQf-Ke3UTuwYZLEbgRRcpH1qzFmLMJBgWBvWMiA4ckMQRuoWserLZUp4rkIWkEe_g_xFckkWgFaMQXR1S8yN8R7lxilXhnLrIYrYgpgpB2aOie_5M4nz-mGlKUsD-GL4cxZEq0v2Tdw_FKcZ-W1YCinOVirTt-yZFMwRlAhGp0j8S4?purpose=fullsize)](https://www.merciglobal.com/jewellery-manufacturing)

[![Luxury Handmade Skincare NZ | Artisan Soap & Body Care | Ma’s Goodies](https://images.openai.com/static-rsc-4/lHqnLkB3MDIvv360Zr79LHl0tSQV1ljQrZ_DX0pT22Jkb4OeGg6WMy9dCAYCHB-judi3njbh_SqXP-zl6QbinB14TkQgtqLaaSsw6QHTS1hN8rrCCTw_tRMHEncfCOH9IsSnP2YnsfbyTxNfzwGqpxPXYVMocHniJ0iXWtZDFByQrSsTnuMogCQn57mvIbQL?purpose=fullsize)](https://www.masgoodies.co.nz/)

[![Carpenter at work in his workshop](https://images.openai.com/static-rsc-4/2Efd8AcFRCA-BK4xMXdYeXyn0epjGn_e1WPY084vEPEnXfJGLadu0OvWkK5lDplNMQAJLNZxMSR6sBJnO2UL162bvfB7axgKSRDA5LZs_D8y3Enic1A2YX0AmS3CzM5LFlUo-JkU72JHHi0SEj8SKViyF-TltYFdlMyky6nUEW_d6n9Vs7pYe2_uP9mwqb6c?purpose=fullsize)](https://media.gettyimages.com/id/945159788/photo/carpenter-at-work-in-his-workshop.jpg?b=1&s=612x612&w=0&k=20&c=NKEww44cIZnt7n-DjE6WQPBoy4o9PQoVPBoqh0Su0uI=)

[![8 Italian Belt Makers Beyond Gucci & Ferragamo](https://images.openai.com/static-rsc-4/L0IulNj5qkZ0Q6h9H8GCbVSRQ5e04qEVefzXo1l98nzikcWMyZeBl3j8A6oyd_DAyI0R5t3-d-mkdJqYrjDqeESgDyENOlaRLqD-ItJUAiio_VJpLP_coOZLBr7X2JvsQMG2vVmH2SbDo4rggNWApkzTgi0YEQs-DjTfM2UprCKY_rIxRJsvzHgfPj4fswmw?purpose=fullsize)](https://www.beltley.com/blogs/blog/heritage-italian-belt-makers-beyond-gucci-ferragamo)

[![Lavender and Frankincense Handmade Soap Bar | Felt](https://images.openai.com/static-rsc-4/AGvFxCDtXSj3aQ07pvYiON9a6gyETDu8O700-8c_K1cvW4589mDFYYbFraornp9wKEvXO_dA49TAv98FjShQVkriekO1tLDiaggPy1uNGMaf1jzuiB6XIacL5I7rT582_0R4sL5tZFsfLZN8fEMzCdcBXvq4oIsCwWKjFw4HOHjlCVrJ0uHq3qSPPTmbEiuT?purpose=fullsize)](https://felt.co.nz/listing/574160/Lavender-and-Frankincense-Handmade-Soap-Bar)

[![About Us  – Loomkaari Studio](https://images.openai.com/static-rsc-4/wxs498_8kVGzkKy9-o5NX99LTKIFKQE9Mlmd3l_v8n7F8qr9Z8liZ58FhbaiqB5SheYTrW7Jh596bcYAfK-y_OUf0spzQV8DBL3NKHN4agBwWPbqQcPFZcCEjjTpJtBZVbJnzJ38JmVtwgRAKhBt97xGmDcrbQvnA8H6aXB4faOl9srFeJu7uK8rNN7MznIV?purpose=fullsize)](https://loomkaari.com/pages/about-us)

[![Старите занаяти се завръщат под нова форма - Новини СЕГА](https://images.openai.com/static-rsc-4/liqW1VzsDxh3d87-7Zz0GQZvsmvLvH3xVrQNAAZExDAehvulbjTWCtBpyO7sufsb557An1bnAATNNOwigWBq7QD97Q0O-JSBJ5djxc1vCzMVnSyFvImTsjEj_xmcI5FXsEw1lvoh-PkLMxCAs65fbFM32G92LHRVOFgHwW-pSaHtKQnw9Axu8O4vWV2ENMVu?purpose=fullsize)](https://www.segabg.com/category-weekend/starite-zanayati-se-zavrushtat-pod-nova-forma)

[![The Art of Hammering: Witnessing the Creation of a Fine Gold Ring](https://images.openai.com/static-rsc-4/ziuDsnklW1riTo1YQ0wEnMyIic0ROR8j7BtE4fSI8kxxv0MQ5gbf5Jvhcm7fYkfqbUl8Os6EupKDUuYyZsGpoBT4RQUDb-QbWw7DtUzAGhZlBLuiIt1xzQ_niO3R8rNeI-f-Au6fwfslMPKZlAwDFg_d9HtZZbkigHmHiIByapn_xwzK2wihB6Ud3NihUJJn?purpose=fullsize)](https://www.veniceofeastgems.com/single-post/the-art-of-hammering-witnessing-the-creation-of-a-fine-gold-ring)

[![Cold pressed handmade soap](https://images.openai.com/static-rsc-4/68bn8P1mGn9y92JrSaxb0a4BDHNYTlV6RWhTo0FB27NxSGWSUR0eGWx55VzI7R4SEt725Rra559_s-tqPZwK3bkfnODIksJOkIpPempw0z8dac5tuMMY2bYrQrIqMuz3mQ5XfrztMzqUkNDBtoVhc6JIFiTqZwmXP-IV9ZtpgqBtDwL_jxJzUUtMdzGGoqYs?purpose=fullsize)](https://media.gettyimages.com/id/542285834/photo/cold-pressed-handmade-soap.jpg?b=1&s=612x612&w=0&k=20&c=0jT97JRgCtdOSMAqSSiGVaiiEvMSef5bNgPA37vbMP0=)

[![Finn Beales Photographer - People and Portrait Photography — Finn Beales](https://images.openai.com/static-rsc-4/qYa-qw5G1q8_YAXsTw6qWpGospDquEtvYNVQJi51CHTF9AtPu-hfFLVkuzVX-IbvrggSCQ1waW-b8E5fO6q0dbbIOcKy60W3OTWCK_x26LFqRRKfsgUk_V8ns88rIEfMKaGIFR18-gCn6AfcLOmg3IA3KzMo6dOfAcNEZ81UT2nYYYm6-7eQXQV9PC9FF0MF?purpose=fullsize)](https://www.madebyfinn.com/portrait-photography)

[![Prirodna krema za ruke | Prirodna kozmetika Magnolia Alhemija](https://images.openai.com/static-rsc-4/1lzXp6yV-gZGZ1YerBlFuTSjbplt3CMrpnoZHUL7nzTklZNevdQkyvDDVMdxGDcBECaEPJJZBgucZk31k1yljWvjVYz-5Xfh6TXXKdca4xiw9ACOHp6th9KV055ROpGmx5-6ieBM_OdVZFxOQwu0m_MaFTyqSth7_f93Jf0YwHkq0SU5VJTXHvWymxu92NON?purpose=fullsize)](https://www.magnoliaalhemija.com/product/krema-za-ruke)

[![Ceramic artist shaping clay on a pottery wheel](https://images.openai.com/static-rsc-4/uekj12yrQUP6YqqKhKOMk0y-StStshRGOakukbCmCCtLVfN2Nu30sCKD06UR5hZI-3e_MkpKpWl2kdmsGDxQPJDlpiOVXOdr4HX8yNzoHBBq-uePEhIB_ZblpzCUt4qKsD6DXZhXwqsWrvfl6oeWahqvFRhuJLfWIYCp1GZmorsZ0VKKWIB3b8t06QVZM5nG?purpose=fullsize)](https://media.gettyimages.com/id/2252091061/photo/ceramic-artist-shaping-clay-on-a-pottery-wheel.jpg?b=1&s=612x612&w=0&k=20&c=vLZliTxAr_vF3PkWk8DaZ-134MnEWxxFlf7zu1YtFHo=)

The same business can legitimately have different preference configurations\:

| Dimension | Documentary | Product introduction |
|--------|--------|--------|
| Evidence and process clarity | High | Medium |
| Brand expression | High | High |
| Emotional intensity | Medium | High |
| Visual detail | High | High |
| Execution simplicity | Medium | Medium |

These labels are illustrative, not numerical weights.

The important principle is that the subject's preference identity can remain consistent while the applicable value functions and trade-offs change with the objective.

We should therefore avoid creating a single permanent business preference vector and reusing it for every decision.

## 7\. Coding illustration - separate value functions from weights

The following example illustrates one additive value model. It is not an approved project schema.

```python
from collections.abc import Callable, Mapping

def calculate_preference_value(
    measurements: Mapping[str, float],
    value_functions: Mapping[str, Callable[[float], float]],
    weights: Mapping[str, float],
) -> float:
    dimensions = set(weights)

    if dimensions != set(measurements):
        raise ValueError("Measurement dimensions must match weights")

    if dimensions != set(value_functions):
        raise ValueError("Value functions must match model dimensions")

    if any(w < 0 for w in weights.values()):
        raise ValueError("Weights must be non-negative")

    if abs(sum(weights.values()) - 1.0) > 1e-9:
        raise ValueError("Weights must sum to 1")

    values = {
        dimension: value_functions[dimension](measurements[dimension])
        for dimension in dimensions
    }

    return sum(
        weights[dimension] * values[dimension]
        for dimension in dimensions
    )

# Illustrative value functions.
value_functions = {
    "brand_fit": lambda x: max(0.0, min(1.0, x)),
    "visual_intensity": lambda x: max(
        0.0, 1.0 - abs(x - 0.5) * 2
    ),
}

weights = {
    "brand_fit": 0.7,
    "visual_intensity": 0.3,
}
```

The example keeps three operations separate\:

1. Transform raw criterion measurements into preference values.
2. Apply the contextual trade-off weights.
3. Calculate an aggregate value for the candidate.

In a full architecture, the profile would also retain its subject, evidence, uncertainty, applicable context and model version.

## 8\. Recommendations for the new architecture

I recommend prioritizing these capabilities\:

- **Multi-dimensional preference profiles\:** preserve the complete preference structure, not just weights.
- **Nonlinear value functions\:** support target ranges, diminishing returns, thresholds and asymmetric preferences.
- **Contextual value models\:** allow the same subject to value the same property differently under different objectives.
- **Explicit trade-off elicitation\:** use swing weighting and comparative assessment instead of arbitrary weight assignment.
- **Preference uncertainty\:** represent uncertain weights or value functions where the evidence justifies it.
- **Multi-subject preference models\:** preserve different subjects' value structures rather than averaging them by default.
- **Interaction support\:** allow criteria to interact where independent additive models cannot adequately represent the preference structure.

Existing preference vaults, CCV, the M0158 taste-capsule methodology and the V3 inheritance model offer useful test cases. They should be evaluated against these broader capabilities rather than treated as the final mathematical model.

## 9\. Chapter 11 responsibility assignments

| Role | Responsibility |
|--------|--------|
| **PLANNER** | Designs preference-profile structure and contextual value-model logic. |
| **MAPPER** | Maps existing preference representations, weights, vaults and value functions. |
| **CLASSIFIER** | Distinguishes preference values, weights, importance, uncertainty and acceptability. |
| **EXECUTOR** | Tests value functions, weighting models and contextual transformations. |
| **AUDITOR** | Checks subject, scope, authority and evidence lineage. |
| **VERIFIER** | Validates mathematical assumptions, trade-offs, sensitivity and edge cases. |
| **HUMAN\_COMMANDER** | Approves the preference-model principles and governance boundaries. |

---

## What Chapter 11 establishes for Chapter 12

**Chapter 12 - Constraints, Invariants, Compatibility &amp; Preference Boundaries**

Now we have developed how preferences can be represented and mathematically evaluated.

The next chapter must establish where preference stops being the deciding factor.

I recommend focusing on\:

1. Hard constraints versus soft preferences.
2. Mandatory invariants versus negotiable boundaries.
3. Acceptable ranges, thresholds and veto conditions.
4. Compatibility between candidates, contexts, assets and requirements.
5. Constraint dependencies and cascading infeasibility.
6. Preference exceptions, override authority and provenance.
7. Feasibility before scoring and optimization.

One particularly important principle should govern Chapter 12\:

**A system must distinguish what it would prefer from what it is allowed to choose.**

A candidate can have the highest preference value and still be inadmissible. Keeping those two questions separate is essential before we move into candidate generation, ranking and optimization in Part IV.
