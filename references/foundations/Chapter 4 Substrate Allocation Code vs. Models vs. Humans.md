# Chapter 4: Substrate Allocation: Code vs. Models vs. Humans

*Master Principles Manual · Chapter 4 · Standards layer · Status: Draft ready for review*

> **Overview**
>
> Hand an engineer a powerful language model and watch what happens on week one. Everything starts looking like a prompt problem.
>
> Pricing math? Throw it in the prompt. Access permissions? Write a strict rule in the system prompt. Database state transitions? Let the agent figure out which table to touch. Irreversible deletes? Ask the model nicely to be careful.
>
> Six weeks later, the system hallucinates a discount, leaks data across an unauthorized boundary, burns through an API budget in an infinite loop, or wipes a folder clean because someone typed “clean this up.” Nothing failed because the model was too small. Everything failed because we assigned the wrong job to the wrong **substrate**. This chapter locks down the exact routing rules separating what belongs in deterministic **code**, what belongs in bounded **models**, and what stays permanently in **human** hands.
>
> **Scan headline:** Put Language at the Edge. Lock Authority in Code.
>
> **Main message:** A language model only predicts tokens; it has zero memory, zero judgment, and zero right to own hard state or permissions. Every real system splits work across three substrates: deterministic code enforces math, schemas, budgets, and policy; bounded models handle messy language and scoped decisions at the edge; and humans permanently own intent, irreversible gates, and final accountability.

## 4.1 Language at the Edge, Authority Through Contracts

Start from first principles. Do not build on marketing metaphors.

At the API level, a large language model is a stateless function that takes a sequence of tokens and estimates a probability distribution over the next token. That is it. It has no memory, no filesystem, no clock, and no ability to touch the real world. When a model outputs text saying `search("Front Row")`, it has **not** searched anything; those words only become an action when external application code reads them and executes a real function.

Tejas Kumar strips the entire field down to two sentences: **the model only generates language; the harness does literally everything else.**

That single split draws the sharpest architectural boundary in modern software:

- **Language lives at the edge:** turning messy human requests into structured intent, reading unstructured documents, weighing ambiguous inputs, proposing which tool to call next, and drafting human-readable explanations.
- **Authority lives in contracts:** validating inputs against strict schemas, checking who is allowed to touch which resource, executing math and state mutations, enforcing token and step budgets, and logging every change to an immutable audit trail.

The moment a model’s output can trigger a tool call, language stops being harmless text and becomes part of the control plane. One fluent sentence can turn into a shell command, a database query, a wire transfer, or a message sent under your company’s name.

That is why Eden Marco draws a steel wall between telling a model the rules and actually enforcing them: **a system prompt tells the model what the policy is; deterministic code is what enforces it for the system.** The model must never be able to talk its way around enforcement, rewrite a boundary, or route around a gate, no matter how cleverly a user or an untrusted web page prompts it.

### The Assistance (RLHF) vs. Automation Divide

Why do smart engineering teams keep violating this wall? Because they confuse **assistance** with **automation**.

Diogo Almeida, co-creator of ChatGPT, InstructGPT, GPT-4, and RLHF, exposes the exact fracture splitting modern AI. How can frontier models crack Millennium Prize math problems yet remain useless at basic accounting or reliably running a fast-food drive-through?

The answer sits inside the acronym itself. Roughly 100% of mainstream LLMs today are trained with Reinforcement Learning from Human Feedback (RLHF). We literally put the human in the loop as the training target; that is what the “HF” stands for. Every RLHF model is tuned for **assistance**: pleasing a human reader sitting in front of a screen. Even coding chat agents live inside that assistance era.

That reward shape carries a fatal hidden tax when you try to run real software behind the scenes:

- **Preference over calibration:** Because human raters penalize obvious uncertainty and reward smooth answers, RLHF models collapse probability modes, turn sycophantic, and sound equally confident whether they are right or hallucinating.
- **The Einstein / Mr. Bean trap:** As Almeida puts it, a chat-tuned LLM gives you “Einstein 95% of the time, but Mr. Bean 5% of the time.” If your software cannot tell which one just answered, you cannot automate anything with real business stakes.
- **Refusals as runtime crashes:** When a chat model refuses a weird input with “I’m sorry, I cannot read DNA.py,” a human user shrugs and reprompts. Inside a background code dependency, a stochastic refusal is a fatal type error.
- **Externalized error costs:** That unreliability is the root of AI slop. Companies refuse to let chat models take decisions that cost the company money, so they dump the error cost onto customers instead.

