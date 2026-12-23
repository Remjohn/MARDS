---
title: "Chapter 7: Execution and Workshop Craft"
section_id: "ch-7-execution-and-workshop-craft"
pillar: "Master Principles Manual - Chapter 7 (Execution and Workshop Craft)"
layer: "Standards"
status: "DRAFT_READY_FOR_REVIEW"
voice_register: "TTT-05 Truth-Teller"
---

# Chapter 7: Execution and Workshop Craft {#ch-7-execution-and-workshop-craft}

:::context
A clean architecture diagram means nothing the moment real execution hits a dropped packet, a fifteen-second garbage-collection pause, a rate-limited API, or a coding agent that rewrites half a repository and stalls.

That is where most AI prototypes quietly die. They look brilliant in a three-minute screen recording where the network never blinks, the model guesses right on try one, and nobody asks what happens when the same write fires twice. Put that script in front of real customers and one network timeout double-charges a card, corrupts a live workspace, or floods a local Business Owner's inbox with twelve duplicate alerts.

**Scan Headline:** Prove craft in the atelier before you ever turn on a factory.

**Main Message:** Reliable execution keeps messy exploration off live state, runs agent code inside a locked sandbox with zero row-by-row database abuse, defaults to a Modular Monolith, and assumes every worker will crash, pause, or replay. Never scale a workflow into an unattended factory until its retries are idempotent, its zombies are fenced off, its trials pass deterministic simulation, and its outbound traffic sits behind hard rate caps.
:::

## 7.1 Workshop Before Factory: Earn the Right to Automate {#sec-7-1-workshop-before-factory}

Everyone wants to talk about autonomous software factories. Lights-out pipelines. Fleets of agents shipping features while the founders sleep.

Stop and look at the actual physics first.

Armin Ronacher, building and running the `pi` coding agent across a full year of real engineering work, draws a sharper line: **build the atelier or workshop BEFORE you build the software factory**. Think of a master craftsman bringing CNC machines, 3D printers, and serious power tools into a studio. Those tools do not exist to flood the world with cheap plastic trinkets. They exist to raise the ambition and structural quality of what one skilled builder can produce.

Look at the hard telemetry from Ronacher's own `pi` sessions across a year of frontier model upgrades, where the core harness toolset itself barely changed at all:

- **P90 task duration** jumped from roughly **2.5 minutes** (on Opus 4.6) to **14 minutes and longer** on newer models, even with zero changes to the underlying `pi` harness.
- **Active agent runtime** climbed on an exponential curve from less than one working day to **many times a full working day**.
- **Human prompt rate stayed flat** at roughly **120 to 190 prompts per day**.
- **Project sprawl exploded while maintenance stayed flat:** Ronacher started **141 new Git repositories** over the year, yet the count of projects he actively committed to for more than five days and kept returning to stayed flat at **10 to 15 projects**.

Read those last two numbers again. Agent compute scaled exponentially. Human attention did not budge an inch.

Ronacher shares a revealing data point from a friend who built a fully automated open-source repository: incoming issues triggered an agent that reviewed, committed, and pushed fixes with zero human involvement. What happened? The owner turned it OFF. Once he stopped touching the project, he stopped caring about it and wanted his tokens back for work that actually mattered.

Human attention is the fixed pacing constraint of software craft. Ignore that constraint and three structural diseases infect your codebase fast.

### Disease 1: The "Simpson Car" and the Skill Gap

Coding agents are trained and rewarded to complete the immediate prompt. Hand an agent a feature request and it will bolt that feature onto the chassis until the test passes. It does not care whether the tenth commit turns your clean architecture into a bloated "Simpson car" of welded-on parts where internal complexity explodes.

That is why Ronacher separates **True Skill** from **Agent Skill**. He and his son use the exact same coding agent harness on a shared codebase, yet the quality gap between their pull requests is unmistakable because his son is not yet an experienced software engineer. Knowing *when to push back* against an agent and say, "No, that is the wrong abstraction," requires real engineering judgment.

And because high-volume agent commits mean you can no longer read every single line of generated code by hand, Ronacher built a deliberate comprehension hook into his workshop: around **70% of a session trajectory**, right before verification, he prompts the agent to emit a concise executive summary and clean typeset HTML page explaining what it built and why. You keep comprehension anchored in your own head before you ever hit merge.

### Disease 2: *Wildwuchs* (Uncontrolled Software Growth)

In German, there is a blunt word for what happens when agents can spin up custom code on demand: ***Wildwuchs*** (uncontrolled growth).

Writing focused code with fewer external dependencies is a genuine gift of modern agents. Yet uncontrolled reinvention breaks interoperability. Ronacher points to a crafted `tar` archive that different `tar` implementations parse in conflicting ways, and warns of a world where everyone generates their own private Photoshop clone that cannot open anyone else's file format.

Standards, open protocols, and shared file formats are hard because getting humans to agree on contracts is hard. Do not let a fast coding agent fork your way into incompatible islands. In the workshop, you enforce explicit schemas and canonical interfaces so components compose cleanly instead of mutating into isolated weeds.

