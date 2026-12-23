---
title: "Research Findings and Design Decisions for the Editing POD"
version: "0.1.0"
status: "DESK_RESEARCH_SYNTHESIS"
research_date: "2026-12-09"
---

# Research Findings and Design Decisions for the Editing POD

**Scan headline:** Borrow the principle. Test the implementation.

**Main message:** Five disciplines offer complementary design tools: event sourcing makes actions traceable; control theory makes outcomes observable and correctable; organizational design separates roles and authority; cybernetics explains the need for sufficient response variety; evolutionary systems provide a model for controlled configuration improvement. These ideas inform the POD, but none proves that the proposed editing workflow will perform well without experiments.

## 1. Executive synthesis

| Discipline | Borrow | Do not blindly copy | POD decision |
|---|---|---|---|
| Event sourcing | Append-only action history, event identity, projections, replay where needed | Full event-store infrastructure for every small project | Start with JSONL/structured append-only events and derived ledgers |
| Control theory | Setpoint, state observation, feedback, error signal, stability and stop conditions | Unbounded feedback loops or score-chasing | Use explicit quality targets, measurement and bounded correction cycles |
| Organizational design | Roles, decision rights, separation of duties and escalation | Corporate hierarchy for its own sake | Define narrow agent contracts and a human owner for consequential decisions |
| Cybernetics | Requisite variety, system monitoring and regulation | Assume more agents automatically mean more capability | Preserve useful diversity while sharing a common ontology and guardrails |
| Evolutionary systems | Versioned variation, evaluation, selection, retention and rollback | Live self-modification or optimizing only one score | Evaluate candidate configurations offline on holdout tasks before promotion |

## 2. Event sourcing and accounting

Microsoft's Event Sourcing pattern describes storing a sequence of actions in an append-only store and deriving current state or read-optimized views from that history. It also explicitly warns that event sourcing introduces costs around concurrency, schema evolution, querying and migration; most parts of many systems do not need the full pattern.

**Design decision:** the POD will begin with an append-only structured event log. Operational, epistemic and preference ledgers are projections of that history. Use full event sourcing only if the required audit/replay benefits justify the infrastructure.

**Editing application:** preserve each `PatchProposed`, `PatchApproved`, `PatchApplied`, `PatchRejected`, `VerificationCompleted` and `LineageReconciled` event. A correction is another event, not an overwrite of the original decision.

Source: [Microsoft Azure Architecture Center — Event Sourcing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing).

## 3. Control theory and feedback

A feedback-control model separates a target or setpoint, the process being controlled, observations of the process output, a controller that compares the output with the target, and an action path. Feedback can improve tracking and disturbance handling, but poorly designed feedback can add cost or even destabilize a system.

**Design decision:** define measurable acceptance criteria before execution; measure after each patch batch; apply bounded corrections; stop on instability, repeated reversals or diminishing improvement.

**Editing application:** the acceptance criteria are the setpoints; the editing workflow is the process; scripts and independent reviewers are measurement channels; the orchestrator is the controller; and the patch executor is an action mechanism. A repeated edit/re-edit cycle is a possible control instability, not proof of carefulness.

Do not make quality a single scalar. Different measures can conflict, and a hard constraint such as “no unauthorized change” must not be offset by a better style score.