**Automation** obeys opposite physics. In automation, pleasing a human reader has nothing to do with doing the job. You want calibrated, narrow decisions running silently in the background where **code is the consumer**, because code is the language of automation. That is why Governed Evolution locks down a constitutional rule across every loop: **model output is never authority.** A classifier, decision model, ranker, or LLM produces an assessment or a probability score; deterministic application code and explicit policy decide what action is permitted.

This is also the exact line between a **chain** and an **agent**. In a chain, the developer hard-codes the entire control flow: what runs first, what runs second, what runs last. In an agent, you hand the “what happens next” decision to the model. Handing control flow to a probabilistic model buys flexibility on messy tasks, and it immediately creates risk on stable ones. Never hand control flow to an agent when a deterministic chain already solves the job cleanly.

> **Hard Law 4.1: Language Proposes, Contracts Dispose** *(Announce)*
>
> Language models may interpret messy inputs, score ambiguity, and propose structured actions at the system edge, but **only** deterministic code contracts may validate schemas, enforce permissions, execute math, mutate durable state, or authorize external side effects. Model output is never authority.
>
> **Why:** Chat-tuned models are trained to please humans with plausible next tokens rather than verify truth or obey policy. Putting authority inside a prompt turns production operations into an unguarded bet against prompt injection, sycophancy, and random drift.

## 4.2 The 60-Second Acceptance Predicate Test and the No-LLM Catalog

Before you wire up an agent, write a prompt, or import a framework, stop and run the **60-Second Acceptance Predicate Test**.

Look at the task on your desk and ask one blunt question: **Can I write down a finite, machine-checkable condition (Φ) in sixty seconds that cleanly separates PASS from FAIL?**

If the answer is **no**, if “good” means “looks reasonable when I squint at it,” **stop**. Do not build an autonomous agent around a vague wish. Redesign the task until the acceptance predicate is finite and verifiable, or keep the model strictly in advisory draft mode (`L1`) where a human reads and decides every single time.

Once you have a finite predicate Φ, run **Oracle Solvability** first: prove that a deterministic reference solution or fixture passes your own acceptance test before you ever grade an agent against it. If your test harness cannot pass a clean reference fixture, your harness is broken, not the model.

### Deterministic Before Probabilistic

Next, apply the single highest-leverage filter in substrate design: **Deterministic Before Probabilistic.** Plain code owns every exact condition, arithmetic calculation, permission boundary, threshold check, and schema validation. You introduce a model only where classification, ambiguity resolution, ranking, forecasting, or synthesis delivers measured lift over a deterministic baseline.

That discipline eliminates the biggest source of wasted tokens and silent bugs in AI engineering: **the No-LLM Catalog.**

There is a whole class of tasks that should never be executed by a language model, even when a frontier model looks like it gets them right ninety percent of the time. Ninety percent accuracy on hard state or money math is a disaster.

Keep these five categories locked permanently inside deterministic code:

1. **Arithmetic, pricing, splits, and ledger math.** Never let an LLM calculate a discount, sum an invoice, or compute a percentage split. In Eden Marco’s e-commerce agent, even a simple tiered discount (`bronze = 5%`, `silver = 12%`, `gold = 23%`) is ripped out of the model and offloaded to a dedicated Python function (`apply_discount`) explicitly because LLMs are unreliable at arithmetic.
2. **Authorization, identity, and policy enforcement.** Permissions cannot live inside prose instructions. Every tool call must be evaluated by deterministic policy code checking the requesting user’s identity, the task scope, the exact arguments, and the target resource.
3. **Hard budgets, loop caps, and timeouts.** Never ask a model to “stop after a few tries.” Without code-level stop limits, models run away in infinite loops burning compute and cash. Tejas Kumar enforces hard constants directly in `guardrails.ts` (maximum 25 steps per task and maximum 300,000 combined input/output tokens), counted and halted deterministically by the harness.
4. **Schema validation, parsing, and type casting.** Never trust free-form text parsing in production when structured contracts exist. Before function calling matured, early ReAct loops parsed raw text with regular expressions and broke the moment a model dropped a single colon or passed `"1299.99"` as a string instead of a `float`. Force outputs through typed Pydantic models (`BaseModel`), native `ProviderStrategy` structured output, or schema-enforced `ToolStrategy` contracts so invalid shapes fail loudly before touching downstream code.
5. **Sandboxing, path boundaries, and network egress.** File access restrictions (allowing writes only under `/research/` and denying everywhere else), short-lived credentials, resource limits, and default-deny network egress must be enforced by the runtime environment and external control plane.