### Disease 3: Premature Microservices and Distributed Monoliths

The worst form of premature factory thinking happens at the service-topology layer. A small team starts a brand-new product and immediately splits it into twelve microservices because "if we succeed, we will need to scale".

Sam Newman destroys that reflex in *Building Microservices* (2nd Edition). Microservices are not the goal; they *buy you options* at a steep operational price. For a small team or an evolving domain, paying the "microservice tax" burns precious human bandwidth on deployment plumbing, distributed tracing, network latency, and cross-service data consistency before your domain boundaries have even stabilized. Worse, when boundaries are drawn poorly around weak information hiding, you do not get microservices. You build a **Distributed Monolith**: multiple networked services that still have to be deployed in lock-step, giving you every downside of a distributed system AND every downside of a monolith with none of the upsides of either.

Newman's verdict is blunt: **start with a Modular Monolith as the sensible default**. Package your code inside a single deployable process divided into strict domain modules with strong cohesion ("code that changes together, stays together") and loose coupling behind explicit boundaries, just as Shopify did at massive scale. Martin Kleppmann reinforces the exact same physics from the storage side: a single modern machine can handle an enormous workload, so if you can avoid opening Pandora's box of multi-node distribution, keep execution on a single node as long as possible.

:::story
**The Repo-Sprawl Trap and the SnapCI Merge-Back**

Two teams hit the exact same wall from opposite directions. First, watch ThoughtWorks' SnapCI team, documented by Sam Newman. The engineers had already built Go-CD, an on-premises continuous delivery tool, so they felt confident enough to split SnapCI into microservices on day one. Within months, subtle domain differences proved their early boundaries wrong. Simple product changes rippled across multiple services at brutal coordination cost. Their fix? They merged the microservices BACK into a single monolith and ran it that way for a full year until real usage revealed where the true, stable seams belonged.

Now pair that with Ronacher's repo sprawl (see §7.1, Workshop Before Factory). And remember the mouthwash bottling factory analogy from earlier workshop craft: a bottling factory pours thousands of bottles an hour without flooding the floor only because every deterministic harness underneath proved itself cold and boring by hand first.

**Takeaway:** Speed without stable boundaries multiplies cleanup debt. Earn your seams inside a Modular Monolith workshop before you ever split a service or scale a factory line.
:::

:::axiom
**Hard Law 7.1: Workshop Before Factory, Modular Monolith Before Microservices.** Never promote an agent workflow to unattended, scheduled, or parallel factory execution until it has survived hands-on workshop runs, locked deterministic failure containment, and passed repeatable offline evals (`pass^k`). Default every new system to a Modular Monolith with strict module boundaries; split out networked services only when observed delivery contention, data isolation (such as Red-Zone PCI/PII separation), or scaling limits prove the single process is no longer enough.

*Why:* Scaling an untested agent loop across ten workers or splitting an immature domain across ten services does not create velocity. It multiplies corrupted state, *Wildwuchs*, and cross-service lock-step deployments by ten.
:::

## 7.2 The Two-Channel Protocol: `M_explore` vs. `M_commit` {#sec-7-2-two-channel-protocol}

Half the avoidable disasters in agent engineering trace back to one structural mistake: **letting an agent explore and mutate live reality through the same channel**.

Think about what real engineering exploration looks like. An agent searches dead ends. It reads files that turn out to be noise. It tests a hypothesis that fails on step four. It drafts a refactor just to see which unit tests break. Exploration is messy by nature. It MUST stay cheap, fast, reversible, and physically incapable of damaging live state.

Commitment is the exact opposite. Writing to a production database, merging code onto `main`, publishing live copy to a Business Owner, or moving money requires a narrow, typed, audited gate. When an exploring loop holds direct write access to live files or production endpoints, one hallucinated guess or one indirect prompt injection turns into permanent damage.

Workshop craft therefore enforces a physical wall between two execution channels:

1. **Channel 1: `M_explore` (Read, Simulate, and Draft in Isolation).** Scoped to `R0`, `R1`, and reversible `R2` tool risk classes, the agent inspects symbols, queries read-only views, runs sandboxed scripts, and writes working drafts strictly inside an isolated virtual filesystem, scratch container, or ephemeral git worktree. Nothing on `M_explore` can touch host disk, mutate production records, or send an external message. If an exploratory branch turns into garbage, you throw it away at ZERO cleanup cost.
2. **Channel 2: `M_commit` (Typed, Gated, Audited Mutation).** Execution crosses into `M_commit` ONLY after exploration converges on a verified trial artifact. Reserved for scoped `R3` external mutations and human-gated `R4` irreversible commits, every write passes deterministic schema validation, argument-level authorization, a live-state freshness check, an idempotency key check, and, for any irreversible `R4` action, an explicit human consent gate (`askFirst`) before touching live reality. Only verified diffs, post-state hashes, and immutable audit receipts persist.

This same separation prevents what Sam Newman calls **Content Coupling** (pathological coupling), where an upstream component reaches directly into another module's internal database tables and mutates state while bypassing validation rules. In a disciplined execution stack, `M_commit` treats every mutation as a *request* that the owning boundary can validate and reject if an invariant would break.

