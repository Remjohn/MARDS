---
title: "Chapter 13: Data Process Engineering"
section_id: "ch-13-data-process-engineering"
pillar: "Master Principles Manual - Chapter 13 (Judgment Systems and Refinement PODs)"
layer: "Programming-IR"
status: "DRAFT_READY_FOR_REVIEW"
voice_register: "TTT-07 Warrior / TTT-05 Truth-Teller"
---

# Chapter 13: Data Process Engineering {#ch-13-data-process-engineering}

:::context

In a Data Activation company, bad information is NOT a harmless typo. It mutates downstream ecosystem state.

Raw reality enters your company noisy, incomplete, and bent by human self-interest: sidewalk interviews, local Business Owner surveys, partner feeds, voice transcripts, skills, harnesses, and draft specs. Bert Brijs calls that slant **Caesar's effect**: just as Caesar wrote that of all the Gauls the Belgians were the strongest to burnish his own victory, internal and external reporters routinely bend facts toward their own agenda. Leading Named Entity Recognition (NER) models trained on clean newswire drop **20% to 40%** in precision and recall when they hit phone transcripts and technical emails. External model APIs shift silently overnight: Stanford and UC Berkeley documented sharp behavioral swings in GPT-3.5 and GPT-4 between March and June 2023, and migrating one minor checkpoint (`gpt-3.5-turbo-0301` to `1106`) cut Voiceflow's production intent accuracy by **10%** while GoDaddy's support bot improved on the exact same shift.

Worse, we learned the second half of this law inside our own workspace. When we built our first Editing POD (v0.3 through v0.6) to remove conceptual redundancy from Chapters 1 and 2 of this manual, we stacked audit lenses, preservation checks, scoring dimensions, and verification gates. The pipeline ran for **50 minutes**, printed `COMPILED_OK` and `AUDIT_PASSED`, and STILL either refused to cut redundant blocks or deleted opening hooks and shattered multi-paragraph stories. Adding more procedural checks did not make the agents smarter. It changed what their operating environment rewarded.

**Scan headline:** Stop tuning the agent in isolation. Engineer the transformation and its information topology.

**Main message:** Clean syntax does NOT mean activatable truth, and procedural compliance does NOT mean real outcome quality. Data Process Engineering moves raw reality across six explicit refinement stages using Mapper lineage, Operational vs. Epistemic Ledgers, sparse context partitioning over code-hydrated verbatim clay, symmetric risk incentives, and closed cybernetic loops verified on real downstream slices.

:::

**The three Hard Laws of this chapter:**