### System-1 Atomic Question Discipline

What happens when a workflow clears the No-LLM Catalog and genuinely needs semantic judgment inside software?

Do not stuff fifteen branching business policies into one sprawling system prompt and pray the model obeys every clause. Diogo Almeida calls monolithic system messages “disgusting global variables” where you dump all state and instructions at once, pray nothing drops out from context rot, and then bolt on a second giant LLM to check whether the first one behaved.

Instead, treat machine-native **System-1 decision models** (such as TypeSafe `Jev`, Cloudflare `Clef`, or Liquid AI `d1`) as a **fourth semantic logic gate** alongside `>`, `<`, and `=`. Pass structured JSON state rather than messy prose templates, break every judgment down into its smallest semantic unit, and bind each atomic question directly to typed programming primitives:

| Primitive | Programming equivalent | What it does |
| --- | --- | --- |
| `Choice` | Enum / switch-match | Routes cleanly among explicitly defined discrete options instead of parsing free-form text or fragile tool calls. |
| `Noul` | Continuous Bernoulli boolean / `if` gate | Returns a calibrated probability for a yes/no condition so your application code sets the exact action threshold. |
| `Score` | Thresholding / sorting | Ranks or scores candidates numerically against explicit criteria. |

Combine those narrow, atomic answers inside deterministic application code. Want to enforce complex refusal or moderation rules? Do not ask one vague question like “Should I refuse this?” Ask separate, explicit, testable atomic questions for each policy condition, log the exact threshold in code, and turn every edge-case bug into a permanent unit test that context rot can never erase.

Two statistical guardrails keep System-1 calls honest. **Probability and confidence are not correctness.** Preserve full probability distributions whenever exposed instead of throwing away everything except the winning label, and calibrate thresholds strictly against real workflow labels. And never multiply probabilities across separate questions as if they were statistically independent without proving independence.

> **Story: The Hallucinated Gold Discount**
>
> In Eden Marco’s raw ReAct workshop, he gave a language model a simple retail question: “What is the price of a laptop after applying a gold discount?”
>
> Without a hard stop sequence (`\nObservation`) halting generation before the tool ran, the model did not wait for reality. It smoothly typed out an entire fake transaction on its own: it invented a $1,000 price for the laptop, invented a 10% discount instead of the catalog’s real 23% gold tier, and confidently delivered a final answer of $900. Every word looked crisp. Every single number was fiction.
>
> **Takeaway:** Never let a language model simulate truth or calculate numbers when a deterministic tool owns the record. Cut the model off at the action boundary, execute the real lookup and math in code, and feed the exact verified observation back into the loop.

### The Three Substrates at a Glance

See §4.1 through §4.5 for the full substrate split: where deterministic code rules, where bounded models work, and where human ownership never leaves the room.

## 4.3 Life-Cycle Break-Even and Adaptive Formalism

Now let’s dodge the opposite mistake.

If throwing an LLM at everything is reckless slop, trying to hand-code every fuzzy edge case in rigid `if/then` branches on day one is slow paralysis. You need a clean rule for **when** a job belongs in a frontier prompt, **when** it belongs in a fast System-1 or small specialist model, and **when** it must be compiled downward into code.

That rule has three linked gears: the **Life-Cycle Break-Even Rule**, **Small Specialists vs. Giant Generalists**, and **Adaptive Formalism**.

### 1. The Life-Cycle Break-Even Rule

Every recurring capability in a real product travels down a predictable maturity curve:

1. **Stage 1: Exploration (flexible model edge).** You do not yet know every phrasing, edge case, or exception the street will throw at you. Writing 400 brittle regex rules today would waste a week and break tomorrow. Put a bounded model at the edge inside a strict sandbox, log every trace, and watch real inputs arrive.
2. **Stage 2: Pattern lock (typed contracts, System-1, and small specialists).** After real runs accumulate, 80% of the inputs cluster into repeatable shapes. Stop letting a giant reasoning model improvise from scratch every time. Lock outputs into strict Pydantic schemas, decompose branching checks into narrow System-1 decision calls (`Choice`, `Noul`, `Score`), or graduate narrow high-volume extraction and tool-use steps to compact specialist models.
3. **Stage 3: Break-even compilation (pure deterministic code, `L0`).** The moment a workflow rule stabilizes **and** its recurring token cost, latency, or failure risk exceeds the one-time engineering cost of writing a deterministic function, **compile it down to code.** Delete the prompt branch. Replace it with a 20-line tested function that runs in milliseconds for $0.00 forever.

Think of frontier LLMs as **scaffolding for discovery and permanent adapters for messy language**, never as permanent crutches for stable business logic.

### 2. Small Task-Specific Specialists vs. Giant Generalists

Even inside Substrate 2, defaulting every call to a trillion-parameter cloud generalist wastes money, leaks latency, and breaks offline reliability.

Maxime Labonne, Head of Pre-Training at Liquid AI, defines three hard physics that separate compact models (350M to 24B parameters, such as the LFM2 and LFM2.5 families) from giant cloud chatbots:

- **Memory-bound:** Fixed edge hardware limits raw knowledge capacity, so stuffing encyclopedic trivia into weights is a losing game.
- **Task-specific:** Narrowing post-training and SFT to concrete jobs (structured data extraction, bounded function calling, or local classification) turns a tiny model into a razor-sharp production workhorse.
- **Latency-sensitive:** Gated short-convolution hybrid architectures deliver high throughput directly on local CPUs, phones, and vehicles without cloud round trips.

Pair a small specialist model with deterministic tools (such as web search, catalog lookup, or Python execution) and its memory limit stops mattering. Why pay a giant frontier model to retrieve a fact a tool already owns? Meanwhile, small local models unlock three deployment zones cloud frontier models cannot touch cleanly: reliable **offline operation**, strict **privacy** for regulated finance or healthcare data, and ultra-low **real-time latency**.

Just respect their exact ceiling. Force a small model onto deep multi-hop reasoning past its capacity and it falls into **doom loops**, repeating the same phrase endlessly without reaching an answer. Labonne’s team measured doom-loop rates over 50% on Qwen 3.5 0.8B in reasoning mode, and had to pair on-policy DPO with RLVR and n-gram repetition penalties to drive LFM2.5 1.2B Thinking down from a 15-16% mid-training doom-loop rate to near zero. Diogo Almeida flags the parallel boundary for System-1 decision models: they dominate single-hop semantic branching, while multi-hop reasoning degrades monotonically as hops pile up. Route single-hop decisions and narrow extraction to System-1 or small specialists; reserve System-2 frontier models strictly for multi-hop reasoning; and keep hard step caps in code regardless.

> **Story: “I Don’t Know. I’m a Bike.”**
>
> At a Liquid AI hackathon, a developer mounted a phone on a bicycle running a small local vision-language model paired with text-to-speech so the rider could ask what sat ahead on the road.
>
> The developer intentionally fine-tuned the model to be narrow instead of encyclopedic. Point it at a stop sign and ask what it sees? Zero lecture on traffic engineering history. It replied: “It’s a stop sign. You should stop.” Ask it to explain the Transformer architecture? Zero confident hallucination. It answered: “I don’t know. I’m a bike.”
>
> **Takeaway:** Real operational workflows rarely need a trillion-parameter know-it-all. They need fast, calibrated, deliberately narrow precision for the exact job in front of them, paired with honest abstention outside that boundary.

### 3. Adaptive Formalism

Not every task deserves a heavyweight harness. Eden Marco makes this distinction unmistakable in his taxonomy of shallow versus deep agents: **shallow and deep are a spectrum, not a rigid ideology, and the right architecture is strictly task-dependent.**