:::story
**Virtual State vs. Live Disk**

Look at two real agent runs carried forward from our workshop reference stack.

In an early unguarded coding-agent loop, exploration and host shell writes shared one open channel. One casual joke prompt about cleaning up an obsolete project invoked `bash`, and the live working folder vanished on stage.

Compare that with a state-backed virtual filesystem run inside a Deep Agent harness. The agent wrote `/notes/planning.md`, `/notes/subagents.md`, `/notes/filesystem.md`, and synthesized `/summary.md` across multiple turns. When the session finished, how many files had changed on the developer's actual laptop disk? **Zero**. Every draft lived inside isolated virtual state until a deliberate promotion gate decided what earned permanence.

**Takeaway:** Keep messy thinking in `M_explore` where mistakes cost nothing. Cross into `M_commit` only through narrow, typed, verified gates.
:::

## 7.3 Sandboxed Code Mode, Bash Craft, and Surgical Navigation {#sec-7-3-sandboxed-code-mode-and-surgical-navigation}

Once you separate exploration from commitment, three mechanical problems hit every automation engineer on day one:

1. How do you let a model run real scripts and compose multi-step work without handing it the keys to your host OS?
2. How do you keep an agent from burning 50,000 tokens dumping entire source files into context?
3. How do you stop a coding agent from writing naive row-by-row loops that bring your database or partner APIs to their knees?

Three concrete workshop disciplines solve all three.

### 1. Bash Craft and Sandboxed Code Mode

Watch what frontier coding models actually choose when left to their own devices. Armin Ronacher's `pi` usage telemetry reveals a clear emergent shift: **present-day models reach for `bash` far more often than any other specialized tool**, even when the harness configuration never changed. Why? Because a shell plus composable CLI tools lets the model chain filters, inspect diffs, and verify hypotheses in one fluid motion.

Yet raw `bash` alone hits two walls. First, uncontained shell access on a host machine triggers OWASP **ASI05 (Unexpected Code Execution)** the moment a hidden prompt injection or buggy script runs `rm -rf` or exfiltrates `.env` secrets. Second, when a workflow needs to orchestrate sub-agents, iterate across thousands of records, or call non-LLM classifier models, pushing every individual tool call back and forth through the LLM's context window wastes huge amounts of tokens and latency.

Enter **Sandboxed Code Mode**, credited by Ronacher to Cloudflare and now emerging across harnesses like `pi` and Codex. Instead of stuffing thousands of JSON tool definitions and dozens of noisy tool round-trips into the context ledger, the harness gives the agent a locked execution runtime (JavaScript or Python alongside `bash`) where tool calls execute *inside code* and return only compact, truncated output (`fit()`) to context.

Look at the real operational leverage Ronacher documents for Code Mode: suppose you need to triage **3,000 incoming customer support requests** and decide whether each item requires a coding agent, a customer follow-up, or closure. Pushing 3,000 items sequentially through a frontier LLM takes hours and burns cash. With Code Mode, the agent writes an on-demand workflow script inside the sandbox where every `if` branch invokes a fast, cheap, non-LLM classifier/decision model (paying no active KV-cache penalty) and crunches through all 3,000 issues in a fraction of the time.

Never confuse "sandboxed" with running Python inside a local subfolder. A real execution sandbox enforces **four non-negotiable steel walls** outside the model's reach:

- **Scoped filesystem:** Explicit path allowlists (writes allowed strictly inside `/scratch/` or an ephemeral workspace; host disk unreachable).
- **Short-lived task credentials:** Zero static `.env` files, host SSH keys, or broad cloud tokens mounted into the container.
- **Hard resource caps:** Strict CPU, RAM, disk, and wall-clock timeouts so an accidental `while True:` loop dies cleanly in seconds.
- **Default-deny network egress:** Zero outbound internet, cloud metadata endpoint, or internal VPC access unless a single domain is explicitly allowlisted for that task.

### 2. Surgical Navigation (Single AST `jump` and Paginated Windows)

Now watch what happens when an undisciplined agent explores a repository without navigation rules. It runs `cat` on four 800-line files in sequence, floods 60,000 tokens with boilerplate imports, loses the thread of the original bug, and starts inventing function signatures.

Strong engineers do not read a codebase top to bottom like a novel. Neither should an agent. Pair `bash` craft with strict structural navigation:

- **Single AST `jump`:** When locating a class, function, schema, or contract across a repository, resolve the symbol through an Abstract Syntax Tree (AST) or structural symbol index in **one direct jump** to `(file_path, start_line, end_line)` rather than blindly grepping ten directories.
- **Specialized read/edit primitives:** Prefer structured `read_file`, `edit_file`, `glob`, and `grep` tools over brittle raw `cat` and `sed` shell hacks when inspecting and patching source code.
- **Paginated windowing (`limit=100`):** Inspect bounded line slices with `offset` and `limit` instead of dumping entire files into the attention ledger; read a full file only immediately before a surgical edit.

### 3. Banning `RBAR` Loops During Coding-Agent Trials