Sources: [Toronto Metropolitan University, Introduction to Control Systems](https://pressbooks.library.torontomu.ca/controlsystems/); [Cornell, Principles of Control Design](https://rpal.cs.cornell.edu/foundations/control.pdf).

## 4. Organizational design and human automation

Parasuraman, Sheridan and Wickens model automation across four functions: information acquisition, information analysis, decision/action selection and action implementation. They also emphasize that automation changes human work and can impose new coordination demands.

**Design decision:** do not model “human in the loop” as one yes/no toggle only. Test the two proposed gates, but also record which function the human performs: scope-setting, interpretation, decision approval, or implementation authorization.

**Editing application:** agents may acquire and analyze; humans retain authority over meaning, obligations and high-consequence changes. Low-risk style fixes may be automated only when explicitly permitted and reversible.

Source: [Parasuraman et al. (2000)](https://doi.org/10.1109/3468.844354).

### Organizational design: borrow alignment, not hierarchy

Jay Galbraith’s Star Model treats organizational design as a set of aligned choices across strategy, structure, processes, rewards and people. This is useful because simply naming agent roles does not create an effective organization: the task objective, decision rights, information flow, evaluation signals and capabilities must fit together.

**POD translation:**

- Strategy → task objective, scope and non-goals.
- Structure → agent roles, specialization, ownership and authority.
- Processes → handoffs, escalation, review and information flow.
- Rewards → explicit performance measures and configuration-selection criteria. For AI agents, do not interpret this as an instruction to maximize one hidden reward; use a multi-dimensional scorecard and hard constraints.
- People → agent/model/tool capabilities and the human skills needed for ambiguous or high-consequence decisions.

**Design decision:** define role, workflow, capability and measurement together. Do not design an agent org chart separately from its handoffs and evaluation rules.

Source: [Jay Galbraith, Star Model](https://jaygalbraith.com/services/star-model/).

## 5. Cybernetics and requisite variety

Ashby's cybernetics treats regulation as a problem of managing disturbances and emphasizes that effective regulation requires sufficient variety in the regulator and the communication channel.

**Design decision:** preserve multiple specialist perspectives when they add distinct detection capability, but keep a shared ontology, task contract and action policy so agents remain interoperable.

**Editing application:** a rule-scan auditor and a contextual auditor may find different classes of problem. Their disagreement is useful only when tied to evidence and checked against independent annotations. More agents are not automatically better; homogeneous agent populations can share correlated blind spots, while excessive variety can create coordination noise.

Source: [Ashby, An Introduction to Cybernetics (1956)](https://ashby.info/Ashby-Introduction-to-Cybernetics.pdf).

## 6. Evolutionary systems and calibration

Evolutionary methods suggest generating variants, evaluating them, selecting configurations that meet a fitness criterion, preserving useful diversity and testing new variants.

**Design decision:** use this as an offline configuration-management process, not as permission for agents to rewrite their active prompts or policies during a task.

**Editing application:** create candidate prompt, rubric, slicing or role variants. Compare them with a frozen baseline on holdout documents. Evaluate multi-objective performance: quality, preservation, cost, reliability and diversity. Keep rollback and configuration lineage.

## 7. Experimental design and BIBD

NIST/SEMATECH describes a family of designs, including randomized blocks and factorial designs. These approaches help account for document heterogeneity and reveal interactions between factors.

A Balanced Incomplete Block Design is useful when not every treatment can appear in every block but balanced pairwise co-occurrence is required. Its parameters must satisfy the incidence relationships; it is not a generic synonym for fair workload distribution.

**Design decision:** use a blocked 2×2 factorial for the two human gates. Consider BIBD only for later allocation of multiple audit/slicing treatments when a complete-block design is infeasible and pairwise balance is the actual objective.

Sources: [NIST/SEMATECH experimental design handbook](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3.htm); Montgomery, *Design and Analysis of Experiments*, 8th ed., chapter on balanced incomplete block designs.

## 8. Provenance and lineage

W3C PROV uses three foundational concepts: Entity, Activity and Agent. It connects entities to activities that generated or used them and agents responsible for those activities.

**Design decision:** model documents/blocks/patches as entities, mapping/audit/edit/verify as activities, and agents/humans as responsible actors. A Markdown/YAML implementation is acceptable; RDF is not required.

Source: [W3C PROV-O](https://www.w3.org/TR/prov-o/).

## 9. LLM judges and multi-agent evaluation

Research on LLM-as-a-judge reports position bias and other systematic evaluation effects. A 2025 ACL anthology paper studies position bias in pairwise and listwise judge settings. This supports randomized candidate ordering and explicit judge checks.

**Design decision:** never use agent consensus or a single LLM judge as ground truth. Use blinded human annotations, adjudication for disagreements and deterministic checks where possible. If an LLM judge is used for triage, validate it against human labels and audit position/order effects.

Sources: [Shi et al. (2025), Judging the Judges](https://aclanthology.org/2025.ijcnlp-long.18/); [Hasan et al. (2025), testing practices in agent frameworks](https://arxiv.org/abs/2509.19185) (preprint).

## 10. Communication research applied to the supplied Chapter 2

The Microsoft Canada 2015 report displays the famous 12/8/9-second comparison and attributes it to Statistic Brain. Its own described research includes a Canadian online survey and EEG study. Bradbury's 2016 article reviews the popular eight-second claim and cautions against treating it as a universal scientific attention limit.

**Design decision:** treat “eight seconds” as a metaphor or design prompt, not as a universal empirical measurement. Keep the chapter's central practical point—lead with purpose and make the opening easy to scan—without asserting that all people have a fixed eight-second attention span.

Sources: [Microsoft Canada, Attention Spans (2015)](https://a.storyblok.com/f/126516/x/8345fa94c4/microsoft-attention-spans-research-report.pdf); [Bradbury (2016)](https://doi.org/10.1152/advan.00109.2016).

## 11. Architecture decisions

1. One canonical event history; multiple ledger views.
2. Stable block identities and explicit lineage.
3. Shared ontology and taxonomy, but distinct topology, finding type, content type and action type.
4. Specialist agent roles with independent outputs and explicit permissions.
5. Two experimental human gates, plus recording of human function and authority.
6. Independent verification and deterministic script checks.
7. Multi-dimensional scoring; no total score may override hard constraints.
8. Controlled preference profiles, versioned per run.
9. Offline learning and candidate configuration promotion.
10. Reusable architecture is a hypothesis until tested on separate task families.

## 12. Limits of this research activity

This is a targeted literature review and architecture synthesis, plus a read-only audit of the supplied Chapter 2. It is not a systematic review of every relevant discipline, and it does not include a live experimental comparison of agent configurations. All empirical claims about the proposed POD remain open until the protocol is run.