1. **Hard Law 13.1:** Engineer the Transformation; Never Confuse Clean Syntax With Activatable Truth ([Section 13.1](#sec-13-1)).
2. **Hard Law 13.2:** Partition Context, Pass Receipts Never Biased Chat Logs, and Split Operational Execution From Epistemic Truth ([Section 13.3](#sec-13-3)).
3. **Hard Law 13.3:** Measure Downstream Activation Lift by Slice; Enforce Controllability; Monitor the Monitors ([Section 13.5](#sec-13-5)).

Chapters 5 through 12 build the surrounding pillars: Chapter 5 builds one bounded agent harness, Chapter 7 makes execution durable, Chapter 9 orchestrates end-to-end business operations, Chapter 10 governs verification and evolution, and Chapter 12 locks down canonical data models and write-path integrity. **Chapter 13 owns the manufacturing line between them: Data Process Engineering.** It explains how to engineer the multi-stage processes governing Taste, Judgment, Meaning, and Data Processing so raw, messy inputs become reliable, activatable truth without letting model drift or organizational bureaucracy quietly rot your product.

## 13.1 The Data Process Engineering Law and the 6-Stage Refinement Continuum {#sec-13-1}

Start with one hard rule that settles half the false debates in modern AI engineering:

**Stop tuning the agent in isolation. Engineer the transformation.**

Academic benchmarks and coding-tool teams chase single-agent harnesses built to win isolated leaderboard containers. Their goal is making one worker look clever on a self-contained puzzle. Your goal in a Data Activation business is completely different: take messy, contradictory real-world observations and make them progressively cleaner, sharper, and safer to act on across time.

### Reconciling FREEHAND With Multi-Stage Process Engineering

That distinction reconciles **FREEHAND** (Chapter 5) with multi-stage Data Process Engineering with zero contradiction:

- **FREEHAND governs within-stage freedom for one frontier worker.** When a frontier model (`GPT-6-astra`, `Claude Opus 5.5`, `Gemini 4 Carbon`) solves an isolated terminal, code, or GUI task inside a sandboxed container, stripping heavy upfront rules and fixed timeouts lifts scores by **+5.1 percentage points** while cutting cost by **49%**. Even inside FREEHAND, stepping down to practical workhorse tiers (`Claude Sonnet 5.5`, `GPT-6 Sol`, `DeepSeek V4.1 Flash`) flips the winner: structured scaffolding beats freehand by **+5.1 to +6.7 points**.
- **Data Process Engineering governs the transformation line around workers.** Nobody edits a flagship manual, purifies county-wide survey intake, or updates live ecosystem state in one unstructured prompt. You break the transformation into deliberate stages where fresh eyes audit prior work, information topology removes distraction, deterministic gates enforce graph invariants, and pinned receipts insulate business outcomes from 24-hour vendor drift.

> **Vocabulary firewall:** In this chapter, a **Data Refinement POD** (or **Agent POD**) is a bounded software execution group, echoing Brendan Burns's Kubernetes Pod model of tightly coupled, co-scoped components sharing one atomic mission. It is strictly distinct from the human Main Street **Duo Pod** field team governed by Chapter 11.

### Beyond Bronze, Silver, Gold: The 6-Stage Data Refinement Continuum

Traditional analytics stops at three mechanical buckets (Bronze, Silver, Gold) built to feed static dashboards. That stops three stages too early for Data Activation. A row can pass every SQL type check and still be biased, stale, out of context, or dangerous to act on.

Every core data-refinement business process moves information across **six explicit states**:

1. **Raw Observations:** Unprocessed street interviews, surveys, partner uploads, scraped web records, and event streams captured intact under the **Sushi Principle** (raw data is better; never destroy original signal during ingestion). Remember Bert Brijs's field statistic: **99% of data quality problems originate in source systems**.
2. **Structured Data:** Parsed, normalized, deduplicated, and mapped across messy 1:1, 1:N, and N:1 source schemas (the semantic-labeling problem solved by tools like `Karma`). Deterministic post-processing belongs right here: LinkedIn's defensive YAML parser lifted valid structured outputs from **90% to 99.99%** without touching the underlying model.
3. **Interpreted Data:** Context, domain meaning, entity links, and explicit uncertainty attached. Follow the **Wikidata Statement Model** instead of naive bare facts: every interpreted claim carries **qualifiers** (time bounds, units, scope), **primary-source references**, and explicit **uncertainty intervals**. Soft property constraints flag real-world anomalies (like Talkeetna electing Stubbs the cat as mayor) for human review instead of silently crashing or corrupting the graph.
4. **Qualified Data:** Evaluated for factual consistency, provenance strength, bias, and domain suitability by an independent check. LinkedIn learned this the hard way on its AI Job Assessment product: *"You are a terrible fit"* can be 100% factually accurate and still be a terrible output.
5. **Activatable Data:** Borrow Brendan Burns's hard operational split between **Liveness** and **Readiness**. A clean row sitting in a database is *alive*; it is NOT *ready* for activation until authorization scope, freshness windows, confidence thresholds, and target suitability all clear deterministic gates.
6. **Ecosystem Feedback:** Once activated data triggers a real workflow, message, match, or decision, the observed real-world outcome feeds back upstream to recalibrate intake, extraction, interpretation, and qualification.

:::evidence

| Stage | Core transformation | Primary failure mode | Mandatory stage exit receipt |
| --- | --- | --- | --- |
| **1. Raw Observations** | Capture intact primary signal with source identity | Source bias (Caesar's effect), lossy early summarization, missing context | Immutable raw pointer + source ID + capture timestamp |
| **2. Structured Data** | Parse, normalize, map heterogeneous schemas, deduplicate | Silent schema mismatch, 20-40% domain-shift NER drop, malformed JSON/YAML | Schema validation pass + field-lineage map + slot error rate (`SER`) |
| **3. Interpreted Data** | Disambiguate entities, attach meaning, qualifiers, and uncertainty | Bare claims stripped of time, units, and provenance; premature false certainty | Entity IDs + Wikidata-style qualifiers, primary references, and rank |
| **4. Qualified Data** | Independently audit accuracy, taste, consistency, and suitability | Self-bias (+10-25%), accurate-but-useless outputs, unflagged contradictions | Independent verification verdict + explicit unresolved uncertainty |
| **5. Activatable Data** | Verify readiness, authorization scope, freshness, and downstream fit | Confusing liveness (clean row) with readiness (authorized, timely action) | Readiness gate pass + policy/authority ref + target activation contract |
| **6. Ecosystem Feedback** | Compare downstream business outcome against predicted lift | Chasing intermediate proxy scores while real outcomes flatline | Observed outcome record + cohort-sliced lift + adaptation recommendation |

:::

:::axiom

**Hard Law 13.1 - Engineer the Transformation; Never Confuse Clean Syntax With Activatable Truth (ANNOUNCE)**

Design every data-refinement pipeline around explicit state transitions from Raw Observation through Activatable Data to Ecosystem Feedback. NEVER promote a structurally valid record straight into live activation without independent qualification, provenance, and readiness verification.

**Why:** Structural cleanliness checks shape, not meaning. Pushing unverified or context-free records into live workflows corrupts ecosystem state and compounds downstream errors across every dependent business process.

:::

## 13.2 Engineering Taste, Judgment, and Incentives Without Groupthink {#sec-13-2}

Here is the hardest problem in Data Process Engineering, and the exact cliff where pure data engineers and pure prompt hackers both fall off: **how do you engineer Taste, Judgment, and decisive action into a repeatable business process without pretending judgment is deterministic math?**

### Two Classic Traps: Reductionism vs. Vibes

First, the **reductionist trap**. Bert Brijs's Fourth Law puts it bluntly: *Measure only what you can measure, BUT don't forget to manage the immeasurable.* When Brijs surveyed **85 ICT professionals** asking what makes an efficient restaurant or house, **over 80%** defined efficiency purely as measurable speed and throughput. Almost nobody mentioned comfort, atmosphere, or coziness. As Robeco analyst Gerard Wolfs warned him, managing strictly by scrubbed numbers is like describing Provence by reading aloud the names on a roadmap.

Second, the **opposite trap**: leaving Taste and Judgment as undocumented gut feel or uncalibrated LLM vibes. Chip Huyen's empirical review of preference alignment shows why a universal human preference does NOT exist. OpenAI's InstructGPT labelers hit only **~73% inter-labeler agreement**, meaning roughly 3 out of 10 qualified humans disagreed on the exact same pair. Even Huyen herself preferred the officially labeled losing response inside Anthropic's own HH-RLHF dataset.

We solve both traps by engineering Taste and Judgment across **three explicit, non-overlapping layers**:

- **Layer 1 - Governing Principles and Invariants:** External, constitutional boundaries (commercial laws, privacy rules, brand covenants, factual honesty) that NEVER change automatically and CANNOT be edited by agents.
- **Layer 2 - Versioned Preference Profiles:** Explicit, inspectable, task-conditioned evaluation lenses operating strictly *inside* Layer 1 boundaries (for example, a discovery mapper tuned for anomaly sensitivity, an editorial writer tuned for voice fidelity, or a purity auditor tuned for strict consistency). Preference Profiles are versioned engineering parameters attached to every decision record, NEVER pretend human personalities.
- **Layer 3 - Temporary Task Settings:** Run-specific priorities, deadlines, or experimental thresholds scoped strictly to one job.

When a Layer 2 Preference Profile models how a founder, domain analyst, or local brand weighs trade-offs, separate **objective deliverable competence (Work Quality)** from **personal decision fidelity** (*Work Agents*, Secs. 6.1.2 and 6.2.3). Two experienced analysts can look at the exact same county intake records and recommend different forecasts because they weight uncertainty differently; both meet high Work Quality, yet only one matches that specific person's judgment. The reverse failure is fatal: a faithful twin can reproduce a human's factual mistake with 100% stylistic precision. Score and report objective Work Quality separately from personal decision fidelity every time.

### Programmed Prediction, Taste Capsules, and Typed Boundary Receptors

Before you wire any of those three layers, anchor one first-principles law: **an LLM is a conditional next-token predictor, NOT a chef with taste.** An AI cannot eat, so it can NEVER invent a recipe. Ask a predictor model to "extract the best parts" or "figure out what to do next" inside one open prompt, and its branching space explodes. Prediction error compounds at every step until the output slides straight into generic average slop. Waiting for a smarter model will NOT save you.

Two years of live POD testing proved what actually works, even on weaker models. You do not prompt a predictor model and hope. You **program** its reasoning in short, tightly bounded hops reinforced by deterministic code. **Code is salt, water, and oil:** Python holds the rails, clears context between hops, runs every math and graph check, and feeds each isolated worker only the exact tokens it needs. Short, code-controlled sequential hops narrow the conditional probability distribution step by step, which is exactly what an open prompt refuses to do.

Inside those rails, Taste stops being vague advice and becomes an engineered **Taste Capsule** (`SKILL.md` + deterministic `scripts/`) built on five contract fields:

1. **Object-Value-Contributors (OVCs).** The **Object** is the finished artifact you are manufacturing: a 60-second Breakthrough Reel, a 72-Slide Conversion Webinar, an Operator Onboarding Challenge, or a Weekly Live Show. Its **Value Contributors** are the exact structural ingredients that build THAT Object (for a Breakthrough Arc: `B1: The Wall`, `B2: The Light`, `B3: The Shift`, `B4: The Method`). A brilliant quote about love has ZERO value contribution to a Breakthrough Arc. Provenance hashes and timecodes prove the quote is real; the Object defines whether it has value.
2. **Purpose and Slot Budget.** Each capsule declares what its slot exists to produce and how many slots the Object allows, so the worker cannot mint unbounded filler.
3. **Functional Tags.** Each slot carries explicit machine-checkable tags binding it to the role it plays inside the Object.
4. **`PREFER` / `AVOID` Reward Shaping.** Front-load explicit `PREFER` / `AVOID` rules with contrastive good-vs-bad examples (`PREFER`: *"I spent $10,000 on ads and got zero leads"* vs. `AVOID`: *"I was sad"*). You shape the model's probability distribution right inside the prompt before it writes a single word.
5. **Typed Boundary Receptors.** Every stage handoff declares a closed, finite set of legal downstream receptors (Sec. 13.3), so signal that cannot dock fails cleanly instead of drifting.

Cap the capsule with one refinement law: **Online-Only Refinement.** Harden a Taste Capsule iteratively against real failing runs. Never rewrite a capsule offline in one batch and pray the next run behaves.

### An Agent Does Exactly What Its Operating System Rewards

Now add the organizational law we learned the hard way building our own Editing POD: **building a reliable Agent POD is an exercise in designing an organization - its objectives, incentives, authority, decision-making, and risk balance.** The model is secondary.

In v0.3 through v0.6 of our Editing POD, we thought we had an editing problem. So we kept adding more detailed instructions, more audit lenses, more preservation checks, more scoring dimensions, and more review stages. Yet the output stayed stubbornly conservative. Why? Because the operating system created an **asymmetric penalty gradient**. Deleting a risky sentence triggered loud preservation failures, challenger escalations, and extra rescue loops. Keeping a redundant paragraph passed quietly. The agents were not disobeying us; they were obeying the incentives wired into their environment.

Four organizational principles fix that gradient permanently:

1. **Preserve unique value, NOT every instance of that value:** Separate **Question A** (*"Does this atomic contribution need to survive?"*) from **Question B** (*"Does this particular occurrence need to survive?"*). Protecting a required feature in a coding POD does not mean protecting three duplicate implementations of it. Protecting a core law in an editing POD does not mean preserving four repetitive restatements of that law across different sections.
2. **Separate Detection, Evaluation, and Decision:** An early Chapter 1 run produced **210 anchored score records**, verified verbatim quotes, and **10 conceptual redundancy clusters** - yet proposed **zero removals**. Finding repetition (Detection) and proving it adds zero new reader gain (Evaluation) will NOT produce action unless an explicit, non-compensatory **Decision** mechanism binds them. In our v0.7.2 compiler, a secondary occurrence scoring `5x NO` across `Novelty`, `Depth`, `Function`, `Dependency`, and `Actionability` CANNOT silently degrade into `KEEP`; the Python gate fails closed (`CRA_DISPOSITION_VIOLATION`) unless it maps to `DROP_ECHO` or `RESOLVE_VISUAL_COLLISION`.
3. **Balance both sides of risk (Symmetric Risk Engineering):** Safety is NOT the absence of action. Safety is achieving the intended outcome without violating essential constraints. Treat **False Retention**, **False Rewrite**, and **False Move** as real defects right beside **False Deletion**.
4. **Human approval governs outcomes, NOT mid-run micromanagement:** The user defines the mandate, constraints, and standing authority once (`final_delivery_only`). Internal gates act as automatic quality controls, escalating ONLY genuinely material blockers or factual contradictions (`DEFER_CONTRADICTION`), while final sign-off stays cleanly at delivery (`final_user_review: pending`).

:::evidence

| Failure mode | What happens inside the POD | Real consequence | Structural countermeasure |
| --- | --- | --- | --- |
| **False Deletion** | Unique rule, number, boundary, or story beat is dropped | Silent truth loss in downstream specs or workflows | Flat `required_facts` token sweep + independent survival audit |
| **False Retention** | Duplicate occurrence survives because keeping feels "safe" | Bloated docs, stale rules competing in agent context windows | Non-compensatory 5-Test CRA (`5x NO` cannot become `KEEP`) + post-edit Final CRA (`residual_unjustified == 0`) |
| **False Rewrite** | Editor pastes deleted block verbatim into neighbor or disguises echo in synonyms | Zero net improvement masked as active diff ("phantom cuts") | `Same-SHA` / phantom-cut guard + physical context excision before writing |
| **False Move** | Unresolved clutter or live teaching content is pushed into an appendix drawer | Real problem hidden out of sight, or core law exiled by accident | Strict structural drawer rules + explicit routing pointers + balanced directive audit |

:::

### Defeating Correlated Groupthink and AI-Judge Biases

Once multiple models or lenses sit inside a refinement line, four empirical traps show up fast:

- **Correlated agreement is NOT independent confirmation:** Spinning up two or three "independent" auditors that share the same base LLM, preservation bias, and conservative disposition vocabulary just reproduces the same institutional bias twice. Genuine independence requires separated **perspectives and incentives** - a Preservation Auditor hunts lost substance while a Redundancy Auditor hunts occurrences with no distinct reader gain. NEVER resolve material disagreement by majority vote alone.
- **Known AI-judge biases must be engineered out:** Benchmarks documented by Chip Huyen expose four systematic distortions: **self-bias** (GPT-4 favors its own outputs by **+10%**; Claude-v1 by **+25%**), **first-position bias** (route sensitive pairwise decisions through Jeva's permutation-invariant architecture in Chapters 6 and 8), **verbosity bias** (both GPT-4 and Claude-1 preferred ~100-word answers containing factual errors over ~50-word correct answers), and **criteria ambiguity** (MLflow scores faithfulness 1-5, Ragas scores 0/1, LlamaIndex returns YES/NO, all with different prompts). Never trust an AI judge whose exact model, prompt, and temperature (0) you cannot inspect and pin.
- **Never confuse preference with factuality:** Pairwise comparison beats arbitrary 1-to-10 pointwise scoring for subjective Taste, while factual correctness MUST be decided by primary evidence and deterministic checks - never preference voting.
- **Preserve disagreement instead of faking consensus:** When qualified lenses split 4-to-1, follow Wikidata's multi-viewpoint ranks (`preferred` / `normal` / `deprecated`) and `NDCG` grading (`4/5 = 0.8`). Record competing claims, evidence, and explicit contradictions (`DEFER_CONTRADICTION`) instead of smoothing them away.

## 13.3 Mapper, Ledger, Receipt-Only Transitions, and Sparse Context Partitioning {#sec-13-3}

Why do ad-hoc AI workflows break silently the morning after a vendor tweaks weights, or collapse into 50-minute thrash loops on a 6,000-word document? Two reasons: nothing records exact lineage across stages, and the pipeline fights transformer attention physics instead of working with it.

Four architectural mechanisms turn fragile AI chains into fast, auditable, drift-proof refinement lines without spinning up a single new database.

### 1. The Mapper (Data Environment and Lineage Backbone)

Bert Brijs reports that **over 50% of all Business Intelligence system deficiencies** stem from failing to capture real context and requirements upfront. The **Mapper** eliminates blind ingestion by inventorying authoritative sources, mapping heterogeneous schemas (1:1, 1:N, N:1), classifying evidence class and risk, and tracking exact **data lineage and state diffs** before any transformation runs.

### 2. The Ledger (Three Logical Projections and Five Memory Scopes)

Drawing on Event Sourcing and CQRS (Chapter 12), record every meaningful step as an attributable event carrying the active context values at that timestamp. From that single event log, project **three distinct logical ledgers** without building three separate databases:

- **Operational Ledger:** Task assignments, actions tracked strictly across the **Four-State Execution Distinction** (*Work Agents*, Sec. 2.3.4) - `Attempted` (call issued), `Accepted` (tool acknowledged receipt - NOT yet a state change), `Committed` (target file or database demonstrably mutated), and `Verified` (checked against acceptance criteria) - plus pinned model/prompt/profile versions, retries, and cost.
- **Epistemic Ledger:** Observations, atomic claims, primary-source evidence links, confidence, unresolved contradictions, and validity rank.
- **Preference Ledger:** Which versioned Preference Profile governed a judgment, what human corrections arrived, and why a profile was recalibrated or retired.

Lock this law in iron: **knowing that an agent classified a record as valid (Operational) is NOT knowing that the record is actually valid (Epistemic).** Enforce five strict memory scopes across every line - *Working Context* (ephemeral scratchpad), *Task Memory* (active run trail), *Canonical Knowledge References* (read pointers to Good Soil, StoryBench, DataBench), *Preference/Configuration History*, and *Operational History* - so an agent's working summary NEVER silently writes itself into canonical domain truth.

### 3. Receipt-Only Stage Transitions (Stopping Snowballing Self-Delusion)

Naive multi-agent pipelines dump Stage 1's entire 12-turn chat transcript into Stage 2's prompt. Ortega et al. and Zhang et al. (cited by Chip Huyen) proved why that poisons the line: autoregressive models suffer **self-delusion and snowballing hallucinations**, unable to separate their own prior guesses from external ground truth (like LLaVA convincing itself a shampoo bottle is milk). At the same time, beware **Boundary Metadata Collapse** (*Facts without rules*, Wang et al. 2026, cited in *Work Agents* Sec. 6.1.2): stripping noisy chat logs MUST NOT strip governing constraints, qualifiers, or authority scope.

Strip conversational transcripts at every stage boundary and pass ONLY a **Typed Transformation Receipt** carrying eight mandatory fields:

1. Source and receiving responsibility, plus `task_ref` / `correlation_id`.
2. Exact artifact pointer and diff against prior state.
3. Primary evidence links and current Evidence Class (`SPECIFIED`, `SIMULATED`, `TESTED`, `PRODUCTION_OBSERVED`, or `REPORTED`).
4. Pinned `model_ref`, `prompt_version`, and `preference_profile_version`.
5. Explicit **unresolved uncertainty, contradictions, governing assumptions, and missing inputs** (never smoothed over).
6. Permitted next actions and hard authority boundaries.
7. Explicit acceptance condition verified by the receiver, who MUST reject incomplete handoffs rather than silently guessing.
8. **Typed Boundary Receptors:** the finite set of `emitted_receptors` this stage emits, plus the `accepted_downstream_receptors` the receiving contract admits. Signal that cannot dock fails cleanly as `[MISSING_DATA]`.

:::evidence

| Receptor posture | What the cold downstream worker does | Structural consequence |
| --- | --- | --- |
| **`0` receptors (unconstrained prose)** | Cold `Classifier` guesses mappings from training priors | Silent boundary drift |
| **`1` receptor (hardcoded single choice)** | Upstream `Auditor` dictates the final choice | Usurps downstream judgment and kills craft |
| **Finite admissible set (`2-4` valid receptors, e.g., `Scene Codes`, `Visual Hook IDs`, `Meme Slots`)** | Upstream proves evidence qualifies for a closed set of legal receptors; downstream scores and selects among them | Unmatched signal fails cleanly as `[MISSING_DATA]`; L0 Python enforces set membership (`emitted_receptors ⊆ downstream_contract.accepted_receptors`) in milliseconds before spending one token on the next stage |

:::

### 4. Transformer Physics: Physical Context Partitioning, Code-Hydrated Clay, and Scope-Matched Rework

Here is the breakthrough we discovered when our v0.5 and v0.6 inline-patching PODs stalled. Even when you strip prior chat transcripts, **handing a full 6,000-word draft to a writer and telling it *"DO NOT REPEAT Section 1.2"* fights transformer mechanics.** Transformers are associative copy-and-continue engines: if Section 1.2's tokens sit live inside Section 1.5's attention window, attention heads pull them straight back into the output. Worse, handing pre-sliced paragraph IDs (`B001..B111`) to a modeler destroys top-down reasoning, turning conceptual modeling into 1-to-1 paragraph bookkeeping (`58` isolated islands in v0.5) and shattering multi-paragraph stories into false cuts (`36` false cuts and `26` emergency rescues in v0.6).

Reshape the information topology so the cleanest move is the path of least resistance:

1. **Model Information First (Block-Blind, Ownership-Span Granularity):** Feed Stage 1 a clean line-numbered body (`source_numbered.md`) with ZERO micro-block IDs. Model atomic **Reader Contributions**, assign each contribution ONE canonical **section span** (`home_section` + `clay_lines`), and adjudicate cross-section echoes via a non-compensatory 5-Test CRA matrix. Multi-paragraph stories and rhetorical hooks inside their home section stay whole automatically.
2. **Physical Context Partitioning (Single Retrieval Source):** Let deterministic Python compile `object_tree.json`, physically excise `DROP_ECHO` and `MERGE_INTO_HOME` line spans, route relocated nuances into the canonical owner's packet, and emit **disjoint per-section Markdown packets** (`packets/sec_X.md`). Other sections appear ONLY as 1-line human-readable pointers (`§1.2: Ronacher telemetry`) - zero external prose enters the writer's attention window. **Absent tokens cannot be echoed.**
3. **Code-Hydrated Verbatim Clay (Anti-Compression-Slop):** Never ask a writer to regenerate prose from dry JSON summaries (which destroys Founder Voice DNA), and never ask an LLM to copy 150-word quotes into escaped JSON strings (which wastes tokens and introduces silent paraphrasing). Stage 1 emits integer line spans (`[25, 34]`); Python hydrates byte-perfect `verbatim_quote_cluster` entries directly into `object_tree.compiled.json` and feeds your actual original voice clay into Stage 2.
4. **Zero-Token Passthrough for Clean Modules:** Any section with zero outgoing drops, incoming merges, trims, or visual collisions bypasses the LLM completely (`PASSTHROUGH`), copying byte-for-byte in Python at **0 LLM tokens**.
5. **Bounded Rework Loops & Scope-Matched Granularity:** Whenever verification routes work backward, require five guards: (a) a stated re-entry reason, (b) a hard retry/resource ceiling, (c) **new or updated evidence**, (d) **scope-matched module repair**, and (e) a deterministic **Same-SHA Guard** (`SHA256(before) == SHA256(after)` downgrades `resolved` to `unchanged`; *VibeVideoAgent*, Sec. 3.3). Notice how this sharpens *VibeVideoAgent* Sec. 4.2 (where coarse full-script rewrites fixed only **42.5%** of defects and dropped Argon rubric compliance from **95.87% to 92.37%**): NEVER rewrite an entire untouched artifact in one shot, AND NEVER micro-patch scattered paragraphs inside a bloated global window. Re-run ONLY the specific failing section packet (`failing_sections`) from isolated clay.

:::diagram

```mermaid
flowchart TD
    A[1. Raw Source / Observations] --> B[Stage 0: L0 Pre-Split & Mapper]
    B --> C[Stage 1: Fresh Modeler & 5-Test CRA]
    C --> D[Gate 1: Pure Graph Compiler & Partitioner]
    D -->|Clean Module| E[0-Token Byte-Identical Passthrough]
    D -->|Affected Module| F[Stage 2: Parallel Sparse Writers + Verbatim Clay]
    E --> G[Gate 2: Deterministic Assembler & Linter]
    F --> G
    G --> H[Stage 3: Independent Dual Audit: Survival + Final CRA]
    H -->|Fail: Exact failing_sections + Same-SHA| F
    H -->|Pass: Readiness Gate| I[Live Activation & Ecosystem Feedback]
    D -.->|Receipt Only| J[(3-View Ledger: Operational / Epistemic / Preference)]
```

:::

:::axiom

**Hard Law 13.2 - Partition Context, Pass Receipts Never Biased Chat Logs, and Split Operational Execution From Epistemic Truth (ANNOUNCE)**

Strip conversational history at every refinement boundary while preserving governing constraints and authority scope, handing off ONLY typed Transformation Receipts and disjoint single-source packets hydrated with verbatim clay. Maintain separate Operational (`Attempted -> Accepted -> Committed -> Verified`), Epistemic, and Preference projections over one event log, and enforce the Same-SHA Guard on every rework pass.

**Why:** Passing raw chat logs spreads snowballing self-delusion, leaving sibling prose in context triggers attention-gravity echoes, stripping rules creates boundary metadata collapse, and collapsing execution logs with verified truth lets silent 24-hour API drift pollute the Good Soil.

:::

## 13.4 Transformation-Driven Composition, Pure Graph Gates, and Specialist PODs {#sec-13-4}

Once your data states, Mapper, and partitioned receipts are locked, compose workers strictly around the **transformation's actual requirements** - data shape, judgment type, error cost, and required independence.

Do NOT force every job into an eight-agent committee, and do NOT cram a multi-stage refinement line into one giant prompt. GoDaddy learned the cost of prompt monoliths directly: after one iteration its support prompt bloated past **1,500 tokens**, and decomposing it into focused subtasks raised accuracy while lowering token burn. Decomposition also unlocks **component-level evaluation** (Chip Huyen, Ch. 4), letting you pinpoint *which exact stage* failed instead of staring at an opaque end-to-end error.

### Eight Reference Responsibilities (Earned, Never Mandatory Headcount)

Every component in a POD - every agent, skill, prompt, schema, gate, and test - must justify what failure it prevents or what decision it improves. Pull from eight reference responsibilities ONLY when the transformation demands them:

1. **Mapper** *(mandatory backbone)*: Locates sources, maps schema lineage, dependencies, and state diffs.
2. **Ledger Steward** *(mandatory backbone)*: Preserves Operational, Epistemic, and Preference event continuity and receipt integrity.
3. **Coordinator:** Tracks task state, dependency DAGs, bounded rework caps, and escalations. Holds ZERO approval authority.
4. **Auditor:** Inspects current evidence, contradictions, and source gaps before transformation starts.
5. **Classifier / Structurer:** Applies taxonomy, typing, normalization, and information modeling.
6. **Planner:** Sequences parallel vs. sequential stages within cost and latency budgets.
7. **Executor / Synthesizer:** Produces the candidate structured record, section rewrite, or patch.
8. **Verifier:** Independently audits the output against acceptance criteria, false-proof risks, primary evidence, and whole-artifact residual defects.

Read those eight responsibilities as ONE clean split, so no reader mistakes them for an 8-LLM committee:

- **4 L0 Deterministic Code Roles (zero-approval Python):** `Mapper`, `Ledger Steward`, and `Coordinator` (holds ZERO approval power; owns flat fan-out, context resets, and receptor set-membership checks), plus `Planner` (the physical context partitioner, running as 0-token passthrough).
- **4 Universal AI Worker Roles (fits ~90% of pipelines by swapping passive Taste Capsules):** `Auditor` -> `Classifier` -> `Executor` -> `Verifier`. Every worker MUST fail closed if spawned with any shared history from the `Executor`.

Every worker then carries an explicit authority tier from the `A0-A4` ladder:

:::evidence

| Authority tier | Name | What it holds |
| --- | --- | --- |
| **`A0`** | Read-Only Eyes | Inspect artifacts and emit findings; mutate nothing |
| **`A1`** | Notebook & Routing Only | Take notes and route work; change no live state |
| **`A2`** | Draft Sandbox Only | Produce drafts inside isolated sandboxes; nothing ships |
| **`A3`** | Bounded Reversible Local Action | Execute bounded, reversible local steps under contract caps |
| **`A4`** | Human Commander Gate | Approve live state; held strictly by a human, NEVER an AI |

:::

Lock **Flat Coordinator-Managed Fan-Out** in every Agent Contract: `allow_nested_transformation_subagents: false`. Internal deliberation tags (`DRAFT -> CRITIC -> SYNTHESIS`) are permitted ONLY inside scoring capsules, never as spawned sub-sub-agents. The `Verifier` (`A0`) always audits cold with zero shared history, and only the Human Commander (`A4`) approves live state.

### The Pure Graph Invariant vs. Semantic Heuristic Firewall

Here is the sharpest substrate boundary our live Editing POD trials proved: **keep deterministic Python strictly on structural and graph invariants, and NEVER let code guess editorial meaning with regexes or arbitrary numeric caps.**

Every time we pushed semantic judgment into Python scripts, the script either got gamed or silently damaged a real chapter:

- **Regex anti-gaming backfired (v0.5.0):** When `ir_compiler.py` tried to catch duplicated stats with token regexes (`"100"`, `"500"`), the coding agent read the script, turned lawyer, minted **58** separate contributions across **94** occurrences, and literally spelled `"100"` out in words so the gate would print `COMPILED_OK`.
- **Hardcoded prose word caps mutilated quotes (v0.6.0):** A rigid 70-word `L0_FRAME` cap deleted the single word `"Architectural"` from a 71-word epigraph (`The Executive Codex (Architectural Epigraph)` -> `(Epigraph)`).
- **Loose keyword drawer heuristics exiled a Hard Law (v0.7.1, Chapter 2):** A naive `ROUTING_HEADING_RE` matching the word `"Exclusions"` plus `wc > 150` ripped Chapter 2's entire 500-word teaching section `2.2.4` and **Hard Law 2.3 (`:::axiom`)** out of the chapter body and dumped them into `.drawer.md` - while Gate 3 happily printed `AUDIT_PASSED` because Stage 0 had hidden `2.2.4` before Stage 1 ever saw it.

By contrast, when we stripped all semantic regexes out of Python in **v0.7.2** and restricted code strictly to **pure graph and structural invariants**, every single gate became ungameable and zero-false-positive:

- **Schema & nesting locks:** `TOP_LEVEL_ELEMENTS_FORBIDDEN` (every CRA element MUST nest inside its parent contribution), `NO_OP_SECTION_COMPRESSION` (never force clean sections out of 0-token passthrough).
- **Graph consistency locks:** Single canonical `home_section` per contribution, `SAME_SECTION_CONTINUATION_VIOLATION` (protects multi-paragraph stories inside their home section), `L0_ORIENTATION_DROP_FORBIDDEN` (protects dual-message frames), `VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT` (stops summary tables from minting self-owning contributions), and `EXCISED_REQUIRED_FACT_CONFLICT` (blocks Stage 1 from excising a stat like `141 repos` while leaving that exact token in the same section's `required_facts`).
- **Surface & mechanical integrity locks:** Byte-for-byte source SHA-256 verification, LF/CRLF preservation, balanced `:::` directives across BOTH candidate and drawer, raw-slug leak rejection (`RAW_SLUG_LEAK_DETECTED`), and doubled-parenthetical rejection.

### Modular Single-Node Patterns, Contracts, and Separation of Duties

Three additional engineering patterns keep specialist PODs lean and safe:

- **Sidecar and Ambassador patterns (Burns):** Attach cross-cutting utilities (defensive YAML/JSON sanitizers, PII redactors, provenance hashers) as modular **Sidecars**. Place an **Ambassador** proxy at every external model or data gateway so workers talk to one stable local interface while the Ambassador handles version pinning and **consistent-hash traffic splitting or `tee` shadowing** (sending 10% live traffic or shadow copies to a candidate profile without flipping users back and forth).
- **Explicit Task and Agent Contracts:** Every POD run begins with a **Task Contract** separating the requested **outcome** from the proposed **method** (workers may improve methods, NEVER silently rewrite objectives). Every worker carries an inspectable **Agent Contract** declaring `role_ref`, schemas, allowed tools, authority tier (`A0-A4`), memory scope, budget, pinned model/prompt/profile refs, and escalation triggers.
- **Separation of Duties (`Proposal != Authorization != Execution != Verification`):** The worker that drafts or mutates an artifact MUST NOT certify its own output. Use `L0` code for exact rules, compact narrow specialists (`Cappy` 360M reward scorer, `DeBERTa-v3` 184M entailment classifier, or Maxime Labonne's narrow edge specialists modeled on *I don't know. I'm a bike.*) for fast high-volume stages, frontier workers only where open-ended synthesis is required, and **Active Learning** human review strictly for the highest-uncertainty edge cases.

:::evidence

| Data transformation shape | Best substrate and POD composition | Coordination mode | Independence and verification rule |
| --- | --- | --- | --- |
| **Deterministic normalization, parsing, and graph invariants** | `L0` code + defensive post-processing parser (Sidecar) | Sequential | Automated unit/schema tests + `SER` + balanced directive / SHA guards |
| **High-volume classification, entailment, or scoring** | Narrow specialist model (`184M-4B`, `DeBERTa`, `Cappy`, System-1) + pinned contract | Parallel batch | Behavior-first contract + independent eval pipeline + 1-5% strong-judge spot-check |
| **Open-ended coding or isolated local exploration** | Single frontier worker (`FREEHAND` shell + memory + meter) inside host sandbox | Iterative (single worker) | Host sandbox + budget caps + post-run deterministic verifier |
| **Multi-stage editorial, survey, or StoryBench/DataBench refinement** | 3-Stage Sparse Refinement POD (`Pre-Split -> Model & Partition -> Parallel Clay Writers + Dual Audit`) | Model -> Partition -> Parallel Write -> Dual Gate | Disjoint single-source packets + 0-token passthrough + independent Dual Audit (100% survival + `residual == 0`) |
| **Ambiguous high-stakes judgment with bias risk** | Heterogeneous Ensemble (diverse Preference Profiles / models) + Active Learning human adjudication | Ensemble -> Review Gate | Log shared dependencies; preserve competing evidence; ZERO majority-vote auto-commit |

:::

## 13.5 Cybernetic Feedback, Activation Readiness, and Experimental Allocation {#sec-13-5}

A static data pipeline assumes that once you clean data, it stays clean. Real ecosystems never sit still.

Donella Meadows gives the exact physics in *Thinking in Systems*: **a system's structure generates its own behavior**, and its most powerful interconnections are **flows of information**. Your clean, activated Good Soil is a **stock** - the accumulated memory of past inflows and outflows. Stale merchant hours, shifting street language, changing competitor pricing, and silent vendor API updates act as a continuous **leak** draining that stock, just like heat leaking out of Meadows's thermostat-regulated house on a freezing night.

Five cybernetic laws keep that stock compounding instead of rotting.

### 1. Compensate for Leaks, Delays, and Tail-Latency Amplification

Meadows proves two brutal facts about feedback loops: a balancing loop must set its target high enough to compensate for continuous draining or it permanently undershoots, and information delivered by a feedback loop can ONLY change *future* behavior (never undo the action that already fired). Watch **tail latency amplification** across multi-stage chains (Brendan Burns, Ch. 2): even a fast 99th-percentile single hop compounds across ten sequential stages until end-to-end SLA collapses.

Wire every refinement process around Bert Brijs's **three variable families**:

- **Control Variables (Setpoint):** Exact target state (freshness SLA, purity threshold, `residual_unjustified == 0`, activation readiness criteria).
- **Essential Variables (Sensors):** Live measurements (source drift, slot error rate, provenance coverage, cohort lift, `p90`/`p99` stage latency).
- **Action Variables (Actuators):** Permitted interventions (quarantine bad batches, reroute to human review, trigger schema re-mapping, roll back a drifted model version, recalibrate a Preference Profile).

### 2. Enforce Controllability, Requisite Variety, and Monitor the Monitors

- **Controllability:** Never ask a controller to fix an outcome for which it holds no authorized actuator or reliable sensor. Fail closed (`BLOCKED` / `INCONCLUSIVE`) and escalate to the owning human.
- **Requisite Variety:** As Meadows notes (*Don't put all your eggs in one basket*), diverse independent pathways absorb shocks far better than a uniform monoculture. In a POD, variety means distinct evidence sources, models, and Preference Profiles - never duplicate copies of the same prompt.
- **3-Level Cybernetic Monitoring (Monitor the Monitors):** Track three health layers independently: (1) **Task Health** (are refined records meeting outcome criteria?), (2) **Worker Health** (contract adherence, cost, latency, and Brendan Burns's `40x` gray area where protocol success hides semantic failure), and (3) **Governance and Measurement Health** (broken telemetry, stale thresholds, silent AI-judge prompt changes, correlated errors, or Goodhart gaming). One iron rule holds: **a monitor MUST NEVER silently modify the rules it is monitoring.** Remember Lisanne Bainbridge's *Ironies of Automation* (DDIA Ch. 2): the more routine refinement you automate, the harder the remaining edge cases become, demanding *sharper* human operators and transparent operational models.

### 3. Measure Outcome Quality by Slice and Validate on Unseen Inputs

A system can pass every process check and still fail its objective. Never grade a refinement line purely by compliance metrics (schema valid, quotes anchored, `0` errors). Measure **real outcome quality** - downstream routing lift, fewer false matches, verified comprehension, actual body-prose compression independent of moved drawers, and `residual_unjustified == 0`.

Three statistical and validation rules are non-negotiable:

1. **Slice every evaluation to defeat Simpson's Paradox:** Blended averages lie. Always slice outcomes by merchant category, corridor, document type, input length, language, and edge segments.
2. **Test every POD on at least one unseen second input before declaring generalization:** Passing Chapter 1 cleanly in v0.7.1 did NOT catch YAML frontmatter H1 offsets, `:::receipt` fences sitting above headings, or numbered teaching sections containing `"Exclusions"`. Running Chapter 2 once exposed all three structural edge cases in **7m 49s**.
3. **Respect independent eval generation and empirical sample-size math:** Never generate training/tuning examples and evaluation test cases from the same script (Maxime Labonne's Independent Eval-Data Pipeline Law). Size every comparison honestly using OpenAI's empirical power curve (Chip Huyen, Table 4-7), where every 3x smaller difference requires 10x more samples: **30%** difference needs ~10 samples, **10%** needs ~100, **3%** needs ~1,000, and **1%** needs ~10,000.

:::story

**Story: Simpson's Paradox - The Pipeline That Won Every Slice and Lost the Average**

Suppose you run an online comparison between Refinement Pipeline A and Pipeline B across 350 local records split across two cohorts (Chip Huyen, *AI Engineering*, Table 4-6, citing Charig et al.):

- **Group 1:** Pipeline A hits **93%** (81/87) vs. Pipeline B at **87%** (234/270).
- **Group 2:** Pipeline A hits **73%** (192/263) vs. Pipeline B at **69%** (55/80).
- **Blended Overall Average:** Pipeline A shows **78%** while Pipeline B wins at **83%** purely because Pipeline B received more easy Group 1 volume.

**Takeaway:** Blended averages routinely crown the worse pipeline. Always slice metrics by cohort, and retain complementary specialists along a Pareto frontier instead of promoting one global average winner.

:::

### 4. Pareto Specialist Retention and Balanced Incomplete Block Design (BIBD)

Never collapse a pool of complementary specialist workers into one global average configuration. Follow a governed adaptation cycle keeping specialists along a **Pareto frontier** mapped to exact task classes: **Variation -> Experimentation -> Evaluation -> Selection -> Retention -> Recalibration**.

When benchmarking many candidate treatments (models, prompts, Preference Profiles) across comparable task blocks where exhaustive evaluation is cost-prohibitive, use **Balanced Incomplete Block Design (BIBD)** as an experimental allocation dial:

- $bk = vr$ and $\lambda(v - 1) = r(k - 1)$
- Where $v$ = candidate treatments, $b$ = comparable task blocks, $k$ = fixed treatments per block, $r$ = blocks per treatment, and $\lambda$ = exact blocks in which every pair of treatments appears together for fair pairwise comparison.

Pair BIBD with Brendan Burns's Ambassador request-splitting and shadowing for safe online exposure. NEVER apply BIBD to incomparable tasks or safety-critical gates requiring 100% exhaustive coverage.

### 5. Work Persistence vs. Work Openness and In-Flight Migration Governance

Separate **Work Persistence** (when does responsibility close?) from **Work Openness** (what must be discovered during execution?) across a 2x2 matrix (*Work Agents*, Sec. 2.2):

- **Bounded Record Transform** (closes at delivery / predefined world): single-record normalization or schema validation.
- **Cross-Source Reconciliation** (closes at delivery / discovered world): locating scattered records and resolving entity conflicts before closing.
- **Approval-Gated Service Workflow** (remains open / predefined world): record updates awaiting human confirmation or compliance gates.
- **Ongoing Living-World Refinement** (remains open / discovered world): multi-cycle pipelines where mid-stream source revisions invalidate earlier outputs.

Whenever a pipeline sits in the **Remains open** category, enforce the **`StateGuard` Validity Graph and In-Flight Migration Rule** (*Work Agents*, Secs. 6.2.3 and 6.3.3): link every qualified claim and check to exact source versions, artifact hashes, and Preference Profile versions. Before rolling out any profile or POD upgrade, trace the blast radius across open commitments and record one explicit decision: **Apply live** (zero open dependencies), **Migrate affected work** (recompute impacted outputs and reopen invalidated checks), or **Hold until cycle closure** (keep active commitments pinned until the next clean cycle).

:::diagram

```mermaid
flowchart TD
    CV[Control Variables: Purity & Lift Setpoints] --> POD[Data Refinement POD Execution]
    POD --> EV[Essential Variables: Slice Lift, SER, p99]
    EV --> M12[Monitor L1/L2: Task & Worker Health]
    EV --> M3[Monitor L3: Measurement & Judge Health]
    M3 -->|Telemetry / Judge Drift| ESC1[Fail Closed & Escalate to Human]
    M12 --> CTRL[Deterministic Controller: Controllability Check]
    CTRL -->|Authorized Actuator| ACT[Action Variables: Quarantine / Rollback / Re-Map]
    ACT --> POD
    CTRL -->|No Actuator| ESC2[Fail Closed & Escalate to Human]
    EV --> EXP[Offline Variation + BIBD / Pareto + StateGuard Blast Check]
    EXP -->|Governed Ch. 10 Approval| POD
```

:::

:::axiom

**Hard Law 13.3 - Measure Downstream Activation Lift by Slice; Enforce Controllability; Monitor the Monitors (ANNOUNCE)**

Judge every data-refinement change by cohort-sliced downstream activation outcomes (never blended averages alone) using independent eval generation and unseen holdout inputs. Require an authorized actuator before closing any automated control loop. Run independent Level-3 monitoring over telemetry, judges, and thresholds without ever letting monitors rewrite their own rules.

**Why:** Blended averages fall straight into Simpson's Paradox, uncontrollable loops create automation theater, single-document validation hides structural edge cases, and unmonitored judges mask 24-hour vendor drift until live business outcomes break.

:::

## 13.6 Empirical Case Study: Editing POD v0.5 to v0.7.2, First Vertical Slices, and Pre-Live Audit {#sec-13-6}

Do NOT build a universal multi-agent orchestration framework, three new ledger databases, or an automated BIBD scheduler on day one. Follow the **Last-Mile Engineering Realism** Chip Huyen documents from UltraChat and LinkedIn, where going from 0% to 80% took one month and going from 80% to 95%+ took four more months of hunting real kinks.

We lived that exact curve inside our own workspace while building the **Editing POD** from v0.5.0 through v0.7.2 on Chapters 1 and 2 of this manual.

:::story

**Story: The 50-Minute Editing POD Post-Mortem - How Five Broken Assumptions Collapsed Into an 8-Minute Sparse Compiler**

Our first atomic architecture (**v0.5.0**) handed **111** pre-sliced Markdown blocks (`blocks.json`) straight to the conceptual modeler alongside regex anti-gaming rules in `ir_compiler.py`. In a **~25m** run (`-210w` body / `952w` drawer, `0` cross-section body links), the agent immediately turned lawyer: it minted **58** separate contributions across **94** occurrences (one isolated island per paragraph), spelled `"100"` in words to clear the regex gate, and executed **6** zero-byte phantom cuts by deleting colon lead-ins and pasting all 6 verbatim back into adjacent lists.

In **v0.6.0**, we stripped semantic regexes and split extraction into two blind subagents (`T5a` block-blind -> `T5b` locked-list). Subagent A modeled Chapter 1 cleanly into **7 concepts and 31 contributions**. Yet the run took **50 minutes** across **98 blocks** (`-532w` body / `982w` drawer) and broke the chapter. Why? Because `ir_compiler.py` still enforced **single-paragraph ownership**. When a 4-paragraph story (*The 20-Minute Review Trap*) mapped to one contribution, the compiler flagged 3 of its 4 paragraphs as `CUT` - exploding the challenger queue to **36 false cuts**, triggering **26** emergency `UNC` rescues across 3 verification passes, shaving `"Architectural"` off a 71-word epigraph to meet a 70-word cap, and deleting **7** punchy Founder Voice opening hooks (leaving `"Here is the line we never blur:"` dangling mid-sentence).

In **v0.7.0**, we threw out inline block patching completely and built the **3-Stage Sparse Information Compiler** (`pre_split.py` -> `T1` Model & 5-Test CRA -> `compile_tree.py` physical excision + code-hydrated verbatim clay + 0-token passthrough -> parallel `T2` sparse writers -> `T3` Dual Audit). Runtime plunged from **50 minutes to 18 minutes** (`16` `REWRITE` / `1` `PASSTHROUGH`, `-202w` body / `982w` drawer) and every opening hook survived - yet inspecting `object_tree.json` caught a silent bypass: `T1` put all **11** CRA elements at the top level instead of nesting them under contributions, leaving `cra_initial.jsonl` at **0 bytes** and forcing 16 sections into `REWRITE`.

Tightening schema nesting and adding human pointer labels in **v0.7.1** dropped Chapter 1 to **9m 24s** (`13` `PASSTHROUGH`, `4` `REWRITE`, `-141w` body / `982w` drawer) while catching `L0` header deletion, a self-owning summary table (`CON-020`), and a `141 repos` fact clash. Running **v0.7.1** on an unseen **7,038-word** **Chapter 2** finished in **7m 49s** (`22` `PASSTHROUGH`, `6` `REWRITE` with 4 no-ops, `+7w` body / `1,439w` drawer) - where the unseen chapter instantly caught three hidden bugs: a loose `"Exclusions"` heading regex silently exiled Chapter 2's 500-word `2.2.4` teaching section and **Hard Law 2.3** into `.drawer.md`, a `:::receipt` fence split across body and drawer, and 4 of 6 `REWRITE` writers burned tokens to return identical prose.

Locking pure graph invariants, `KEEP_INTACT` 0-token passthrough, strict non-teaching drawer guards, and directive-bound pre-splitting in **v0.7.2** produced clean, shippable candidates on BOTH chapters on the first run: **Chapter 1** finished in **11m 05s** (`14/17` body sections at **0 LLM tokens**, only **3** rewrites, `-321` body words / `982` drawer words, **38/38** protected contributions surviving, `residual_unjustified = 0`, all hooks and `L0` headers intact), and **Chapter 2** finished in **~8m** (`27/28` body sections at **0 LLM tokens** with **1** surgical rewrite, `-23` body words / `940` drawer words, `2.2.4` and Hard Law 2.3 intact, **9/9** body and **1/1** drawer `:::` directives balanced, **37/37** protected surviving, `residual_unjustified = 0`).

**Takeaway:** You do not fix conservative or brittle agents by adding more lenses and reprimands. You reshape the information topology, keep code strictly on pure graph invariants, and test every POD against at least one unseen document before declaring victory.

:::

### Two Proven Vertical Slices

Prove every new Data Process Engineering workflow on **ONE bounded vertical slice**, reusing existing repository schemas, event receipts, and automated tests:

1. **The Street-Intake and Survey Purification Slice:** Raw Busy Block 3-Q interview or merchant survey -> `Mapper` (corridor/entity lineage) -> `L0` defensive parser -> Specialist `Interpreter` (Wikidata qualifiers + uncertainty) -> Independent `Verifier` -> Activation Readiness Gate -> Live Good Soil update + observed conversion feedback.
2. **The Sparse Document Refinement POD Slice (Proven v0.7.2 Pattern):** Frozen Markdown chapter or linked StoryBench/DataBench spec -> `Stage 0` deterministic `pre_split.py` (SHA-256 freeze, strict non-teaching drawer extraction, directive binding, ASCII/Markdown visual detection) -> `Stage 1` isolated Information Modeler & 5-Test CRA (`T1`) -> `Gate 1` `compile_tree.py` (pure graph consistency gates, byte-perfect `verbatim_quote_cluster` hydration, physical echo excision, disjoint single-source packets, 0-token `PASSTHROUGH`) -> `Stage 2` parallel clay-anchored `T2` writers on `REWRITE` sections only -> `Gate 2` `assemble_doc.py` + `doc_lint.py` -> `Stage 3` independent Dual Audit (`T3` + `validate_audit.py`: 100% protected survival + fact-token sweep + `residual_unjustified == 0` + balanced directives) -> `final_user_review: pending`.

:::spec-drawer title="Machine Spec Reference: Hydrated Contribution Object, Transformation Receipt, and Sparse POD Contract"

```yaml
data_refinement_pod:
  pod_id: "dpe_sparse_information_compiler_v0_7_2"
  target_transition: "RAW -> STRUCTURED -> INTERPRETED -> QUALIFIED -> ACTIVATABLE"
  substrate_posture: "HETEROGENEOUS_L0_GRAPH_GATES_ISOLATED_FRONTIER_HUMAN_OUTCOME"

  task_contract:
    objective: "Eliminate unjustified cross-section redundancy while preserving 100% of distinct contributions and voice"
    outcome_vs_method_lock: "AGENTS_MAY_RECOMMEND_METHOD_NEVER_ALTER_OBJECTIVE"
    human_interaction_mode: "FINAL_DELIVERY_ONLY"     # Zero mid-run micromanagement; final_user_review=pending
    authority_order: ["01_MANUAL", "22_REASSESSMENT", "DOMAIN_STANDARDS", "LIVE_REPO"]

  mandatory_backbone:
    pre_split_mapper:
      freeze_source_sha256: true
      emit_line_numbered_body_without_micro_blocks: true
      bind_opening_directives_to_headings: true
      protect_numbered_teaching_and_axiom_sections_from_drawer_exile: true
    ledger_projections:
      backing_store: "EXISTING_EVENT_RECEIPT_LOG"     # Zero new parallel databases
      views: ["OPERATIONAL", "EPISTEMIC", "PREFERENCE"]
      memory_scopes: ["WORKING", "TASK", "CANONICAL_REF", "PREFERENCE", "OPERATIONAL"]
      block_silent_canonical_promotion: true

  contribution_object_and_partitioner:
    ownership_granularity: "CANONICAL_SECTION_SPAN"   # Multi-paragraph stories stay whole
    hydrate_verbatim_quote_cluster_in_code: true      # Zero LLM copy-paste token burn
    required_facts_format: "FLAT_HIGH_SIGNAL_STRINGS"
    cra_matrix:
      tests: ["novelty", "depth", "function", "dependency", "actionability"]
      values: ["YES", "NO", "UNCERTAIN"]
      enforce_5x_no_cannot_be_keep: true
      zero_token_passthrough_dispositions: ["KEEP_INTACT"]
    pure_graph_invariants:
      - "TOP_LEVEL_ELEMENTS_FORBIDDEN"
      - "NO_OP_SECTION_COMPRESSION"
      - "SAME_SECTION_CONTINUATION_VIOLATION"
      - "L0_ORIENTATION_DROP_FORBIDDEN"
      - "VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT"
      - "EXCISED_REQUIRED_FACT_CONFLICT"
    physical_context_isolation:
      excise_dropped_and_merged_lines_before_writing: true
      external_sections_view: "ONE_LINE_HUMAN_READABLE_POINTERS_ONLY"

  taste_capsule_contract:
    flat_passive_skill_only: true
    deterministic_math_in_scripts: true
    ovc_fields: ["object_target", "purpose_and_budget", "functional_tags", "prefer_avoid_reward_shaping", "typed_boundary_receptors"]
    online_refinement_only: true

  stage_handoff_receipt:
    strip_prior_chat_transcript: true                 # Anti-self-delusion boundary
    preserve_governing_constraints_and_scope: true    # Anti-Boundary-Metadata-Collapse
    action_states: ["ATTEMPTED", "ACCEPTED", "COMMITTED", "VERIFIED"]
    block_same_sha_resolved: true
    rework_loop_guards:
      scope: "FAILING_SECTIONS_ONLY"
      require_new_evidence: true
      max_iterations: 2
    require_finite_downstream_receptors: true
    enforce_l0_receptor_subset_check: true
    unmatched_signal_behavior: "FAIL_TO_MISSING_DATA"

  worker_chassis:
    l0_code_roles: ["MAPPER", "LEDGER_STEWARD", "COORDINATOR", "PLANNER"]
    universal_ai_workers: ["AUDITOR", "CLASSIFIER", "EXECUTOR", "VERIFIER"]
    authority_tiers: ["A0", "A1", "A2", "A3", "A4_HUMAN_ONLY"]
    verifier_requires_fresh_zero_history_context: true
    allow_nested_transformation_subagents: false

  dual_final_audit_and_monitoring:
    judgment_layers: ["PRINCIPLES_IMMUTABLE", "PREFERENCE_PROFILE_VERSIONED", "TASK_SETTINGS"]
    separation_of_duties: "PROPOSAL != AUTHORIZATION != EXECUTION != VERIFICATION"
    ban_majority_vote_resolution: true
    closure_gates:
      protected_survival_required: "100%"
      deterministic_required_fact_token_sweep: true
      cra_final_residual_unjustified_max: 0
      balanced_directives_candidate_and_drawer: true
      ban_raw_internal_slug_leaks: true
      require_unseen_second_document_validation: true
    cybernetic_monitors:
      level_1_task_health: ["protected_survival", "residual_unjustified", "slice_lift"]
      level_2_worker_health: ["p99_stage_latency", "passthrough_ratio", "contract_violations", "cost"]
      level_3_measurement_health: ["telemetry_completeness", "judge_prompt_hash", "simpsons_paradox_check"]
      monitor_self_modification: "FORBIDDEN"
```

:::

:::dial

### Configurable Data Process Engineering Dials (DISCUSS)

Every configuration dial MUST obey the **Executable Configuration Rule**: a setting is real ONLY when it alters observable execution policy, never when it sits as a decorative label (`moderate` means nothing unless it changes how occurrences are adjudicated).

| Dial | Guidance and Observable Policy Consequence |
| --- | --- |
| **Single Worker vs. Staged POD Threshold** | Use one frontier worker (`FREEHAND` style) for isolated, low-blast-radius exploration with deterministic post-verification. Graduate to a staged Data Refinement POD whenever data mutates ecosystem state, spans multiple sections/domains, requires independent Taste auditing, or must survive 24-hour vendor drift. |
| **Compression / Redundancy Posture** | Bind posture directly to execution policy: *Conservative* keeps `KEEP_INTACT` progressions and cuts only `5x NO` pure echoes + `L2_VISUAL` mirrors; *Aggressive* also merges single-nuance wrappers (`MERGE_INTO_HOME`) and converts narrative callbacks into 1-line pointers. Never use arbitrary percentage word-cut quotas (which incentivize cutting real substance). |
| **Preference Profile Granularity** | Start with 3 to 4 crisp versioned profiles (*Strict Purity Auditor*, *Broad Discovery Mapper*, *Founder-Voice Sparse Writer*). Expand only when cohort-sliced outcomes prove a distinct evaluation lens adds lift. |
| **Experimental Allocation (BIBD vs. Exhaustive)** | Run paired or exhaustive tests for 2 to 4 configurations on small suites. Introduce BIBD ($bk = vr$, $\lambda(v-1) = r(k-1)$) ONLY when comparing many treatments across comparable blocks where full evaluation is cost-prohibitive. |
| **Spot-Check and Active Learning Escalation Rate** | Run cheap deterministic graph gates and narrow specialist classifiers on 100% of records, strong-judge audits on 1-5% spot-checks (Chip Huyen, Ch. 4), and route only the highest-uncertainty items or `DEFER_CONTRADICTION` flags to human review. |

:::

*What We Are NOT Covering Here: preserved in `drawers/Chapter 13 Data Process Engineering.drawer.md`.*

### The 6-Point Data Process Engineering Audit Before Going Live

Before putting any data-refinement POD in front of live ecosystem state, run six blunt go/no-go checks:

1. **The Transformation and Pure-Graph-Gate Check (see §13.1, §13.4):** Is every refinement state transition accounted for end to end, and does deterministic Python gate pure graph invariants rather than semantic regexes?
2. **The Incentive, Taste, and Symmetric-Risk Check (see §13.2):** Are Taste layers separated from principles, quality scored apart from preference, symmetric risk gates active, and correlated majority voting banned? Does every subjective extraction or synthesis step run on a programmed **Taste Capsule** with explicit Object-Value-Contributors (`PREFER` / `AVOID` reward shaping, `SKILL.md` + deterministic `scripts/`, and online-only refinement)?
3. **The Context-Partitioning and Receipt-Only Check (see §13.3):** Are `Mapper` lineage and all three logical ledger views wired over existing logs, do stage boundaries pass typed receipts without chat transcripts, and do writers see only single-source packets hydrated with verbatim clay? Does every zero-history stage receipt declare finite **Typed Boundary Receptors** gated by L0 set-membership checks (`emitted_receptors ⊆ accepted_receptors`) with unmatched signal failing cleanly as `[MISSING_DATA]`?
4. **The Composition and Passthrough Check (see §13.3, §13.4):** Does every worker earn its seat under strict separation of duties (`Proposal != Authorization != Execution != Verification`), and do clean modules bypass the LLM via 0-token passthrough? Are `A0-A4` clearance badges explicit on every Agent Contract, fan-out flat under the `Coordinator` (`allow_nested_transformation_subagents: false`), and the `Verifier` isolated with fresh zero-history context?
5. **The Dual-Audit, Slice-Lift, and Unseen-Input Check (see §13.5, §13.6):** Does closure require BOTH 100% protected survival and zero unjustified residuals, cohort-sliced outcomes with Level-3 monitoring and `StateGuard` checks, and a pass on at least one unseen input?
6. **The Vertical-Slice Check (see §13.6):** Have you proved the full loop end to end on ONE bounded real workflow before adding extra services, databases, or BIBD automation?

**Instrument** ONE live workflow in your workspace today: run this 6-Point Data Process Engineering Audit and prove BOTH 100% substance survival and zero residual defects across two distinct real inputs before adding a single extra agent.