Here is the silent performance killer that slips past almost every "the unit test passed!" coding-agent review: **`RBAR` (Row-By-Agonizing-Row) loops**.

Ask a coding agent to sync 5,000 local business listings, reconcile 2,000 invoice rows, or enrich 1,000 records across a service boundary. Because an LLM thinks imperatively one line at a time, its default instinct is to fetch a list of IDs and wrap an individual `SELECT`, `UPDATE`, or HTTP `POST` call inside a `for` loop. On a 5-row unit test fixture in SQLite, that loop finishes in 3 milliseconds and turns the CI badge green.

In production, it collapses the system.

Sam Newman lays out the exact physics in *Building Microservices* Chapter 3: **in-process calls are NOT like inter-process calls**. Inside one process, the compiler can inline calls and pass memory pointers; running 1,000 local method calls is practically free. Across a network or database socket, EVERY single call must serialize a payload, pay milliseconds of network round-trip latency, occupy a connection pool slot, and deserialize a response. Turning 1,000 operations into 1,000 sequential inter-process round trips creates brutal latency spikes, database lock contention, and exhausted connection pools. Kleppmann highlights the same bottleneck in *Designing Data-Intensive Applications* (2nd Edition) Chapter 8: interactive client-server round trips stall throughput because the database spends its time waiting on the network between individual statements.

Your workshop trial harness must catch and **hard-ban `RBAR` loops BEFORE code ever leaves `M_explore`**:

- **Set-based SQL over application loops:** Reject any agent diff that runs `SELECT` or `UPDATE` inside a Python or TypeScript loop over records; force single set-based SQL statements, batch `INSERT ... VALUES`, or bulk `UNNEST`/CTE upserts instead.
- **Batched API and classifier dispatch:** Inside Sandboxed Code Mode, chunk external API calls and classifier evaluations into explicit bounded batches rather than firing 3,000 sequential synchronous HTTP requests.
- **Query-count assertions in workshop trials:** Instrument trial tests with a hard query-count ceiling (an N+1 detector) so an agent that hides 500 database queries inside a 500-item fixture fails the trial automatically, even if the functional output looks right.

(Full SQL hygiene rules, `EXPLAIN ANALYZE` verification, and PostgreSQL indexing checklists live in **Chapter 12** under One-Fact-One-Home.)

:::axiom
**Hard Law 7.2: Contain Every Script, Navigate by Structure, Ban RBAR Loops.** Every agent-generated script or shell command must execute inside a four-wall sandbox (scoped paths, short-lived credentials, hard resource caps, default-deny egress). Codebase exploration must use structural AST jumps and paginated reads (`limit=100`) instead of full-file dumping. Every coding-agent trial must enforce N+1 query-count ceilings and reject Row-By-Agonizing-Row (`RBAR`) database or network loops before promotion to `M_commit`.

*Why:* Uncontained shells turn indirect injections into host compromise (ASI05), blind file dumps rot context, and `RBAR` loops pass toy 5-row tests only to lock up production databases and exhaust connection pools under real load.
:::

## 7.4 Durable Execution: Workflows, Activities, Idempotency, Fencing, and Sagas {#sec-7-4-durable-execution-and-sagas}

Now confront the hardest truth in distributed systems engineering: **everything outside a single function call will eventually fail mid-flight**.

Coda Hale's famous field list in *DDIA* (2nd Edition) Chapter 9 puts it plainly: rack power cycles, switch failures, long-lived network partitions, and a driver smashing a Ford pickup truck into a data center's HVAC system. At smaller scale, your laptop lid closes mid-run, Wi-Fi drops during an API call, a container hits an OOM kill, or a Business Owner takes six hours to answer an `askFirst` approval while your worker restarts.

Armin Ronacher nails the operational shift this creates for modern agents. When an agent task took **2 minutes**, babysitting it and typing "please continue" after a crash was annoying but survivable. When P90 tasks run **14+ minutes** or overnight across thousands of issues, an in-memory `while` loop is a toy. Worse, inference providers offer major discounts for **flex scheduling**, where minutes can pass with zero tokens arriving. If your harness keeps a live agent process and a running container burning compute while waiting on flex tokens or human approval, you bleed money doing nothing.

You need **durable execution** and **durable suspension**: workflows that survive crashes, pause cleanly to disk (suspending BOTH the agent state and its sandbox), and resume hours later without corrupting live state.

Four concrete mechanical primitives make execution durable.

### 1. Strict Workflow-Activity Separation and Deterministic Replay

Martin Kleppmann details how durable execution engines like **Temporal** and **Restate** deliver *exactly-once workflow semantics* in *DDIA* (2nd Edition) Chapter 5. They log every activity invocation and state transition to durable storage like a write-ahead log (WAL). If a worker crashes on step nine of twelve, a new worker replays the workflow log from step one: instead of re-running completed external calls from steps one through eight, the runtime injects the previously recorded results and resumes live execution right at step nine.

That magic only holds if you obey **three strict rules** from *DDIA* Chapter 5:

- **Split deterministic orchestrators from non-deterministic activities:** The workflow function owns control flow, step ordering, timers, and human pause points. Every messy external boundary (LLM inference, sandbox execution, third-party HTTP API, database write) lives inside an **activity** with explicit timeouts (such as `start_to_close_timeout`) and bounded retries.
- **Ban raw nondeterminism inside workflow code:** Calling a raw random number generator or reading the system wall-clock (`NOW()`) directly inside workflow orchestration breaks replay because the replayed execution will take a different branch than the original run. Use the engine's deterministic clock/random APIs and run static analysis (such as Temporal's `workflowcheck`) to block nondeterministic leaks before deployment.
- **Version workflows instead of mutating in-flight code:** Because replay expects the exact same sequence of logged calls in the exact same order, reordering two activity calls in an active workflow definition causes undefined behavior. Deploy new workflow logic as a separate version so in-flight runs finish on the old version while new runs start on the new one.

### 2. Idempotency Keys on Every External Write

Here is the trap teams still fall into even AFTER adopting Temporal or Restate: **durable execution does NOT automatically make third-party APIs idempotent**.

Networks are asynchronous packet networks with unbounded delays. When your activity sends a `POST` request to a payment gateway or SMS relay and times out without a response, *DDIA* Chapter 9 proves it is **impossible** to tell whether: (a) the request was lost in transit, (b) the remote server crashed before processing it, or (c) the remote server processed it completely and only the `200 OK` response got lost. Even a TCP acknowledgment only proves the remote OS kernel put bytes in a socket buffer, NEVER that the remote application finished processing the request.

When your durable runtime retries that timed-out activity, an unprotected external endpoint executes the charge or sends the message a second time.

The fix is mandatory end-to-end **idempotency**:

- Derive a deterministic idempotency key from `workflow_id + step_id + action_intent_hash` and attach it to every mutating activity and external API call.
- On internal services and databases, store processed keys in a deduplication table protected by a **database uniqueness constraint** inside the same single-node ACID transaction as the business write. As Kleppmann shows in *DDIA* Chapter 8, that simple database transaction delivers exactly-once processing without needing fragile distributed transactions.
- Pair retries with **error classification**: as Newman notes in *Building Microservices* Chapter 3, retry transient downstream errors (like HTTP `503` or network timeouts) with exponential backoff and a hard cap, NEVER permanent client errors (like HTTP `400`/`404` or schema constraint violations).

### 3. Process Pauses, Fencing Tokens, and Wake-Up State Refresh

Now face the nastiest failure mode in long-running execution: **the zombie worker**.

Suppose Worker 1 acquires a distributed lease on a file, repository branch, or customer ledger so no two agents write at the same time. Worker 1 checks `lease.isValid()` and confirms it has 10 seconds left. Right before executing the write, Worker 1 freezes for 15 seconds. Why? *DDIA* Chapter 9 lists the real-world culprits that hit every production stack:

- A stop-the-world garbage-collection pause.
- Virtual machine suspension during cloud live migration or hypervisor CPU steal time.
- A developer closing a laptop lid.
- Synchronous disk I/O stalls, OS paging/thrashing, or an accidental `SIGSTOP` signal.

While Worker 1 is frozen, its lease expires. The coordinator grants the lease to Worker 2, which safely writes to the target resource. Then Worker 1 wakes up, completely unaware that 15 seconds vanished, and executes its stale write straight over Worker 2's data. Even worse, Worker 1 did not even have to pause: a delayed network packet from a crashed Worker 1 can sit queued in a switch for over a minute and land at storage AFTER Worker 2 took over.

That is why brute-force node killing (**STONITH**, Shoot The Other Node In The Head) is not enough. Killing Worker 1 cannot recall a delayed packet already flying through the network. And relying on NTP wall-clock timestamps fails too, because quartz crystals drift (Google budgets up to 200 ppm, or 17 seconds per day if synced daily) and NTP resets can jump wall-clock time backward. (Measure local timeouts with a **monotonic clock**, NEVER a wall clock.)

Two deterministic gates kill zombies and stale resumes cleanly:

1. **Monotonically Increasing Fencing Tokens (or Conditional CAS Writes):** Every time the lock/lease service grants a lease, it issues a strictly increasing integer **fencing token** (33, then 34, then 35). Every mutating write must present its fencing token to the storage layer. When Worker 2 writes with token `34`, storage records `34` as the high-water mark. When zombie Worker 1 wakes up and tries to write with stale token `33`, the storage engine rejects `33` outright. Where you write to a single store like PostgreSQL or S3, an atomic **Compare-and-Set (CAS)** or object-store **conditional write** (checking expected version/ETag) enforces the exact same safety property.
2. **Wake-Up State Refresh:** Whenever a durable agent wakes up from a multi-minute flex-scheduling pause or a multi-hour human approval wait, deterministic code MUST re-read the authoritative current hash or version of every target record before entering `M_commit`. If reality drifted while the agent slept (a Business Owner flipped a toggle, a human edited the file, an order was canceled), abort the stale commit and loop back to `M_explore` with fresh ground truth.