- **Low blast radius + short horizon.** Answering a grounded two-step lookup or formatting a local draft needs only a lightweight loop, clean tool schemas, and a step cap. Do not wrap a 10-second job in five subagents and an enterprise orchestration cluster.
- **High blast radius or long horizon.** Implementing multi-file software changes, investigating a large corpus, touching customer records, or running multi-hour operations faces completely different pressures: growing history, partial failures, changing plans, delayed human decisions, and huge intermediate artifacts. Here, informal prompting collapses. You must step up formalism: explicit structured planning (`write_todos`), isolated subagents, virtualized filesystems for intermediate state, strict security boundaries, and repeated-run `pass^k` verification.

> **Hard Law 4.2: Compile Repeated Patterns Downward, Scale Formalism to Blast Radius** *(Announce)*
>
> Never keep a high-frequency deterministic rule trapped inside an expensive LLM prompt past its break-even point. Never pay a giant frontier model for a narrow single-hop task a System-1 or small specialist model solves reliably. Never run a high-blast-radius or long-horizon workflow on an informal shallow loop.
>
> **Why:** Leaving stable logic in frontier prompts bleeds tokens, adds latency, and invites random variance forever, while running high-stakes workflows without formal contracts invites silent failure chains.

## 4.4 Action Ontology, Tool Risk Classes (R0-R4), and Autonomy Levels (L0-L5)

To route work cleanly between code, models, and humans, you cannot talk in vague labels like “smart agent” or “safe tool.” You need a crisp **Action Ontology** that every Architect and every coding agent reads identically.

Start with Eden Marco’s **Three Pillars of Agent Risk**: three questions every agent must answer cleanly before anyone even opens its system prompt.

1. **READ: What can it see?** Customer data, source code, tickets, email, internal docs, secrets, memory, and traces.
2. **DECIDE: Who can influence it?** Direct users, retrieved documents, web pages, tool descriptions, skills, plug-ins, MCP servers, and persisted memory.
3. **ACT: What can it do?** Create, move, edit, or delete files; send messages; execute code; publish content; spend money; change access; or delegate to another agent.

The danger explodes where all three touch without hard walls: sensitive data plus untrusted external content plus powerful actions. OWASP’s 2026 Agentic Top 10 catalogs the exact failures that follow when those boundaries blur:

- **ASI02 (Tool Misuse):** using an approved tool on the wrong target.
- **ASI03 (Identity and Privilege Abuse):** crossing boundaries with overly broad credentials.
- **ASI05 (Unexpected Code Execution):** letting natural language hit a shell without containment.
- **ASI10 (Rogue Agents):** operating outside intended scope.

Critically, **risk is defined by exact arguments and scope, not just the tool name.** Calling a database tool to “read one customer invoice” and calling the exact same tool to “read every customer invoice” sit in completely different risk classes.

To make substrate routing deterministic, every tool and action in our architecture maps to one of five **Tool Risk Classes (R0-R4)**, one of six bounded **Autonomy Levels (L0-L5)**, and one of five **Proportionate Authority Tiers (A0-A4)**.

### The Five Tool Risk Classes (R0-R4)

| Class | Definition | Description |
| --- | --- | --- |
| `R0` | Pure compute and stateless public read | Deterministic math (`apply_discount`), local formatting, schema validation, read-only lookup of public non-sensitive catalogs. Zero state change. Zero secret exposure. |
| `R1` | Scoped internal read | Reading specific files inside an approved repo (`read_file` with pagination), searching workspace docs (`grep`/`glob`), or querying one user-authorized record. Zero state change, bounded data visibility. |
| `R2` | Reversible sandboxed write | Writing intermediate notes to a virtualized in-memory state filesystem (where nothing touches host disk), drafting content in a staging branch, or running isolated read/write code inside a disposable sandbox container. Fully reversible with zero external impact. |
| `R3` | External side effect or bounded spend | Calling paid external APIs, sending a draft or message to an internal channel, mutating non-destructive application records, or executing scoped shell commands (`bash`) inside a sandboxed environment. Leaves traces outside the local memory state. |
| `R4` | Irreversible, destructive, or privileged action | Deleting repositories or `.git`, force-pushing code, publishing public customer-facing copy, transferring money, modifying access permissions, touching secrets, or writing to production billing and ledgers. Cannot be cleanly undone. |

### The Six Bounded Autonomy Levels (L0-L5) and Authority Tiers (A0-A4)

