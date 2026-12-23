---
title: "Chapter 10: Verification, Learning and Living Docs"
section_id: "ch-10-verification-learning-living-docs"
pillar: "Master Principles Manual - Chapter 10 (Dual-Bench Verification, Governed Evolution and Living Docs)"
layer: "Standards"
status: "DRAFT_READY_FOR_REVIEW"
voice_register: "TTT-07 Warrior / TTT-05 Truth-Teller"
---

# Chapter 10: Verification, Learning and Living Docs {#ch-10-verification-learning-living-docs}

:::context
Most systems do not die on launch day. They rot quietly six months later.

Enterprise core systems stay in production for **4 to 12 years** - long after the people who built them have forgotten why a schema rule, fee split, or refusal gate existed in the first place. IBM's Systems Sciences Institute proved that a defect caught during testing costs **15 times more** to fix than the exact same defect caught during design. Now add modern coding agents: Armin Ronacher's real-world telemetry shows P90 autonomous coding-agent runs jumping from **2.5 minutes** to **14+ minutes**, multiplying code output exponentially while human attention stays completely flat. Without hard brakes, that speed produces *Wildwuchs* - uncontrolled structural sprawl where code, docs, and business reality drift apart by one degree every week until, as Jim Rohn warns, you land millions of miles off target.

This capstone engineering chapter closes the compounding loop across Chapters 4 through 12. It locks down our **Dual-Bench Architecture** (**StoryBench** for human meaning paired with **DataBench** for operational data mechanics), adds spec-driven task boundaries and SRE reliability tiers (`SLA`/`SLO`/`SLI`), enforces honest four-state evidence and unblended behavioral evaluations backed by deterministic Replay Packets and statistical drift alarms, separates learning from authority inside our frozen-kernel evolution loop, anchors Phase 3 specialist fine-tuning in real VRAM, LoRA/QLoRA, DPO, and quantization math, and keeps living 4-layer documentation permanently synced with live code.
:::

**Scan Headline:** Pair Meaning With Mechanics, Verify Live Reality, and Never Confuse Learning With Authority.

**Main Message:** Fast agent output without verification only multiplies silent drift. Durable systems pair **StoryBench** (human intent and live UI proof) with **DataBench** (canonical data models and traceable logic) over ONE shared source of truth, lock bounded specs and tests BEFORE code, measure production reality with unblended evals and deterministic replays, separate learning from authority inside a frozen core, and garden living 4-layer docs with zero bloat.

---

## 10.1 The Dual-Bench Compiler: StoryBench, DataBench and Activation {#sec-10-1-dual-bench-compiler}

Why do coding agents routinely ship technically valid code that completely violates what you actually wanted?

Because teams hand agents 80-page prose documents on one end and accept happy-path demos on the other. Huge sprawling standards drown LLM context windows and defy human active recall under live pressure. Meanwhile, vague prompts hide dozens of unstated decisions: when you skip requirements and acceptance criteria, the agent fills every gap with silent assumptions that look plausible until the first real user hits an edge case. Pure unit tests check whether JSON parses without ever checking whether the screen or workflow keeps its human promise on Main Street.

We solve both failures with our **Dual-Bench Architecture**, anchored in one plain law:

> **StoryBench makes data meaningful. DataBench makes meaning operational. Activation applies verified understanding in the real world.**

These are NOT two separate products, duplicate wikis, or competing registries. They are two linked perspectives over **one shared canonical model** with identical IDs, definitions, provenance, and typed relationships:

:::evidence
| Perspective | StoryBench (Human Meaning & Proof) | DataBench (Operational Structure & Mechanics) |
| --- | --- | --- |
| **Primary Question** | What does this mean, and why does it matter? | How is this represented, processed, and made to work? |
| **Center of Gravity** | Context, intent, judgment, copy taste, human consequence | Entities, attributes, variables, conditions, state, dataflow |
| **Typical Starting Point** | A human promise, awkward failure moment, or investor/owner objection | A canonical data model, rule, variable, event, or workflow |
| **Main Interaction** | Explain, confront, audit live UI, challenge false proofs, defend | Inspect, trace values, change bounded inputs, test edge cases |
| **Evidence Emphasis** | Real UI screenshots, Copy Firewall diffs, field observations, human impact | Schemas, records, execution traces, state transitions, test receipts |
:::

### 1. One Canonical Model, Interactive-First Projections (Slides Are Derivatives)

Never hand-maintain five separate diagrams that drift out of sync the week someone renames a column. A single canonical model generates seven connected explanatory projections automatically:

* **Model View** (entities and constraints)
* **Dataflow View** (sources, transforms, routing)
* **Logic View** (variables, predicates, branches)
* **Semantic View** (domain meaning and exclusions)
* **Evidence View** (provenance and live gaps)
* **Learning View** (walkthroughs, experiments, recall)
* **Activation View** (the real-world outcome)

The primary workspace is **interactive-first** (`Read -> Explore -> Trace -> Experiment -> Test -> Recall`). Offline HTML slide decks (strictly 1 to 3 slides with `R`-key Spoken Recall Mode) and 3-to-5-minute NotebookLM audio briefings are **compiled derivatives** built strictly from canonical `sb.md` records - NEVER independently authored sources of truth.

That derivative rule comes with a throttle: compile slides and audio ONLY for benches actively used in investor, operator, or partner briefings. Everything else stays in the canonical `sb.md` plus its linked DataBench model, where it can never drift.

### 2. The Refined StoryBench Taxonomy and Collaborative Authoring Loop

Every StoryBench (`docs/story_benches/SB-S0X-C0Y-NNN_<slug>/sb.md`) sits inside a crisp git-native coordinate system: **9 Canonical Shelves -> 36 Sub-Clusters -> 7 Typed Templates** (`DOCTRINE`, `ECONOMICS`, `RITUAL`, `SURFACE`, `GAMEPLAY`, `ENGINE`, `GATE`) assembled from **8 Modular SB Blocs** (`BLK-01..08`). One StoryBench wraps 1 to 5 related code specs (`PLG-*`, `TS-CAE-*`, `ACH-*`, `CMP-*`) as verified **code anchors** rather than turning low-level plumbing 1-to-1 into isolated essays.

Crucially, StoryBench does NOT sit passively at the end of a pipeline as a decorative checkbox. It operates as a **closed-loop compiler wrapping the entire stack from both ends**:

* **Before Guardrails:** StoryBench unslops the vocabulary, business rules, and domain boundaries BEFORE schemas and linters harden them into code.
* **After Execution:** StoryBench audits the live screen and runtime behavior to catch deceptive "green checks" that pass structural validation while still shipping broken or synthetic slop.

To prevent AI-first ghostwriting, every StoryBench follows a fail-closed, evidence-first authoring sequence:

1. **Resolve Authority Top-Down:** `01_OPERATION_CAVALIER_ACTIVATION_MANUAL.md` (#1 business truth) -> `22_CAE_ARCHITECTURAL_REASSESSMENT.md` (#2 technical truth) -> subordinate domain standards (#3) -> live repository and runtime evidence (#4) -> exploratory drafts (#5, ADR backlog only).
2. **Agent Brings the Ground-Truth Packet (`Context, WHAT, WHY, HOW`):** The agent inspects real files, routes, schemas, tests, and live UI screenshots silently, then delivers a compact side-by-side comparison of **intended architecture vs. actual disk reality**.
3. **Human Drives the `SO WHAT` Through Four Truth Layers (One Question at a Time):** Using our `CURR-06` Grill-Me discipline, the agent confronts the Architect one sharp, evidence-backed question at a time across four layers: (1) *Implementation Truth* (`P0_UNSLOP_FIX` vs. `POST_LAUNCH_VAULT`), (2) *Surface & Copy Taste* (`KILL THIS SLOP -> SHIP THIS LINE`), (3) *Intelligence & False-Proof Truth*, and (4) *Strategic Consequence*.
4. **Human-Owned 220-330 Word Core + Anti-Draft Gate:** The human authors and collaboratively edits the **220-330 word** Core following our Foundation-First 7-Step Arc, checked against a **3-Level Anti-Draft** (Shelf slop, Surface mismatch, Voice hedging), our **RSCS 4-Check Reality-Contact Gate**, and a strict **Ghost Variable Ban** (zero unverified IDs, routes, or numbers).

### 3. Bounded Task Cards, Tests Before Code, and the 70% Comprehension Brief

A sharp StoryBench still breaks down if you hand a coding agent an open-ended ticket. Gem Iroko's spec-driven discipline adds two mechanical clamps between specification and code generation:

* **Bounded Task Cards With Explicit `Do Not Change` Walls:** Break every implementation slice into one small, traceable work item (`REQ -> TASK -> TEST -> CODE -> REVIEW`) naming the exact target files, **Given-When-Then acceptance criteria** (actor, action, object, business rule, failure path), and an explicit **`Do Not Change` boundary**. AI coding agents love to be "helpful" beyond the prompt; explicit exclusions kill silent scope creep before it starts.
* **Test Planning Before Code Generation:** Plan acceptance, unit, integration, and failure tests from the specification BEFORE the agent writes implementation code. If you ask an agent to write tests *after* it generates code, it writes shallow checks that merely confirm whatever buggy behavior it just emitted.

Even with bounded task cards, long autonomous coding runs create a dangerous blind spot: when an agent edits ten files over 14 minutes, humans naturally stop reading the diff and blindly trust the summary. Adopting Armin Ronacher's workshop discipline, every multi-file or state-changing implementation MUST emit a **`<= 250`-word plain-English Comprehension Brief** (rendered cleanly as a readable executive summary or typeset HTML view) at **~70% completion - BEFORE final verification and merge**. That brief states:

* (a) exact contracts and schemas touched,
* (b) routes, handlers, and workflows modified, and
* (c) invariants verified alongside open edge-case risks.

The trigger is a dial, not a blunt blanket: mandatory (`<= 250` words) for any multi-file change, schema migration, or state-machine mutation; optional for single-line typo fixes (see §10.5, Governance Dials and Explicit Exclusions). But the law underneath never bends:

Ship speed NEVER outruns Architect understanding.

:::diagram
**Workflow diagram: from authority recon to compiled derivatives**

```mermaid
flowchart TD
    AUTH["1) Authority & Disk Recon (01_ -> 22_ -> Live Code + UI Screenshot)"] --> PKT["2) Ground-Truth Packet (Intended vs Actual)"]
    PKT --> GRILL["3) Human SO WHAT Interrogation (4 Truth Layers, 1 Q at a Time)"]
    GRILL --> CORE["4) Dual-Bench Lock: 220-330w StoryBench + Canonical DataBench Model"]
    CORE --> TASK["5) Bounded Task Card (Given-When-Then, Do Not Change) + Tests Before Code"]
    TASK --> GRD["6) Compile Guardrails (Schemas, Linters, Copy Firewall, Binary Evals)"]
    GRD --> DEV["7) Bounded Implementation + 70% <=250w Comprehension Brief"]
    DEV --> ARC{"Architect Understands Diff?"}
    ARC -->|"No"| DEV
    ARC -->|"Yes"| VER["8) Live False-Proof Evals + 4-State Evidence Receipt + Replay Packet"]
    VER --> DER["9) Compile Derivatives (Interactive Projections, 1-3 Slides, Podcast Packet)"]
```
:::

:::axiom
**HARD LAW 10.1 - Dual-Bench Grounding, Tests Before Code, and 70% Comprehension Before Merge**

Never let an agent ghostwrite a StoryBench before inspecting live code and running the 4-layer human `SO WHAT` truth check; bind every DataBench view to ONE canonical model rather than hand-maintained diagrams; define Given-When-Then acceptance tests and `Do Not Change` boundaries BEFORE code generation; and never merge multi-file agent work without a `<= 250`-word Comprehension Brief reviewed before final verification.

**Why:** AI-first docs invent plausible fiction, post-hoc AI tests rubber-stamp buggy code, duplicate diagrams rot within weeks, and merging opaque 14-minute agent diffs destroys the Architect's mental model of the system.
:::

---

## 10.2 Honest Evidence, Unblended Evals, SRE Gates and Deterministic Replay {#sec-10-2-evidence-evals-replay}

A polished UI screen proves what pixels rendered at 2:14 PM. It proves NOTHING about whether the ledger behind it used integer cents, enforced deduplication, or actually ran the claimed intelligence layer.

We kill fake confidence with **six hard verification disciplines**:

### 1. Four-State Evidence Truth and Dual Reality vs. Mastery Tracking

Never let a specification, a DataBench simulation, or a seeded demo masquerade as live production proof. Every claim and evaluation explicitly tags its **Evidence Class** - and NEVER auto-promotes a lower class without new empirical proof:

* **`SPECIFIED`:** Declared intent in standards or schemas (proves zero execution).
* **`SIMULATED`:** Executed inside a bounded DataBench sandbox or mock (proves model logic under stated assumptions ONLY; never production proof).
* **`TESTED`:** Executed inside an explicit automated or manual test run against real code.
* **`PRODUCTION_OBSERVED`:** Captured from live operational traffic (proves what occurred, not automatically *why*).
* **`REPORTED`:** Stated by a human or outside document without independent verification.

In parallel, every bench tracks **two strictly separate status rails** so personal familiarity never gets confused with working software:

* **Code Reality:** `SPEC_ONLY` -> `PROTOTYPED_HTML` -> `SEEDED_DEMO` -> `LIVE_VERIFIED`, with `NOT_YET_PROVEN` as the mandatory fail-closed stop when links are missing.
* **Owner Mastery:** `UNTOUCHED` -> `RAW_20PCT` -> `UI_EVIDENCED` -> `BENCH_PASSING` -> `FLUENT_DRILLED`.

### 2. Three Unblended Eval Dimensions, Template Rulers and Behavioral Checks

Trying to score a worldview doctrine and a Stripe Connect split with one blended 0-100 rubric creates dangerous theater. A system scoring "92/100" while silently charging a legacy `$64.50` fee instead of `$29.99` is BROKEN, not an A-minus.

We evaluate across **three distinct dimensions**, matched strictly to each bench's **Template Type**:

* **System Evals:** schemas, deterministic rules, workflows, live execution.
* **Knowledge Evals:** semantic definitions, provenance, drift freedom.
* **Learning Evals:** can a human trace, predict, reconstruct, and defend the behavior?

Template rulers:

* `DOCTRINE` benches check authority alignment, Copy Firewall compliance, and RSCS reality-contact density (zero fake unit tests).
* `ECONOMICS`, `RITUAL`, `SURFACE`, `GAMEPLAY`, `ENGINE`, and `GATE` benches require concrete, falsifiable runtime checks, live screenshots (`390px` and desktop), and negative tests explicitly encoding at least **two False Proofs** (deceptive green checks that MUST fail closed).

For every ML or LLM component inside an `ENGINE` or `GATE` bench, layer three concrete evaluation gates from Paul Iusztin and Maxime Labonne's engineering handbook on top of unit and integration tests:

* **CheckList Black-Box Behavioral Testing:** Test models across three non-negotiable probes - **Invariance** (synonym swaps MUST NOT alter the output), **Directional** (meaningful input changes MUST shift the output predictably), and **Minimum Functionality** (basic sanity cases the model MUST never miss).
* **Debiased LLM-as-a-Judge (Only Where Deterministic Checks Cannot Reach):** Prefer deterministic code or text-generation MCQA (which discriminates better than raw log-likelihood probabilities) wherever possible. When open-ended quality requires an LLM judge, block its **three proven biases**:
  * **Position Bias** (favors Answer A; fix by randomizing A/B order).
  * **Length Bias** (favors verbose responses; fix with length normalization and few-shot calibration).
  * **Intra-Model Family Favoritism** (favors its own model family; fix via pairwise ranking with grading notes and a multi-model jury targeting ~80% human agreement).
* **End-to-End RAG System Evals:** Never judge a retrieval pipeline by the base LLM alone. Pair **Ragas** metrics (**Faithfulness** of claims to context, **Answer Relevancy**, **Context Precision**, **Context Recall**) with fast fine-tuned classifier evaluators (**ARES**) so retrieval rot and prompt-integration failures surface separately.

Three empirical proofs from 2026 agent benchmarks lock down why hybrid programmatic-plus-semantic verification, process False Proofs, and localized repair patches are non-negotiable:

* **GraphForge Corruption Audit + WorkForge Hybrid Check (Work Agents Sec. 4.1.1):** Deleting an entire worksheet dropped LLM rubric scores by `0.377`, yet fine row-level, numerical, and citation corruptions moved rubric scores by **`< 0.03`** on a `0-1` scale. Pure semantic judges go blind to silent data rot. Pairing programmatic assertions with semantic checks in WorkForge's matched 1K-trajectory ablation lifted ALE from `15.62` (semantic-only) and `14.89` (programmatic-only) to **`22.11`**.
* **CXBench Process "False Pass" (Work Agents Sec. 3.4):** Reaching the exact right final database state while skipping a required process check (such as a mandatory disclosure or user consent) counts as a `0` **false pass**. Encode mandatory process compliance directly inside StoryBench False Proofs so clean end-state assertions NEVER pardon skipped rules.
* **Edit-Granularity Trade-Off (VibeVideoAgent Sec. 4.2):** When repairing failed checks, patch size decides whether quality compounds or regresses. On VibeVideoBench, coarse whole-script rewrites (Claude Sonnet 5.5) improved perceptual A-V sync (`+0.40`) while regressing L2 rubric compliance by **`-1.75 pp`** (resolving only `42.5%` of dual-clock rechecks). Localized patches (Claude Opus 5.5 at `+0.48 pp` L2 / `+0.40` L3; GPT-6 Astra at `+0.48 pp` L2 / `+0.24` L3) lifted BOTH L2 rubric compliance and L3 perceptual quality together.

Hard constraints are **binary gates** (`PASS` / `FAIL`). Whenever required logs, fixtures, or runtime hooks are absent, the eval MUST return **`NOT_YET_PROVEN`**, **`INCONCLUSIVE`**, or **`BLOCKED`** - because **absence of telemetry is NEVER proof of safety**.

### 3. SRE Reliability Tiers (`SLA`/`SLO`/`SLI`), Gatekeeping and Three-Tier Field Audits

Code that passes unit tests on a developer laptop still fails in the street. Anupam Singh's Site Reliability Engineering handbook locks down three operational gates that connect StoryBench truth to live uptime:

* **Separate `SLA`, `SLO` and `SLI` (Never Promise 100%):** Define your external customer promise (**`SLA`**, e.g., `99.9%` availability), set a stricter internal engineering target (**`SLO`**, e.g., `99.999%`) so auto-healing absorbs transient blips BEFORE customers ever feel an SLA breach, and measure concrete quantitative **`SLI`** numbers (uptime, throughput, error rate, latency, **`MTTR`** mean time to recovery, and **`MTBF`** mean time between failures).
* **Reject "It Only Failed Twice in QA":** In Change Management gatekeeping, an intermittent failure that happened once or twice in QA and cleared after a manual restart is NEVER a minor quirk - under `1,000+` concurrent users, a rare QA glitch multiplies into a full outage. Reject the release, run load and chaos testing early, and send it back to engineering.
* **50/50 Ops-to-Engineering Feedback & Anonymized Prod-Mimic Data:** Keep reliability engineers split roughly 50/50 between observing live production and writing code. When a production bug cannot be reproduced locally because raw customer data (like card numbers or private PII) is locked down, build a synthetic data generator that mimics production distributions safely - slashing `MTTR` from a full lost day down to a few hours without leaking PII.

In live field operations, CAE pairs those SRE rails with **Three-Tier Non-Averaged Success Audits (`COG-16`)**: report **Tier A** (turn-level clarity), **Tier B** (mid-stage workflow agreement), and **Tier C** (30-day verified real-world economic or behavioral lift) separately and NEVER average them into one composite score. Pair that with **Three-Actor Epistemic Hygiene (`COG-27`)** - cross-auditing Subject observations, Operator notes, and System metrics independently - plus external shop review re-captures strictly aligned to real buying cycles (**14d/30d** for daily consumables, **90d** for service trades).

### 4. CI Static-First Ordering, Prompt Traces and Statistical Drift Alarms

In an ML-backed application, production breaks along **three independent axes**: **Code**, **Data**, and **Model**. Your code can stay 100% untouched while shifting real-world traffic quietly degrades model accuracy.

Enforce three operational verification rails across CI/CD and live serving:

1. **Fast Static Analysis Before Slow Tests in CI:** Run automated PR gates in strict speed order - **`gitleaks`** secret scanning -> **linting** -> **formatting** -> **automated unit/integration/model tests** - failing closed on any violation, with pinned random seeds and ONE versioned Feature Store + Model Registry (`FTI` architecture) so **training-serving skew** cannot sneak between offline training and online inference.
2. **Full Prompt Traces & Streaming Latency Anatomy:** Log the entire multi-step execution trace (query rewrite, retrieved chunks, assembled prompt, model config, temperature, token counts, step duration) and track streaming latency cleanly across **`TTFT`** (Time to First Token), **`TBT`** (Time Between Tokens), **`TPS`** (Tokens per Second), **`TPOT`** (Time per Output Token), and total latency. Watch average token counts like a hawk - a sudden token-count jump is an early smoke alarm for a broken prompt or loop bug.
3. **Sliding-Window Statistical Drift Detection (Before Blind Retraining):** Cumulative averages hide recent rot; compute metrics over sliding time windows and compare a baseline **Reference Window** against a live **Test Window** across all three drift classes:
   * **Data Drift:** `P(X) != P_ref(X)`
   * **Target Drift:** `P(y) != P_ref(y)`
   * **Concept Drift:** `P(y|X) != P_ref(y|X)`

   Use **Kolmogorov-Smirnov (`KS`)** tests for continuous features, **Chi-Squared** for categoricals, and **Maximum Mean Discrepancy (`MMD`)** on reduced text embeddings. Tune the statistical thresholds so alarms stay sharp instead of noisy - `p = 0.05` is the common baseline. When a drift alarm fires, inspect data validity, schema stability, and single-outlier noise BEFORE paying for a retraining run.

### 5. Deterministic Replay Packets (`0` Live LLM Calls) and Formal Verification

Re-running an audit against a live frontier model API three weeks later proves nothing: provider checkpoints drift, sampling varies, and yesterday's bug vanishes on demand.

Every audited agent run emits an immutable **Deterministic Replay Packet** freezing the model's logged proposals strictly as static trace data alongside every shield verdict, exact tool arguments, and cryptographic **`post_state_hash`**, joined to human field reality via **`TrajectoryCouplingReceipt`** (`COG-14`/`COG-20`). Replaying that packet six months later runs 100% deterministically against current validators and shields with **zero live model calls** and `$0.00` token burn - matching Bernd Ruecker's Git-versioned `JUnit` workflow mocks and Siddhartha Bhattacharyya's four audit-evidence standards (**Nature**, **Appropriateness**, **Sufficiency**, **Evaluation**).

For high-stakes state machines, data-integrity paths, and security boundaries, push past example-based unit tests into formal verification. As Martin Kleppmann explains, unit tests only check a handful of hand-picked inputs (like length `0`, `1`, `5`, and `int_max`), whereas formal methods reason across vast or infinite state spaces. AI changes this equation from BOTH sides at once: first, vibe-coded and agent-generated code now explodes faster than humans can manually review, making automated safety proofs essential; second, LLMs are getting far better at drafting tedious formal proofs, lowering the engineering cost that previously confined them to academia. Start practically with **model checking** (`TLA+` or `FizzBee`) and **Deterministic Simulation Testing (`DST`)** before graduating critical security or ledger algorithms to proof assistants (`Isabelle`, `Coq`, or `Lean`).

### 6. Chronological Holdouts and Rolling `SideQuestions` Regressions

Tuning prompts, thresholds, or overlays on the same saved examples you test on creates pure memorization. Lock an untouched **Chronological Holdout Split** (iterate on older weeks; evaluate once on newer, unseen weeks) to catch temporal leakage, and refresh that split monthly or per seasonal demand cycle so the unseen ground never goes stale. Then run every candidate change against a rolling **`SideQuestions` Regression Suite** of ordinary boundary probes so fixing Task A never silently breaks Tasks B and C, and keep feeding the suite: add new `SideQuestions` whenever a real field failure graduates into a permanent guardrail. Grade multi-step workflows on **`pass^k` (`k >= 3`)**, NEVER one lucky `pass@1` demo.

Pair chronological holdouts with four hard evaluation-hygiene clamps:

1. **Behavior-First Eval Contracts:** Define exact production output shape (extracted fields, JSON vs. YAML, flat vs. nested) plus hardware limits (accuracy, throughput, latency, memory, quantization) BEFORE training or building, using that spec to align stakeholders upfront.
2. **Independent Eval Generation:** NEVER generate training data and evaluation data from the same script or pipeline (separate owners, or at minimum separate codebases/libraries), because shared pipelines bake shared biases into inflated scores.
3. **2x2 `(M0/M1 x H0/H1)` Attribution Matrix (Work Agents Sec. 4.4.2):** Never guess whether a benchmark jump came from stronger weights or a cleaner scaffold. Evaluate all four cells - `(M0, H0)`, `(M1, H0)`, `(M0, H1)`, and `(M1, H1)` - under fixed task conditions and compatible interfaces so model gains stay strictly isolated from harness gains.
4. **Independent Challenger / Horizon Gap Check (TerminalHorizon Sec. 2.2 & App. H):** Test every synthetic benchmark or training environment with a blind **Independent Challenger** (zero access to task blueprints, reference solutions, or private tests) and audit the trace for Horizon Gaps. Catch "pre-solved" environments - bundled solver helpers, `partitionctl heal` shortcuts, or pre-verified states that let agents pass without doing the core analysis, implementation, or recovery work - and reconstruct the environment until the real work is unavoidable.

Treat every single leaderboard - including blind pairwise arenas like LM Arena or headline workflow benchmarks like GDPval - as one noisy signal among many, and remember the Llama 4 trust warning: the moment the model you benchmark diverges from the model users actually receive, benchmark credibility collapses.

:::story
**STORY: The Slide That Exposed the Missing Layer**

During a technical conference talk on neurosymbolic AI, a seasoned engineer unveiled a slick four-rung compliance ladder: *Taxonomy -> Ontology -> Knowledge Graph -> Guardrails*.

Right in the center of his polished green Ontology card sat two words printed in bold: *"Enables advanced reasoning, inference, and **automated automated** logic across data"*. Every structural check passed. The JSON parsed. The layout aligned. Yet an obvious AI artifact slipped straight onto a keynote stage because structural guardrails only catch *illegal* syntax - they never catch *sloppy* reality.

**Elevated Takeaway:** Shape validity is NOT semantic fidelity, and static file reading is NOT live execution. Demand live local runtime proofs, hunt False Proofs and intermittent QA glitches aggressively, and keep `NOT_YET_PROVEN` visibly stamped on every unverified link until real execution clears the bar.
:::

:::spec-drawer title="Machine Spec Reference: Dual-Bench Verification, SRE SLOs, Drift Checks & Replay Packet"
```json
{
  "storybench_id": "SB-S03-C01-001",
  "companion_databench_id": "DB-S03-001",
  "template": "SB-TPL-ECONOMICS",
  "evidence_class": "TESTED",
  "code_reality": "LIVE_VERIFIED",
  "owner_mastery": "BENCH_PASSING",
  "comprehension_brief_words": 192,
  "ci_gate_order": ["gitleaks", "ruff_lint", "ruff_format", "pytest_and_checklist"],
  "sre_reliability_contract": {
    "external_sla_availability": 0.999,
    "internal_slo_availability": 0.99999,
    "intermittent_qa_failures_allowed": 0,
    "streaming_sli_tracked": ["TTFT_ms", "TBT_ms", "TPS", "TPOT_ms", "MTTR_min", "MTBF_hrs"]
  },
  "eval_dimensions": {
    "system_eval": "PASS",
    "knowledge_eval": "PASS",
    "learning_eval": "PASS",
    "checklist_behavioral": {
      "invariance": "PASS",
      "directional": "PASS",
      "minimum_functionality": "PASS"
    }
  },
  "drift_guard": {
    "window_mode": "SLIDING_REFERENCE_VS_TEST",
    "continuous_test": "KS_p_gt_0.05",
    "embedding_test": "MMD_p_gt_0.05",
    "verify_schema_before_retrain": true
  },
  "false_proof_checks": {
    "fp_01_legacy_6450_split_rejected": "PASS",
    "fp_02_credit_off_or_duplicate_deducts_zero": "PASS"
  },
  "pass_k_trials": {
    "k": 3,
    "passed": 3,
    "chronological_holdout_split": "2026-W44..W47_LOCKED",
    "side_questions_regression": "PASS"
  },
  "deterministic_replay_packet": {
    "replay_mode": "ZERO_LIVE_MODEL_CALLS",
    "frozen_model_proposals_sha256": "e3b0c44298fc1c149afbf4c8996fb924",
    "shield_verdicts": ["SHIELD_1_ALLOW", "SHIELD_3_ALLOW", "RECORDKEEPING_COMMITTED"],
    "pre_state_hash": "9f86d081884c7d659a2feaa0c55ad015",
    "post_state_hash": "4b227777d4dd1fc61c6f884f48641d02",
    "trajectory_coupling_receipt_id": "TCR-2026-12-07-0042"
  }
}
```
:::

---

## 10.3 Governed Evolution, Learning Loops and Phased Model Discipline {#sec-10-3-governed-evolution-learning}

Verification stops bad releases from shipping. **Governed Evolution** compounds real-world operational evidence into sharper models, better prompts, and tighter processes - WITHOUT ever allowing an automated loop to hijack your principles or mutate your core unchecked.

### 1. The 3-Way Governance Firewall (`Learning != Recommendation != Authority`)

A system that chases a single metric without respecting the invariants behind it simply becomes faster at doing the wrong thing. Every learning and feedback loop enforces a hard wall separating three distinct actions:

* **Learning:** Updating understanding from observed operational evidence.
* **Recommendation:** Generating an evidence-backed proposal for what could change.
* **Authority:** An explicit, governed decision granting or denying permission to apply that change. Authority runs on five tiers: `A0` Observe -> `A1` Recommend -> `A2` Prepare -> `A3` Approved Execution -> `A4` Policy-Bounded Automation.

An automated loop MAY flag a contradiction, surface drift, and prepare a candidate patch. It MUST NEVER silently rewrite governing principles, domain definitions, privacy rules, or commercial laws as a side effect of tuning. Even inside an automated Continuous Training (`CT`) pipeline, enforce a **manual human "red button" promotion gate**: an expert reviews the evaluation report and explicitly approves the candidate model before it touches production.

Two empirical findings sharpen where governed evolution succeeds and where it breaks:

* **VERSE Controlled Self-Evolution Ablation (Work Agents Table 7 & Sec. 4.4.3):** Keeping executor and optimizer weights frozen while mutating the harness and optimizer procedure proves why our Frozen-Kernel + Verification gate is mandatory. On VERSE's controlled benchmark, baseline accuracy stood at `39.20%` and executable verification alone reached `39.81%`. Turning on harness self-evolution *without* executable verification **crashed accuracy to `31.79%`**, whereas pairing self-evolution WITH executable verification reached **`41.05%`**. Unverified self-evolution does not plateau - it actively rots the harness.
* **Component Routing (Work Agents Sec. 4.4.2):** Do not dump every operational lesson into model weights. Push recurring structural and interface patterns into weights during governed training cycles, while keeping changing facts, operating rules, and live commitments in external context and versioned records where they update cleanly without retraining.

Guard relentlessly against **Goodhart's Law**: once a benchmark becomes a tuning target, pair every target metric with hard guardrail metrics (override rates, false-positive/false-negative costs, downstream Main Street outcomes), and label every finding honestly as **`Descriptive`**, **`Predictive`**, or **`Causal`** so mere correlation is never pitched as proven cause and effect.

Track every non-trivial system update through a compact **7-Pointer Evolution Record** linking:

1. governing principle,
2. observation/eval,
3. diagnosis + uncertainty,
4. proposal + alternatives,
5. authority + rollback plan,
6. executed version, and
7. post-change verification.

### 2. Four Mathematical Compounding Loops and the 8-Gate Frozen Microkernel (`COG-28`)

Inside CAE, real field truth compounds across **four deterministic and contrastive loops**:

1. **Beta-Binomial Conjugate Updating (`COG-06`, `COG-08`):** Analytically updates discrete corridor activation priors `Beta(alpha_t, beta_t)` as verified binary events `y_t in {0, 1}` arrive, reaching stable local conversion estimates inside 15 visits.
2. **Normal-Normal Conjugate Updating:** Updates expected lift (`mu_n`) and uncertainty (`sigma_n^2`) on cross-store workflows as real receipts land.
3. **Residual Error Feedback:** Feeds the exact gap between forecasted and observed physical demand (`e_t = y_obs,t - y_hat_pred,t`) back into forecasting weights.
4. **Contrastive Exemplar Harvesting (`HumanResolutionEpisode`):** Every time a human Operator overrides an agent proposal (matching Bhattacharyya's *Auditor-in-the-Loop* loop), the runtime logs **`HumanResolutionEpisode(context, model_proposal, human_correction, outcome_delta)`** for nightly offline **`DSPy MIPROv2`** compilation.

And one iron wall protects production: **the microkernel stays 100% frozen (`K_after = K_before`)**. Offline learning produces ONLY a versioned, reversible **`HarnessOverlayPatch`** that MUST pass **all 8 non-compensatory gates** before promotion:

`CausalPass` | `EthicsPass` | `ShadowPass` | `DAGPass` | `LexicalPass` | `CanaryPass` | `HumanPass` | `HardGatesPass`

Fail even one gate, and the patch stays on the shelf.

### 3. Empirical Phased Model, SFT/DPO and Quantization Discipline (Snorkel AI, Liquid AI & LLM Engineer's Handbook)

Premature GPU fine-tuning burns cash and locks in immature schemas. Worse, fine-tuning a model on unfamiliar facts too far from pre-training can actually trigger *more* hallucinations and **catastrophic forgetting** of base capabilities. Yet once your data model and harness stabilize, modern specialist training delivers staggering ROI - provided you obey five hard empirical findings from frontier labs and production fine-tuning math.

#### Finding 1: Clean Domain Data + Binary Rewards Beat Giant Generalists (Snorkel AI `FinQA`).

Training a compact **4B** Qwen model via GRPO on 7,000 verified SQL tables cost **under $500** (~$420 compute + $40 judge) and beat its **235B** sibling (~60% vs. 51% pass@1). Two ablation results matter enormously for our harness:

* A **simple binary correctness reward outperformed elaborate expert-weighted rubrics**.
* Training purely on clean single-table tool discipline generalized directly to multi-table reasoning without harming general tool calling (`BFCL`).

#### Finding 2: Fix Small-Model Doom Looping With DPO + RLVR, Not SFT Alone (Liquid AI `LFM2.5`).

Maxime Labonne's edge pre-training data proves that small models are NOT mere scaled-down big models - raw small reasoning models hit **15-16% doom-loop rates** (repeating token sequences endlessly, spiking past 50% on naively scaled variants). Supervised fine-tuning (`SFT`) barely dents doom looping; eliminating it requires **on-policy DPO** (generating diverse rollouts plus a temp-0 trap rollout so a jury rejects loops) followed by **RLVR with n-gram repetition penalties**.

#### Finding 3: Phase 3 SFT, LoRA/QLoRA and DPO Engineering Math (Iusztin & Labonne).

* **Data sizing:** General-purpose instruct tuning requires ~1M+ samples, whereas focused **task-specific SFT** succeeds on **100 to 100,000** clean pairs and **task-specific DPO** needs just **100 to 10,000** `(prompt, chosen, rejected)` triples (even 200-500 pairs for targeted refusal or tone alignment).
* **Data hygiene before GPUs:** Run corpora through rule-based filtering (length, keywords, JSON/syntax), exact + **MinHash** fuzzy + semantic deduplication, and strict **data decontamination** against test splits. An unnatural +10-point MMLU jump after SFT flags test contamination, not learning.
* **Avoid full FP32 fine-tuning unless forced:** Full FT demands **16 bytes/parameter** (4B weights + 4B gradients + 8B Adam states = **112 GB VRAM for 7B**, **1,120 GB for 70B**) and destroys base weights.
* **LoRA:** Freeze base weights `W` and train adapters (`W' = W + BA`, scaled by `alpha / r`, typically `alpha = 2r`), updating only **0.5196% (42M)** of an 8B model's weights on **14-18 GB VRAM**.
* **QLoRA:** Apply **4-bit `NF4`** + double quantization + paged optimizers to cut 7B fine-tuning VRAM another **40%** (15.6 GB -> 9.3 GB, ~30% slower training).
* **DPO:** Replaces unstable PPO reward-model loops with a direct binary cross-entropy loss anchored by `beta` (`0.1` default; `0.5` when curbing overly formal verbosity), reusing the frozen base model under LoRA adapters as the reference policy so you load ONE model in VRAM instead of two.
* **Training diagnostics:** Watch training vs. validation loss (divergence = overfitting), gradient norm spikes, DPO reward margins (must rise and plateau), and DPO accuracy (hitting 100% instantly means your preference pairs are too easy).

#### Finding 4: Quantization Boundaries & Pinned Model Swaps.

When deploying Phase 3 specialists, naive INT8 `absmax` or `zero-point` quantization breaks on the **~0.1% extreme outlier features** inside LLM weight matrices. Protect accuracy with:

* **`LLM.int8()`:** outlier-aware mixed precision, `<1%` degradation at ~2x memory reduction.
* **`GGUF`:** `Q4_K_M` / `IQ4_XS` via `llama.cpp` for CPU+GPU edge hardware.
* **`GPTQ` / `EXL2` / `AWQ`:** GPU-native formats where `>30B` models quantized to 2-3 bits outperform 7B-13B models at the same memory footprint, and `EXL2` fits 70B onto one 24 GB GPU at 2.55 bits.

Cheap task-specific LoRAs (such as an **$0.80 LoRA** lifting legal retrieval by **+18%**) and System-1 decision models (`Jev`, `Clef`, `d1`) give massive leverage ONLY when pinned in a lightweight registry where every model or quantization swap triggers full benchmark re-evaluation.

#### Finding 5: Phase 0 / Phase 3 Data-Engineering Discipline (Density, Process Filtering and Best-So-Far Checkpoints).

* **Density Beats Volume (TerminalHorizon Sec. 4.2 & Fig. 9):** Do not hoard half a million shallow 4-turn logs. Full-parameter SFT on just **2,852 dense long-horizon trajectories** (`52.8` average turns, `25`-turn median feedback chain) lifted `Qwen3.5-27B` by **`+14.2 pp`** on Terminal-Bench 2.0 (`55.8%`), beat `Terminal-Universe-27B` (`32,000` trajectories) by `+3.0 pp`, crushed `Nemotron-Terminal-32B` (`490,500` trajectories, `27.4%`), generalized **`+11.7 pp`** Pass Rate to `AutomationBench`, and improved math reasoning (`AIME 2025` **`+6.6 pp`**).
* **Process-Oriented Trajectory Filtering + Dual-Shuffle Teacher Filter (TerminalHorizon App. F & Jeva App. C.1):** For Phase 0 capture, judge complete trajectories *without showing the final pass/fail label* on trajectory validity, environment-grounded progress, and multi-turn training value - keeping disciplined diagnosis and error-recovery failures while dropping leakage or shortcut passes. When distilling soft teacher targets, accept teacher guidance ONLY when its top choice matches ground truth across **two independently shuffled option orders**.
* **Anti-Premature-Stopping & Best-So-Far Discipline (TerminalHorizon Sec. 4.4 & App. C):** In 12-hour RSI runs, base models quit after just **`12.1` minutes** on flattering naive proxies (`21.93` vs. `48.96` hidden score on multi-view point-cloud fusion) OR overwrote stronger mid-run solutions before submission (`466.35` submitted vs. `281.11` preserved on robot routing) - proving explicit best-so-far checkpointing and proxy skepticism MUST be verified before delivery.

:::evidence
**The four training phases**

| Training Phase | Primary Engineering Job | Hard Prerequisite to Enter | Premature Trap It Eliminates |
| --- | --- | --- | --- |
| **Phase 0: `PREP_DATA_ONLY`** | Passively capture clean typed trajectories, shield verdicts, and `HumanResolutionEpisode` diffs | Canonical Pydantic schemas + immutable audit receipts live in production | Building ML pipelines before clean domain trajectories exist |
| **Phase 1: Code, Context & Harness Exhaustion** | Move exact rules to `L0` code; tighten metadata-first retrieval, System-1 gates, caching, and Dual-Bench evals | Finite acceptance checks, live `pass^k` (`k>=3`), and deterministic Replay Packets | Fine-tuning weights to mask dirty context or broken harness logic |
| **Phase 2: Offline Overlay Tuning (`DSPy` + 8 Gates)** | Compile harvested human overrides into reversible `HarnessOverlayPatch` candidates tested on chronological holdouts + `SideQuestions` | Locked chronological holdout split + all 8 non-compensatory `COG-28` gates wired | Prompt overfitting, silent regressions, and Goodhart metric gaming |
| **Phase 3: Targeted Specialist Fine-Tuning / LoRA / DPO** | Train compact **350M-4B** edge/specialist models or task LoRAs (`100-100k` SFT / `100-10k` DPO) using deduplicated, decontaminated corpora + binary rewards + DPO/RLVR anti-doom-looping + outlier-safe quantization | Stabilized schema + verified Phase 0 corpus + full `pass^k`, CheckList & calibration parity + human promotion gate | Vanity fine-tuning obsoleted by next month's base model, catastrophic forgetting, or doom loops |
:::

Two practical diagnostics prevent wasted Phase 3 training runs: if RL stalls on a small specialist model, check for missing cold-start SFT data covering closely related tasks before assuming the model cannot learn; and do NOT expect naive distillation from a giant teacher model to cure small-model doom looping on its own - distillation behaves too similarly to SFT and still requires explicit DPO/RLVR interventions.

:::spec-drawer title="Machine Spec Reference: Phase 3 Specialist Training, DPO & Promotion Gate Contract"
```yaml
phase3_training_gate:
  prerequisite_phases_exhausted: ["PHASE_0_DATA", "PHASE_1_HARNESS", "PHASE_2_OVERLAY_8GATES"]
  corpus_hygiene:
    min_task_sft_pairs: 100
    min_task_dpo_triples: 100
    rule_filters: ["length_bounds", "keyword_exclusion", "strict_json_or_syntax_valid"]
    deduplication: ["exact_sha256", "minhash_fuzzy", "semantic_cosine"]
    decontamination_against_holdout: "MANDATORY_ZERO_LEAKAGE"
  adapter_budget:
    method: "LORA_OR_QLORA_NF4"
    forbid_full_fp32_ft_unless_waived: true
    lora_alpha_to_r_heuristic: "2x_r_baseline"
    dpo_reference_policy: "FROZEN_BASE_WEIGHTS_SHARED_VRAM"
    dpo_beta_range: [0.1, 0.5]
  training_diagnostics_required:
    - "train_vs_val_loss_no_divergence"
    - "grad_norm_clipped_no_explosions"
    - "dpo_reward_margin_rising_and_plateau"
    - "dpo_accuracy_lt_1.00_early_check"
  deployment_quantization_policy:
    forbid_naive_int8_absmax_on_llm_outliers: true
    approved_formats: ["LLM.int8", "GGUF_Q4_K_M_OR_IQ4_XS", "GPTQ", "EXL2", "AWQ"]
  promotion_authority: "A3_HUMAN_RED_BUTTON_APPROVAL_REQUIRED"
```
:::

:::axiom
**HARD LAW 10.2 - Separate Learning From Authority; Freeze the Microkernel; Exhaust Harnesses Before Fine-Tuning**

Enforce `Learning != Recommendation != Authority` with zero silent rewriting of principles and a manual human approval gate before promoting any production model; keep the microkernel frozen (`K_after = K_before`) behind all 8 non-compensatory `COG-28` gates; defer custom Phase 3 fine-tuning strictly until Phase 0-2 leverage is exhausted and corpora pass deduplication and decontamination; and re-run full benchmarks on every model or quantization swap.

**Why:** Unbounded self-modification corrupts core invariants, Goodhart loops game proxy scores, contaminated datasets fake accuracy, and premature fine-tuning wastes weeks solving harness bugs that clean schemas and System-1 gates already fix.
:::

---

## 10.4 Living 4-Layer Documentation Gardening and Anti-Bloat Discipline {#sec-10-4-living-docs-gardening}

Now face the twin diseases that kill engineering knowledge bases: **documentation rot** on one side, and **architecture bloat** on the other.

Bernd Ruecker captures the first disease sharply: ivory-tower static diagrams detached from live code die within months, leaving engineers and coding agents guessing wildly across 4-to-12 year system lifespans. Gem Iroko names the exact mechanism behind it - **spec drift**: the moment a bug fix, schema edit, or security rule lands in code without updating its linked requirement, spec, and test plan in the same change cycle, your documentation stops describing the real system and starts poisoning every future agent prompt. Yet our own project history exposed the opposite disease just as clearly: archiving 36 over-abstract earlier books taught us that inventing seven parallel "Benches" (`ModelBench`, `EvalBench`, `Living Bench`, and friends), 24 meta-primitives, and 16 benchmark families before shipping one verified vertical slice creates polished consulting sprawl that nobody actually runs.

We defeat BOTH diseases through **five lean, non-negotiable living-docs disciplines**:

1. **Enforce the 4-Layer Architecture (One Fact, One Home).** Every truth owns ONE canonical layer and ONE home:
   * **Layer 1 - Standards** (`00_`-`11_` + Master Principles Manual): Plain-English doctrine, hard laws (`Announce`), dials (`Discuss`), and governance for the Systems-Data Architect. Zero raw code dumps.
   * **Layer 2 - Programming & Orchestration IR:** Plain-English mechanics of loops, harnesses, and ZeroWork/APA pipelines.
   * **Layer 3 - Machine Specs:** Raw SQL DDL, frozen Pydantic v2 contracts, API JSON schemas, and `pytest` suites stored in repo files or collapsed spec-drawer blocks.
   * **Layer 4 - Interactive HTML5 StoryBench + DataBench:** Browser-native editorial pages and interactive projections compiled losslessly from canonical Markdown and models.
2. **Prove One Vertical Slice Before Any Platform Tooling (Dual-Bench Vertical Slice Rule).** Keep strictly TWO benches and NEVER invent parallel Bench platforms: prove the Data Thinking Bench slice (1 StoryBench + 1 DataBench model + views + instrumented events + deterministic gates + 1 Evolution Record, tracked as the 7-Pointer Evolution Record defined in §10.3.1) before automating 220 StoryBenches. Complexity earns its seat through demonstrated value.
3. **Sync Specs Inside the Same Change Cycle (Kill Spec Drift).** Keep a clean workspace separating `/docs`, `/tasks`, `/tests`, `/src`, `/review`, `/agent` (a concise, reusable `AGENT.md` rules file), and `/ops`. Whenever a production bug reveals missing behavior, a data field shifts, or a security rule hardens, update the linked StoryBench, DataBench model, and test plan inside that same PR so Requirement -> Task -> Test -> Code -> Review traceability stays intact.
4. **Lock Section Stability and Emit Elimination Receipts.** Coding agents anchor directly onto section numbers and `#anchor-id` slugs. Triage ONE 500-1,000 word section at a time (`KEEP_AS_IS`, `SURGICAL_EDIT`, `SPLIT_LAYER`, or `ELIMINATE_OR_MERGE`), preserve a lossless 3-Way Extraction Ledger whenever separating code from prose, and NEVER delete or merge a section silently - always emit a formal **Elimination Receipt** naming the retired ID, reason, surviving destination, and downstream paths to update.
5. **Fresh-Tab Gardening, Read-Only Truth Audits and Sovereign Book Audits.** Never ask an LLM to rewrite a 40-page manual in one bloated thread. Garden Standards one section at a time (and author deep manual chapters one 2,400+ word chapter per isolated fresh tab), run read-only Principle Audits checking numbers dynamically against canonical disk files, wrap locked prose in our 8 deterministic `:::` directives with `0` words altered, compile 1-to-1 into offline HTML5, and gate every outside book or paper through our Manifesto + 0-200 MCDA + 80/20 Pareto Signal Audit so ONLY genuine deltas enter the canon.

:::diagram
**Workflow diagram: from external signal to published StoryBench**

```mermaid
flowchart TD
    EXT["External Book / Live Field Lesson / Telemetry"] --> GATE["Manifesto Gate + 0-200 MCDA + 80/20 Triage"]
    GATE -->|"Noise / Bloat"| REJ["Reject or Park in Vault Receipt"]
    GATE -->|"Adopt Now / Prep Data"| INTAKE["Section Intake (Lock Anchors) + 3-Way Layer Split"]
    INTAKE --> EDIT["Focus Salt Cut + Voice DNA + 3-Level Anti-Draft"]
    EDIT --> AUDIT["Visual Evidence + Read-Only Principle Truth Audit"]
    AUDIT -->|"Drift Found"| EDIT
    AUDIT -->|"PASS Receipt"| FMT["HTML-Ready Markdown (8 ::: Directives, 0 Words Changed)"]
    FMT --> PUB["1-to-1 Editorial HTML5 StoryBench + Linked DataBench Projections"]
    PUB --> EVO["Evolution Record + Same-PR Spec Sync + Replay CI"]
```
:::

:::evidence
| Living-Docs & Anti-Bloat Discipline | Exact Decay Mode It Prevents | Non-Negotiable Receipt Emitted |
| --- | --- | --- |
| **Dual-Bench Vertical Slice Rule** | "Bench Inflation" (inventing 7 platforms before proving 1 real loop) | Verified 1-StoryBench + 1-DataBench Pilot Receipt |
| **Same-PR Spec-Drift Sync & Task Traceability** | Code evolving while specs rot and poison future agent prompts | Linked `REQ -> TASK -> TEST -> CODE -> REVIEW` Change Log |
| **Section Intake & Elimination Receipts** | Broken agent `#anchor-id` pointers; silent deletion of live rules | Section Intake Receipt + mandatory **Elimination Receipt** on any merge/delete |
| **3-Way Layer Splitter** | Raw SQL/Pydantic dumps drowning human prose; vague essays confusing coding agents | **3-Way Extraction Ledger** proving zero lost facts, numbers, or schemas |
| **Read-Only Principle Truth Audit** | Stale hardcoded numbers; cross-file contradictions; unproven claims posing as live facts | **Pass/Fail Principle Audit Receipt** verified dynamically against canonical disk files |
| **Lossless `:::` -> HTML5 Pipeline** | Monospace markdown walls; silent LLM paraphrasing during formatting | **MD Contract Lint Receipt** (`0` altered words) + **HTML Fidelity Receipt** |
:::

---

## 10.5 Governance Dials and Explicit Exclusions {#sec-10-5-dials-and-exclusions}

:::axiom
**HARD LAW 10.3 - Zero Silent Deletions, Zero Unverified Evidence Promotion, Zero Live-LLM Audit Replays**

Never promote `SPECIFIED` or `SIMULATED` evidence to `LIVE_VERIFIED` without real execution; emit an Elimination Receipt for every retired documentation section; preserve `0` altered words through HTML formatting; reject intermittent QA failures instead of shipping them into live traffic; and replay every StoryBench audit deterministically from frozen trace packets without calling a live model.

**Why:** Fake evidence states create catastrophic investor and operational bluffs, silent deletions break agent anchors, intermittent QA defects explode under live user load, and live-LLM replays make past bugs impossible to reproduce.
:::

:::dial
**DISCUSS: Configurable Verification, Learning and Gardening Dials**

* **SRE Reliability Buffer & Chaos Cadence:** Set internal `SLO` buffers strictly tighter than external `SLA` promises (for example, `99.999%` internal SLO protecting a `99.9%` SLA), and tune load/chaos test frequency to match release velocity and peak seasonal traffic.
* **Evaluation & Reflection Rhythm:** Mirror Jim Rohn's objective evaluation discipline - daily 5-minute trace/journal checks, weekly `HumanResolutionEpisode` mining, monthly holdout & review-baseline audits (`14d/30d/90d` per shop category), and quarterly Standards gardening passes.
:::

**What We Are NOT Covering Here**

* *Anti-Slop Philosophy and the Five Governing Trade-Offs:* Covered in **Chapter 1: The Anti-Slop Covenant and Attention Economics**.
* *Single-Agent Loops, Caching and External Security Control Planes:* Covered in **Chapter 5: How Agent Loops and Harnesses Actually Work**.
* *Context Engineering, Metadata-First Retrieval and System-1 vs. System-2 Routing:* Covered in **Chapter 6: Machine-Native AI and Context Engineering**.
* *Execution Sandboxes, Durable Workflows and Deterministic Simulation Testing Internals:* Covered in **Chapter 7: Execution and Workshop Craft**.
* *Runtime Four-Point Shields, `PCE` Calibration and Adversarial Falsification:* Covered in **Chapter 8: Shields, Calibration and Anti-Deception**.
* *End-to-End Business Process Orchestration and ZeroWork TaskBots:* Covered in **Chapter 9: Agentic Process Automation (APA)**.
* *Human Operator Coaching, Main Street Field Activation and Leadership Mentorship:* Covered in **Chapter 11: Field Activation, Operator Coaching and Leadership Impact**.
* *Data Strategy, Domain Modeling, Write-Path Integrity and Derived Embedding Governance:* Covered in **Chapter 12: Data Strategy, Domain Modeling and The Good Soil**.
* *Multi-Stage Data Refinement PODs, Mapper/3-View Ledgers, Preference Profiles and Cybernetic Slice-Lift Feedback:* Covered in **Chapter 13: Data Process Engineering**.
* *Executable Python Test Harnesses, `lint_standards.py`, and DSPy Compilation Scripts:* Stored strictly in **Machine Specs** (`tests/` and `scripts/`).

---

## 10.6 The Verification and Living-Docs Check Before Closing Any Cycle {#sec-10-6-call-to-action}

Before you mark a feature shipped, promote a tuned overlay, or lock a documentation chapter, run five hard checks across your workspace:

1. **The Dual-Bench, Task Boundary & 70% Brief Check:** Is human intent locked in a human-owned StoryBench linked to ONE canonical DataBench model, were Given-When-Then tests and `Do Not Change` boundaries set BEFORE coding, and did the agent emit a `<= 250`-word Comprehension Brief reviewed BEFORE final verification?
2. **The Honest Evidence, SRE Gate & Replay Check:** Are `SPECIFIED`, `SIMULATED`, `TESTED`, and `PRODUCTION_OBSERVED` states cleanly separated, do missing telemetry checks fail closed as `NOT_YET_PROVEN` / `INCONCLUSIVE`, were intermittent QA failures zeroed out against internal `SLO` buffers, and can you replay the audit six months from now with zero live LLM calls?
3. **The Unblended Eval, CheckList & Drift Check:** Are `System`, `Knowledge`, and `Learning` evals (plus `COG-16` Tiers A/B/C and CheckList behavioral probes) reported without deceptive averaging, are LLM judges debiased, and are sliding-window `KS`/`MMD` drift alarms wired alongside chronological holdouts?
4. **The Governance Firewall & Phased Training Check:** Is `Learning != Recommendation != Authority` enforced over a frozen microkernel (`COG-28` 8 gates + manual human promotion gate), and are you capturing clean `PREP_DATA_ONLY` overrides before spending GPU cycles on deduplicated, decontaminated Phase 3 LoRA/QLoRA/DPO runs?
5. **The Living-Docs & Anti-Bloat Check:** Were linked specs updated in the same PR to kill spec drift, are anchors locked, Elimination Receipts written, read-only Principle Audits passed, and strictly TWO benches (`StoryBench` + `DataBench`) defended against 7-Bench sprawl?

**Select** ONE active workflow in your repository today, **bind** its StoryBench (`sb.md`) to its canonical DataBench model and bounded task card, **run** its static-first CI and live local tests to emit an honest Evidence Class + Deterministic Replay Packet, and **compile** the locked prose 1-to-1 into an HTML5 StoryBench so both humans and coding agents work from one undeniable source of truth.

---