### 4. Saga Pivot Transactions Over Heterogeneous 2PC/XA

What happens when a single business workflow must commit across three separate systems: say, updating your local ledger, reserving third-party inventory, and firing an external notification?

Many engineers reflexively reach for heterogeneous **Two-Phase Commit (2PC)** or **XA transactions**. *DDIA* Chapter 8 explains why that turns into an operational nightmare across heterogeneous systems. In 2PC, once a participant votes "yes" in phase 1, it surrenders the right to abort and MUST hold exclusive row locks until the coordinator delivers the final commit or abort decision. If the coordinator crashes or loses its disk log mid-commit, participants sit stuck **in doubt**, holding locks indefinitely and freezing unrelated traffic across the database until a human operator makes an emergency "heuristic decision" (a polite euphemism for breaking atomicity). Sam Newman's Chapter 1 rule agrees: across independent systems, say no to heterogeneous distributed transactions and use **Sagas** instead.

Structure every multi-system `M_commit` workflow as a **Saga** built around one explicit **Pivot Transaction**:

1. **Pre-pivot steps (Compensatable):** Every step before the pivot binds an explicit, tested compensating undo action (releasing a hold, reverting a draft status). If anything fails prior to the pivot, execute compensations in reverse order to return cleanly to zero.
2. **The Pivot Transaction (Point of No Return):** The single decisive, atomic step that makes the business action real, guarded by an idempotency key, fencing token/CAS check, and (for `R4` actions) explicit human consent. If the pivot fails, compensate all pre-pivot steps; if it succeeds, the workflow moves strictly forward.
3. **Post-pivot steps (Idempotent and Retriable):** Every step after the pivot (emitting audit logs, sending receipts, refreshing derived indexes) MUST be idempotent and retriable until completion, because you can no longer roll back the pivot.

:::diagram
```mermaid
flowchart TD
    A["Task Enters M_explore"] --> B["AST Jump + Sandboxed Code Mode"]
    B --> C["Stage Mutation in Shadow Trial"]
    C --> D{"Trial + RBAR + DST Checks Pass?"}
    D -- "No" --> E["Discard Trial - Return Error to M_explore"]
    E --> B
    D -- "Yes" --> F["Wake-Up State Refresh + Acquire Fencing Token"]
    F --> G{"State Fresh & Token Current?"}
    G -- "No" --> H["Abort Stale Commit - Re-Plan"]
    H --> B
    G -- "Yes" --> I{"Rate Budget & Idempotency OK?"}
    I -- "No" --> J["HARD STOP + Alert Human Owner"]
    I -- "Yes" --> K["Execute Saga Pivot: Atomic Overwrite"]
    K --> L["Post-Pivot Idempotent Receipts & Audit Log"]
```
:::

## 7.5 Trial-then-Overwrite Rollbacks, Deterministic Simulation (DST), and Outbound Rate Budgets {#sec-7-5-trial-rollbacks-dst-and-rate-budgets}

Three final workshop craft controls turn fragile execution into boring, predictable engineering: atomic shadow rollbacks, deterministic simulation testing, and hard outbound speed governors.

### 1. Trial-then-Overwrite Atomic Rollbacks

Watch what breaks when an agent edits five production files in place, introduces a syntax error on file three, and hits its step budget on file four. You are left with a half-mutated working tree that nobody trusts.

**Trial-then-Overwrite** eliminates partial corruption:

1. **Stage in a shadow trial:** Apply all proposed edits inside an isolated copy: a virtual filesystem dictionary, a temporary git worktree, or a shadow database transaction. Live state stays untouched.
2. **Verify against hard predicates:** Run deterministic linters, type checkers, schema validators, N+1 RBAR detectors, and StoryBench/DataBench checks strictly against the trial copy.
3. **Atomic overwrite or clean discard:** If every check passes, promote the verified trial into live state in one atomic swap while recording pre-state and post-state hashes for instant rollback. If ANY check fails, drop the trial copy completely and feed exact failure diagnostics back into `M_explore`.

### 2. Deterministic Simulation Testing (DST) and Automated Verification

In his *Pragmatic Engineer* interview, Martin Kleppmann flags the exact verification crisis created by AI coding agents. As teams generate far more code with LLMs, **manual human code review becomes the bottleneck**. You cannot review every generated line by eye, yet shipping unchecked concurrent or distributed code invites silent corruption.

In *DDIA* (2nd Edition) Chapter 9, Kleppmann maps the three complementary weapons that replace "hope it works" testing:

- **Model Checking (`TLA+`, `FizzBee`):** Write a compact formal specification of your state machine or saga protocol and let a model checker systematically hunt for invariant violations before writing complex code. Its catch: specs can drift out of sync with real implementation code.
- **Fault Injection (`Jepsen`, Chaos Engineering):** Kill live processes (`kill`), unmount disks (`umount`), and drop network packets via firewall rules against a real deployment. Its catch: hard to reproduce the exact timing of a rare failure.
- **Deterministic Simulation Testing (`DST`):** The gold standard for workshop verification. DST executes your **actual code** across thousands of randomized failure schedules while replacing clocks, network I/O, and storage calls with deterministic mocks controlled by a single seed. Because clocks are simulated, DST triggers 30-minute timeouts and multi-node network partitions in milliseconds (faster than wall-clock time). And whenever DST finds a bug that violates a **safety property** (something bad happened, like duplicate writes or lost updates, which can never be undone once broken), you replay that exact seed and reproduce the failure **100% deterministically**.