| Level | Authority tier | Description |
| --- | --- | --- |
| `L0` | n/a | **Pure deterministic code.** No LLM in the execution path. 100% deterministic, unit-tested, auditable code. Default choice for the entire No-LLM Catalog. |
| `L1` | `A0 Observe` / `A1 Recommend` | **Advisory only.** Model reads `R0-R1` inputs and captures evidence or drafts ranked recommendations. Zero tool writes. Human reviews and executes manually. |
| `L2` | `A0-A1` | **Read-only grounded loop.** Model runs a bounded tool-calling loop over `R0-R1` read tools (such as search or file inspection) to assemble grounded answers with source receipts. Cannot write or execute side effects. |
| `L3` | `A2 Prepare` | **Sandboxed draft and propose.** Model reads `R0-R1` context and generates versioned `R2` staging artifacts, candidate patches, or staged configs inside a virtualized filesystem or isolated branch without applying them live. A deterministic check and/or human review promotes any artifact out of staging. |
| `L4` | `A3 Approved Execution` | **Gated bounded execution.** Model executes multi-step `R2-R3` tasks inside strict step/token budgets and path permissions, or runs previously human-authorized, bounded, reversible changes, hitting a hard deterministic `askFirst` permission gate before **any** destructive `R3/R4` call runs. |
| `L5` | `A4 Policy-Bounded Automation` | **Fully audited bounded autonomy.** High-confidence, narrowly scoped, pre-authorized low-risk workflows cleared through strict `pass^k` evals, running with short-lived task-scoped credentials, default-deny egress, hard deterministic limits, immutable audit trails, and instant kill-switch containment. |

### Crawl-Walk-Run Human-in-the-Loop Graduation

No new workflow starts at `L5` / `A4`. Every agentic capability earns autonomy step by step across three disciplined graduation gates:

1. **Crawl (`L1-L2` | `A0 Observe` to `A1 Recommend`):** Shadow mode and human-executed drafts. The model inspects grounded `R0-R1` inputs, outputs typed recommendations or System-1 scores, and logs traces while a human executes every action. You verify the acceptance predicate (Φ), discover messy street exceptions, and collect real workflow labels with zero blast radius.
2. **Walk (`L3-L4` | `A2 Prepare` to `A3 Approved Execution`):** Sandboxed staging and gated side effects. The model writes reversible `R2` artifacts or runs bounded `R3` steps behind explicit human sign-off, calibrated confidence thresholds, and strict budgets. Every manual override or edge-case failure turns into a deterministic test or a narrower atomic check.
3. **Run (`L5` | `A4 Policy-Bounded Automation`):** Earned only after sustained `TESTED` and `PRODUCTION_OBSERVED` stability, verified `pass^k` reliability, and low override rates inside hard deterministic caps. Even in Run mode, `R4` irreversible actions **never** graduate past a hard human gate.

### Risk Class, Autonomy, and Authority: The Matrix

| Risk class | Exact scope and reversibility | Max default autonomy and authority | Mandatory code / human gate | Concrete examples from reference stack |
| --- | --- | --- | --- | --- |
| `R0` | Stateless math / public read; zero mutation | `L0` (code) or `L2` (`A0-A1`) | Schema and type validation | `apply_discount`, `get_product_price`, pure calculation helpers |
| `R1` | Scoped internal read; zero mutation | `L2-L5` (`A0-A4`) | User-scoped identity + path allowlist + output truncation (`fit()`) | `read_file(limit=100)`, `glob`, `grep`, reading one scoped invoice |
| `R2` | Reversible write inside virtual state or sandbox | `L3-L5` (`A2-A4`) | Path-based write rules (for example, `/research/` only) + budget counter | Deep Agents virtualized `/notes/` state, `write_todos`, staged candidate patches |
| `R3` | External API call, bounded spend, or sandboxed shell | `L4` (`A3`), or `L5` (`A4`) if `pass^k` cleared | Argument-level authorization + step/token budget + egress allowlist | Scoped `bash`, external search/API mutations, policy-bounded retries and queue routing |
| `R4` | Irreversible delete, push, payment, auth change, public send | `L4` (`A3`, gated only). **Never** unapproved `L5`/`A4` | Hard deterministic `askFirst` human consent + explicit rollback/audit receipt | `rm -rf` / deleting `.git`, `git push`, ledger transfers, changing permissions |

### Privilege Narrows at Every Hop

One structural rule binds every hop from user to target database: **privilege must narrow at every hop.**

- The requesting human passes scoped authority to the agent. The agent receives no more privilege than the user and that single task require.
- A skill receives only the tools and data needed for its one job.
- A subagent starts with a *replacement*, reduced capability set (never blindly inheriting parent tools) plus a hard deadline.
- An MCP server receives only the minimum payload for one call.
- The downstream target system still runs its own independent authorization check regardless.

Never run agents on a broad shared service account. A shared bot account erases who asked, why they asked, and where the boundary sat.

### Substrate Routing Flow

Run every incoming task through this sequence:

1. **Is there a finite predicate Φ you can write in 60 seconds?** If no, **stop**: redesign the task or keep it at `L1` advisory only.
2. **Is deterministic code sufficient?** If yes, build it as `L0` pure deterministic code.
3. **Is the remaining semantic work single-hop or multi-hop?**
   - Single-hop / narrow: use a System-1 or small specialist model with typed primitives.
   - Multi-hop / messy: use a bounded System-2 harness with budget caps.
4. **What is the tool risk class (R0-R4)?**
   - `R0-R2` (reversible): graduate Crawl (`L1-L3`), then Walk, then Run (`L5`/`A4`).
   - `R3` (bounded side effect): `L4`/`A3` gated, or `L5`/`A4` once `pass^k` is cleared.
   - `R4` (irreversible or privileged): hard-coded `askFirst`, then a mandatory human gate.

## 4.5 Where Humans Stay Permanent Owners (and Why L6+ Is Banned)

Let’s kill a lazy Silicon Valley fantasy right now.

Some builders talk as if human involvement is a temporary embarrassment: training wheels you peel off the moment models get ten percent smarter.

**Wrong.**

As the Dual-Bench architecture makes plain, a formal model is an explicit representation of meaning, and it is never proof that the meaning itself is right. In any system that touches real businesses, real money, real neighborhoods, or real codebases, humans hold **four permanent seats** that no language model can ever safely replace:

1. **Intent, worldview, and explicit exclusions.** A model cannot decide what your company stands for, which customers matter most, which moral trade-offs hold, or which profitable shortcuts you refuse to take. As Eden Marco shows with system prompt design, stating what an agent is *not* is the most load-bearing boundary of all, and only a human Architect can draw it. No automated loop may silently rewrite governing principles, domain definitions, or core invariants as a side effect of tuning.
2. **Irreversible external consent (`R4` gates).** Tejas Kumar states this as a universal law across coding, computer use, and finance: **before a harness takes any step that cannot be undone, it must yield to the user.** Deleting `.git`, pushing production code, transferring funds, modifying permissions, or publishing public commitments belongs permanently behind a hard human gate.
3. **Contested exceptions, low confidence, and ambiguity.** When a hard field is missing, evidence contradicts itself, a calibrated confidence score lands in the uncertain middle (such as detecting sarcasm from a VIP customer), an unfamiliar failure pattern surfaces, or a permission gate returns “The person said no,” the machine stops guessing and yields cleanly to the human with one crisp question.
4. **Accountability and the kill switch.** Eden Marco asks the single sharpest audit question in agent engineering: **six months from now, can you prove which specific human, through which agent, using which delegated authority, actually caused this action?** And if an agent goes sideways right now, who holds the authority to pause it, revoke its credentials, quarantine a compromised skill, and halt scheduled work immediately, without waiting for a deployment cycle? A model cannot sit in court, apologize to a Business Owner, or hold a kill switch. A human owns that seat permanently.

> **Hard Law 4.3: Hard Ban on Unbounded L6+ Autonomy** *(Announce)*
>
> Every agentic workflow in our architecture is strictly bounded between `L0` and `L5` (mapped cleanly to `A0-A4` proportionate authority tiers). Unbounded `L6+` autonomy is permanently forbidden. That includes agents with open-ended self-modification of permissions or principles, unbudgeted infinite loops, unapproved `R4` actions, shared god-mode credentials, and missing kill switches.
>
> **Why:** Autonomy without a hard ceiling, narrowed hop-by-hop privilege, and deterministic containment converts one indirect prompt injection or model hallucination into catastrophic, unrecoverable blast radius.