Kleppmann outlines three practical implementation levels for DST:

1. **Application-level DST:** Design core state transitions as a single-event-loop state machine with injectable clock/network interfaces (pioneered by FoundationDB's Flow library and TigerBeetle).
2. **Runtime-level DST:** Swap in a deterministic async runtime that schedules tasks sequentially without rewriting business code (such as Rust's `madsim` for Tokio/S3/Kafka or FrostDB's patched Go runtime).
3. **Machine-level DST:** Run unmodified containers inside a deterministic custom hypervisor (such as Antithesis) that intercepts every nondeterministic syscall and branches execution down rare edge paths.

Note two subtle residual traps Kleppmann warns about even inside DST: nondeterministic hash-table iteration order in certain languages, and unpredictable resource limits like out-of-memory errors. Keep simulations visibly separate from live production evidence, matching the Dual-Bench honesty rules in `StoryBench_DataBench_Dual_Bench_Architecture_Manual_v2.md`.

### 3. Outbound Domain Rate Budgets and Catastrophic Failover Prevention

Internal step and token budgets protect your own wallet. Now look one wall further out: what happens when your agents hold credentials or browser/HTTP tools that reach external domains?

Armin Ronacher issues a blunt warning from live field observation: **agents are already hammering external systems that were never built for automated AI volume**, from GitHub commit floods to older legacy websites suddenly overwhelmed by agent traffic. Without deterministic outbound speed governors, one stuck retry loop gets your IP range banned, melts through paid third-party quotas overnight, or spams a real local Business Owner into canceling on the spot.

And do not forget Sam Newman's 2006 banking cautionary tale in *Building Microservices* Chapter 3. His team deployed a Competing Consumer pool of pricing workers pulling from a transacted queue. One malformed pricing request crashed Worker 1; its lock timed out; the queue returned the poison message; Worker 2 picked it up and died; then Worker 3 died, cascading into Martin Fowler's classic **catastrophic failover**. Their fix was pure workshop craft: configure a **strict maximum retry limit** and route poisoned messages into a **Dead Letter Queue (message hospital)** with human inspection.

Enforce three deterministic outbound controls outside the model's reach:

- **Per-domain request caps:** Hard requests-per-minute (RPM) and daily ceilings for every external host (search APIs, GitHub, webhooks, messaging relays).
- **Per-human contact cooldowns:** Mandatory quiet windows (for example, 24 hours) blocking any workflow from messaging the same Business Owner or neighbor twice inside a protected interval.
- **Hard spend and retry circuit breakers:** Daily and per-workflow USD ceilings plus max retry counts feeding a Dead Letter Queue; when a cap hits zero, dispatch halts (`HARD_STOP`) and alerts the human owner.

:::diagram
```mermaid
flowchart TD
    A["Worker 1 Holds Lease + Token 33"] --> B["Long Pause: GC / VM Suspend / Network Delay"]
    B --> C["Lease Expires on Coordinator"]
    C --> D["Worker 2 Acquires Lease + Token 34"]
    D --> E["Worker 2 Writes to Storage with Token 34"]
    E --> F["Storage Advances High-Water Token to 34"]
    F --> G["Zombie Worker 1 Wakes Up & Sends Token 33"]
    G --> H{"Incoming Token >= High-Water Token?"}
    H -- "No (33 < 34)" --> I["REJECT Write 33 - Zero Data Corruption"]
    H -- "Yes" --> J["Accept Write & Persist Receipt"]
```
:::

:::axiom
**Hard Law 7.3: Fence Every Zombie, Verify Every Trial, Cap Every Outbound Domain.** Every external `M_commit` write must carry a deterministic idempotency key, pass a fencing token or atomic CAS check, refresh live state on wake-up, pass a Trial-then-Overwrite and `DST` gate before mutating production artifacts, and obey non-bypassable outbound domain rate budgets with bounded retries into a Dead Letter Queue.

*Why:* Crashes, packet delays, process pauses, and poison messages are certainties in distributed execution. Without idempotency, fencing, atomic promotion, and rate caps, routine infrastructure hiccups escalate into permanent data corruption and public reputational harm.
:::

:::spec-drawer title="Machine Spec Reference: Durable Two-Channel, Fencing, and Rate-Budget Contract"
```yaml
execution_topology:
  default_architecture: "modular_monolith"     # split services only on proven contention or isolation bounds
  rbar_trial_gate:
    enforce_query_count_ceiling: true          # fail coding-agent trial on N+1 row loops
    require_batched_external_calls: true

execution_channels:
  m_explore:
    filesystem_mode: "virtual_state_or_ephemeral_sandbox"
    allowed_risk_classes: ["R0", "R1", "R2"]
    code_mode_runtime: "sandboxed_js_or_python_with_bash"
    navigation_default: ["ast_jump", "glob", "grep", "read_file(limit=100)"]
    sandbox_walls:
      scoped_fs_only: true
      short_lived_credentials: true
      hard_resource_caps: { cpu_cores: 1, ram_mb: 1024, wall_timeout_sec: 60 }
      network_egress: "default_deny"
  m_commit:
    require_trial_pass: true                   # Trial-then-Overwrite atomic promotion
    require_wakeup_state_refresh: true         # re-verify live hash after any pause/suspend
    require_idempotency_key: true              # workflow_id + step_id + action_intent_hash
    require_fencing_token_or_cas: true         # reject stale token (incoming < high_water)
    require_human_gate_for: ["R4"]             # hard askFirst gate on irreversible steps

durability_and_saga:
  workflow_determinism_lint: "enabled"         # block raw NOW()/RAND() in orchestrator; version workflow changes
  suspend_sandbox_on_wait: true                # release idle sandbox compute during flex-scheduling or human waits
  pre_pivot_steps: "compensatable_only"        # every pre-pivot step binds a tested undo handler
  pivot_step: "single_atomic_commit"           # point of no return
  post_pivot_steps: "idempotent_retriable"     # bounded retries with exponential backoff
  poison_message_policy:
    max_retries: 3
    on_exhausted: "ROUTE_TO_DEAD_LETTER_QUEUE"

verification_dst:
  deterministic_simulation: "required_for_stateful_sagas"
  mocked_boundaries: ["clock", "network", "storage_io"]
  seed_replay_required: true

outbound_domain_rate_budgets:
  default_per_domain_rpm: 10
  per_human_contact_cooldown_hours: 24
  hard_daily_spend_cap_usd: 15.00
  on_budget_exhausted: "HARD_STOP_AND_ALERT_OWNER"
```
:::

:::dial
**Configurable Workshop-to-Factory Dials**

- **Durability engine tier:** Start with local SQLite state checkpoints for single-node Modular Monolith workshop trials. Upgrade to dedicated durable execution engines (Temporal, Restate, Inngest, or persistent LangGraph) once workflows run multi-hour flex-scheduled pauses or carry external SLA stakes.
- **Sandbox isolation strictness:** Use virtual in-memory state for text and planning exploration, disposable local containers for coding trials, and network-isolated remote sandboxes with short-lived scoped tokens for untrusted inputs or multi-tenant workloads.
- **DST fidelity level:** Use application-level state-machine DST (injected clocks and mock I/O) for standard workflow sagas; graduate to runtime-level (`madsim`) or hypervisor-level (Antithesis) DST for high-stakes multi-node replication or financial settlement engines.
- **Outbound rate and cooldown windows:** Tune per-domain RPM limits, daily USD spend ceilings, retry caps, and per-human cooldown windows by vertical and maturity stage while keeping circuit breakers strictly outside model control.
:::

*What We Are NOT Covering Here: preserved in `drawers/Chapter 7 execution-and-workshop-craft.drawer.md`.*

## 7.6 The Execution Audit Before You Turn On the Factory {#sec-7-6-execution-audit}

Before you put any agent workflow on a cron schedule, hand it write access to a live repository, or connect it to an external customer API, run six ruthless workshop checks:

1. **The Atelier and Monolith Gate:** Have you watched this workflow succeed cold and repeatably by hand (`pass^k`) inside a Modular Monolith with a 70% human comprehension summary before splitting services or multiplying worker concurrency?
2. **The Two-Channel Wall:** Are `M_explore` and `M_commit` physically separated so dead-end reasoning and speculative edits leave ZERO trace on host disk or live records?
3. **The Sandbox, Navigation, and `RBAR` Gate:** Do scripts run inside a four-wall default-deny sandbox with Code Mode batching, does exploration jump via AST and paginated reads (`limit=100`), and does your trial suite fail automatically on `RBAR` row loops?
4. **The Crash, Suspend, and Zombie Gate:** If you kill or suspend the worker and sandbox for two hours mid-step, does deterministic replay skip completed activities, do idempotency keys stop duplicate writes, does a monotonically increasing fencing token (or atomic CAS) reject stale zombies, and does Wake-Up State Refresh abort drifted commits?
5. **The Trial, Saga, and `DST` Gate:** Does every live edit pass a Trial-then-Overwrite shadow gate and deterministic simulation seed test, and does every pre-pivot step bind a tested compensating undo handler instead of hanging locks in XA 2PC?
6. **The Outbound Budget and DLQ Gate:** Does every external host sit behind a non-bypassable RPM cap, per-human cooldown, daily spend circuit breaker, and max-retry Dead Letter Queue to stop catastrophic failover and external domain flooding?

**Kill direct in-place live writes on one active workflow today:** route its exploration into an isolated shadow trial with an N+1 `RBAR` query ceiling, bind an idempotency key plus fencing token (or atomic CAS check) onto its `M_commit` pivot, and lock a hard per-domain outbound rate budget in deterministic code before moving to Chapter 8.