### Configurable Substrate and Allocation Dials (Discuss)

These are discussion points, not hard laws. Tune them to the work in front of you.

| Dial | Options |
| --- | --- |
| **Model tier and deployment target per edge task** | Choose among hosted System-2 frontier models (multi-hop reasoning and native `ProviderStrategy` structured output), System-1 decision APIs (fast, calibrated `Choice`/`Noul`/`Score` branching), and local open-weights or compact edge specialists (350M-24B models via Ollama or on-device runtimes for offline reliability, low latency, and strict privacy). Keep model IDs pinned in one registry and re-evaluate on every version or provider swap rather than assuming parity. |
| **Confidence and human-escalation thresholds** | Tune `Noul` / probability cutoff bands per workflow against real labeled examples so high-confidence routine calls execute cleanly while uncertain edge cases escalate automatically to a human reviewer. |
| **Step and token budget thresholds** | Tune hard loop ceilings (for example, 25 steps / 300k tokens for interactive coding vs. tighter caps for quick lookups or small reasoning models prone to doom loops) to fit task complexity while staying well below provider pricing cliffs. |
| **Sandbox and virtual filesystem backing store** | Keep the exact same file tool interface (`ls`, `read_file`, `write_file`, `edit_file`, `glob`, `grep`) while dialing the underlying backing store from ephemeral in-memory run state for quick tasks up to isolated containers or durable cloud stores (such as Firestore or DynamoDB) with strict path permissions for long-horizon jobs. |

*What We Are Not Covering Here: preserved in `drawers/Chapter 4 Substrate Allocation Code vs. Models vs. Humans.drawer.md`.*

### Machine Spec Reference: Substrate Routing and Authority Policy Contract

```yaml
# Illustrative Layer-3 contract shape (verify exact schema in packages/ca_contracts/)
action_id: "billing.apply_tier_discount"
substrate: "L0_DETERMINISTIC_CODE"   # L0_DETERMINISTIC_CODE | SYSTEM_1_DECISION | SMALL_SPECIALIST | SYSTEM_2_FRONTIER | HUMAN_ONLY
risk_class: "R0"                     # R0 | R1 | R2 | R3 | R4
autonomy_ceiling: "L0"               # L0 | L1 | L2 | L3 | L4 | L5 (L6+ rejected by validator)
authority_tier: "A4"                 # A0 | A1 | A2 | A3 | A4
graduation_stage: "RUN"              # CRAWL | WALK | RUN
acceptance_predicate_ref: "tests/test_discounts.py::test_gold_23_pct"
oracle_fixture_verified: true
model_pin: null                      # Required non-null pinned ID/version if substrate != L0_DETERMINISTIC_CODE
requires_human_gate: false           # Mandatory true for all R4 actions; enforced in deterministic runtime code
max_steps: 1
max_tokens: 0
```

## 4.6 The Substrate Audit Before You Wire Another Agent

Before you build your next workflow, add a new tool, or approve an agent PR, run five fast checks across the design in under sixty seconds:

1. **Acceptance check:** Confirm you can write a machine-checkable acceptance predicate in sixty seconds before wiring an agent (see §4.2).
2. **Deterministic first:** Move everything covered by the No-LLM Catalog out of prompts and into plain code before touching a model (see §4.2, Deterministic Before Probabilistic).
3. **System-1 and specialist split:** Decompose sprawling prompts into atomic System-1 decisions and route single-hop work to compact specialists instead of giant generalists (see System-1 Atomic Question Discipline; §4.3.2).
4. **Matrix, graduation, and hop narrowing:** Lock every tool to its Risk Class, Autonomy, and Authority ceiling in the matrix, start new workflows at Crawl, and narrow privilege at every hop (see §4.4).
5. **Human ownership and R4 gates:** Keep hard human gates on every R4 irreversible action, intent boundary, contested exception, and kill switch (see §4.5).

**Your move:** Pull one stable calculation, validation rule, or permission check out of an active prompt in your workspace today. Compile it down into tested `L0` deterministic code. Then tag every remaining tool in your registry with its exact `R0-R4` Risk Class, `L0-L5` Autonomy ceiling, and `A0-A4` Authority Tier before moving to Chapter 5.
