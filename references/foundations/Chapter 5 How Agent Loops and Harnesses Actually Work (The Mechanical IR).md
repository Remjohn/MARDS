# Chapter 5: How Agent Loops and Harnesses Actually Work (The Mechanical IR)

*Master Principles Manual, Chapter 5 (Programming and Orchestration IR) | Layer: Programming-IR | Status: Draft ready for review | Voice: TTT-05 Truth-Teller*

## Context

Here is why our old workspace filled up with markdown files that neither humans nor coding agents could trust: we kept jumping straight from high-level Standards down into raw Machine Specs. Standards tell you what must be true and why. Machine Specs hand coding agents raw SQL tables, Pydantic schemas, and JSON payloads. Leave a blank hole between those two layers and drift moves in.

If you cannot picture in plain English how an agent loop executes, where deterministic hooks intercept a bad tool call, why a fixed 30-second timeout blows a $2 task into $70, why token bills jump 5x past a hidden cliff, or how an indirect prompt injection slips through four “valid” steps, you cannot audit whether a coding agent’s Machine Spec matches your architecture.

**Scan Headline:** Strip away the hype: every agent is two loops and a harness.

**Main Message:** An AI agent is not magic software. It is a stateless language model sitting inside two nested loops, surrounded by deterministic code. That surrounding code, the **harness**, owns every real capability: dispatching tools, firing deterministic hooks, managing the context ledger, caching history, isolating subagent phases, suspending durable runs, enforcing budgets, and holding an external security control plane that the model can NEVER talk its way past.

## 5.1 Two Nested Loops: From an Empty `while` Loop to a Working Agent

Start at zero and forget every vendor brand name for five minutes.

At the API boundary, a large language model is a stateless text predictor. Hand it a list of messages and tool descriptions, and it returns either plain text or a structured request saying, *“Please run function X with arguments Y.”* It cannot read a file, query a database, remember your name after a restart, or tell what time it is. Everything that makes a model feel alive comes from deterministic code wrapped around it.

First, lock the mechanical line between a **chain** and an **agent**: in a chain, the developer hard-codes the sequence of steps in advance; in an agent, the model dynamically decides which step runs next.

Now look inside the agent. Tejas Kumar strips the mystery down to ten lines of code: every production coding or operational agent is simply **two nested loops**.

- **The outer loop (the harness loop)** faces the outside world. It waits for a user prompt or system event, skips empty noise, appends the request to the conversation array, hands control to the inner loop, tracks session state and budgets, and returns the final output when control comes back.
- **The inner loop (the agent loop)** runs inside the harness. On every turn it sends the accumulated messages plus the available tool definitions to the model, records the reply, and checks one flag: `stop_reason`.
  - If `stop_reason` is not `tool_use`, the model is done talking. The inner loop breaks and control returns to the outer loop.
  - If `stop_reason` is `tool_use`, the harness extracts the requested tool name and arguments, executes the real function on your machine, and appends a `tool_result` message directly under the assistant’s request before looping back to the model.

That alternation rule is strict. Whenever a model emits a `tool_use` request, the harness must execute it and append the matching `tool_result` (linked by `tool_call_id` in multi-call runtimes) before calling the model again. A real multi-step run is an alternating tape: `system, user, tool_use, tool_result, tool_use, tool_result, final_answer`.

Nothing else happens under the hood of Claude Code, Codex, IBM Bob, Pi, Cursor, or LangChain Deep Agents. **Agent = Model + Harness**.

### The Neurosymbolic Brain-in-a-Box and the Bohm-Jacopini `while` Loop

Strip away the sci-fi vocabulary and an agent harness is a **neurosymbolic brain-in-a-box**.

The probabilistic neural network sits inside a sealed box with zero hands. Every hand, eye, ledger, and kill switch lives outside the box in ordinary deterministic code governed by the **Bohm-Jacopini structured program theorem**: three primitives (sequence, selection, and iteration) are mathematically sufficient to express any computable control flow. In our DataFlow Canvas view (where execution seams and system mechanics stay strictly separate from StoryFlow narrative), the inner agent loop is a bounded `while` iteration wrapped in deterministic **lifecycle hooks**:

1. **`UserPromptSubmit` hook (entry seam):** Runs before the model ever sees a token. It authenticates the actor, stamps a `correlation_id` and `causation_ref` onto the run, initializes turn and token budgets, and tags untrusted input with provenance metadata so external text never masquerades as system authority.
2. **`PreToolUse` hook (authority seam):** Fires after the model emits a `tool_use` request and BEFORE any function executes. Deterministic code checks step and token budgets, verifies identity and argument scope, enforces `askFirst` human gates on destructive actions, and fails closed if policy says no. Remember the constitutional rule: **model output is never authority**.
3. **`PostToolUse` hook (observation seam):** Fires after the real function returns and BEFORE the result enters the next model turn. It truncates oversized payloads through `fit()`, strips or tags untrusted content, writes a tamper-evident audit entry, appends the one-line resource meter, and hands the sanitized `tool_result` back to the loop.

Look at how clean that split is. The model proposes. The deterministic hooks dispose.

**Figure 5.1: The agent loop wrapped in deterministic hooks** (Mermaid source; paste into any Mermaid renderer)

```mermaid
flowchart TD
    A[User Prompt or Event] --> B[Hook: UserPromptSubmit - Auth, Trace ID, Init Budget]
    B --> C[Append Message to Conversation Tape]
    C --> D[Brain-in-a-Box: Stateless LLM Inference]
    D --> E{stop_reason == tool_use?}
    E -->|No| F[Emit Final Answer & Exit Inner Loop]
    E -->|Yes| G[Hook: PreToolUse - Budget, Policy & askFirst Gate]
    G --> H{Allowed?}
    H -->|No| I[Append AX Refusal Error to Tape]
    I --> D
    H -->|Yes| J[Execute Tool in Isolated Sandbox]
    J --> K[Hook: PostToolUse - fit, Trust Tag, Meter & Audit]
    K --> C
```

### One Turn, Step by Step

Inside that loop (see The Neurosymbolic Brain-in-a-Box and the Bohm-Jacopini `while` Loop), one boundary governs every turn:

> **Hard Law 5.1: The Model Generates Language; the Harness Owns Execution.** Never design a system as if the model remembers state, runs tools, or enforces stop limits on its own. Every loop termination rule, lifecycle hook (`UserPromptSubmit`, `PreToolUse`, `PostToolUse`), tool invocation, message handoff, and state write lives deterministically inside the harness.
>
> *Why:* Treating a stateless next-token generator like a stateful worker hides where failures actually happen and leaves you blind when loops stall, forget context, or run wild.

#### Machine Spec Reference: Minimal Two-Loop Harness With Deterministic Hooks (Pseudocode)

```python
MAX_STEPS = 25

def run_harness():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        raw_input = read_user_prompt()
        if not raw_input:
            continue
        user_msg, run_ctx = hook_user_prompt_submit(raw_input)
        messages.append(user_msg)
        run_agent_loop(messages, run_ctx)

def run_agent_loop(messages, run_ctx):
    for step in range(1, MAX_STEPS + 1):
        budget.check_or_abort(run_ctx, step)
        response = call_model(messages=messages, tools=TOOL_REGISTRY, cache="ephemeral")
        messages.append(response.assistant_message)

        if response.stop_reason != "tool_use":
            render_to_user(response.text)
            return

        for call in response.tool_calls:
            verdict = hook_pre_tool_use(run_ctx, call.name, call.args)
            if not verdict.allowed:
                obs = "The person said no. Ask them what to do instead."
            else:
                raw_obs = dispatch_tool_in_sandbox(call.name, call.args)
                obs = hook_post_tool_use(run_ctx, call.name, raw_obs)

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(obs),
            })
```

## 5.2 Peeling the Onion: The 3-Layer Abstraction Ladder

Most developers only touch the top button of a framework (`create_agent(model, tools)`) and call it a day. Everything looks effortless until a model swap breaks tool calls, costs explode, or an audit asks what actually ran on step four.

Peel the same two-tool shopping agent (`get_product_price` and `apply_discount`) down through three layers of abstraction, and you see exactly what frameworks buy you and what breaks when you remove them.

### Layer 0: The High-Level Factory (`create_agent`)

You hand a model and a list of decorated functions to `create_agent`, and the runtime wires up the loop, message formatting, tool binding, parallel tool execution, tracing, and durable graph execution (LangGraph) invisibly. You get speed and clean ergonomics, but no surface visibility unless you open execution traces in a tracer like LangSmith.

### Layer 1: Explicit Loop With Native Function Calling

Peel off `create_agent` and you write the `for iteration in range(1, MAX_ITERATIONS + 1)` loop yourself, using native function calling, where the model returns structured JSON naming the function and its arguments. Strip away even lightweight helpers (`@tool`, `init_chat_model`, `ToolMessage`) and call a raw provider SDK like `ollama.chat()`, and three taxes appear:

- **Manual JSON schema tax.** Without a decorator reading your Python signatures and docstrings, you hand-write verbose provider-specific JSON schemas (`type: "function"`, `parameters`, `properties`, `required`) for every tool, or discover vendor quirks such as Ollama requiring strict Google-style docstrings.
- **Cross-vendor glue tax.** Every provider uses slightly different object shapes, role strings, and fields. Ollama returns `response.message.tool_calls[0].function.arguments` with no `tool_call_id`, while other SDKs require explicit linkage. Swapping models without an adapter layer turns a one-line edit into a rewrite.
- **Manual observability tax.** Built-in tracing vanishes. You wrap the raw SDK call and every tool function with decorators like `@traceable(run_type="llm")` and `@traceable(run_type="tool")` just to see what ran.

### Layer 2: Pre-Function-Calling Raw ReAct

Now peel off function calling itself and go back to how early agents worked, using Harrison Chase’s original `hwchase17/react` prompt (downloaded over seven million times, implementing Yao et al.’s 2022 ReAct paper). Here the LLM has no idea it is an agent. All agency comes from four brittle pieces bolted together in plain text:

1. **Prompt-injected tool text.** You use `inspect.signature` and `inspect.getdoc` (reaching past decorators via `__wrapped__`) to turn function signatures and docstrings into plain text pasted into one giant prompt.
2. **Hard stop sequences (`\nObservation`).** Left unconstrained, the model does not pause after writing `Action Input: product=laptop`. It keeps writing a fake `Observation: $1000` and a fake `Final Answer: $900`. You must pass `stop: ["\nObservation"]` so generation halts after the action input, leaving room for your code to run the real tool and inject the real result.
3. **Fragile regex extraction and manual casting.** Your loop runs `re.search` to hunt for `Final Answer:`, `Action:`, and `Action Input:`, strips `key=value` prefixes, and casts strings into numbers (`float(price)`) so Python math does not crash.
4. **The growing text scratchpad.** Every turn you append `output + "\nObservation: " + observation + "\nThought:"` onto one growing string and re-send the whole block.

One stray newline, one missing colon, or one model swap shatters the parsing (`Invalid Format: Missing 'Action:' after 'Thought:'`). That brittleness is why **native function calling replaced text ReAct** as the production default: vendors fine-tuned models to emit clean, machine-readable JSON separate from prose.

Function calling has one trade-off worth watching: **opaque reasoning**. Because the model jumps straight to a structured call, you see what it called without always seeing why, unless you ask the model to reason aloud or inspect its reasoning tokens in the trace.

When you write that explicit loop with **Layer 1a adapters** (see §5.2), you pair `@tool` with `bind_tools` across providers, parse actions from a structured `tool_calls` array plus `tool_call_id`, and maintain history in a standard `System`/`Human`/`AI`/`ToolMessage` list for the best balance of loop visibility and one-line model portability.

The same machinery powers **structured output** (forcing an agent to return a typed Pydantic object instead of prose) through two mechanics:

- **Provider Strategy** uses the vendor’s native constrained structured-output API (standard on frontier providers such as OpenAI, Anthropic, and xAI).
- **Tool Strategy** is for models without native structured output. The harness gives the model one synthetic tool whose schema matches the desired Pydantic model and forces the model to call it.

### The Bitter Lesson in Harnesses: Crutch vs. Cage

Knowing how to peel the onion exposes a second trap that almost every team walks into: **over-scaffolding strong models with rules built to babysit weak ones.**

Armin Ronacher saw this directly in production telemetry from his minimal coding agent **Pi**. Pi’s core harness barely changed in an entire year; it ran the exact same four default tools (`read`, `write`, `edit`, `bash`) with a \~1.2K-token static prefix. Yet without landing major core harness changes, Pi became dramatically more capable purely as the underlying models improved. Across his Pi sessions, manual corrections and user aborts dropped steadily with each model generation, while the 90th-percentile autonomous run length jumped from **2.5 minutes** (Opus 4.6) to **14+ minutes** on newer models. Elaborate prompt tricks and goal-driving plug-ins like PI Auto Research stopped earning their keep because the model did the job natively.

Microsoft Research’s December 2026 **FREEHAND** study (*The Bitter Lesson Comes to Agent Harnesses*) put hard numbers on that exact shift across 191 evaluation rounds, 5 benchmarks (Terminal-Bench 4, TB-Science, Agents’ Last Exam, OSWorld 2.1, and AutomationBench), and 3 frontier model families. Mainstream harnesses (Codex CLI at \~15.1K prefix and 23 tools, Gemini CLI at \~9.5K and 16 tools, Claude Code at \~8.5K and 22-30+ tools, DeepSeek Harness at \~6.5K and 34 tools, OpenCode at \~5.2K and 10 tools) fix three task decisions in advance before the model ever sees the problem:

- **A1 Strategy:** multi-thousand-word workflow rules and reminders.
- **A2 Execution:** 20+ wrapped tools and fixed command timeouts.
- **A3 Memory:** append-only logs with threshold compaction at 80-90%.

FREEHAND stripped all three presets down to a \~200-word descriptive runtime prompt (\~0.35K tokens), a single `bash(command, timeout_s?)` primitive where the model sets its own timeout (1s to 86,400s), an editable `transcript.json` file in the provider’s native format, and a one-line per-turn meter footer. What happened?

**Table 5.2: Preset harnesses vs. minimal FREEHAND, by model tier**

| Model tier | Benchmark scope | Preset harness vs. minimal FREEHAND | Accuracy delta | Cost and speed reality | Mechanical verdict |
| --- | --- | --- | --- | --- | --- |
| **Frontier models** (`GPT-6-astra`, `Claude Opus 5.5`, `Gemini 4 Carbon`) | 11 settings across 5 domains (191 rounds) | FREEHAND beats every first-party harness (Codex, Claude Code, Gemini CLI) in 11/11 settings | **+5.1 pp** mean score (`63.2%` vs. `58.4%` on Astra/Opus; vs. `59.3%` Pi) | **49% lower cost** (`$3.73` vs. `$7.34`); fastest runtime (others take `17-62%` longer in lockstep) | **Cage:** pre-decided rules, wrappers, and fixed timeouts override better in-task judgment |
| **Lower-tier models** (`DeepSeek V4.1 Flash`, `GPT-6 Sol`, `Claude Sonnet 5.5`) | Terminal-Bench 4 (63 tasks, 5 rounds each) | First-party harnesses beat FREEHAND across all 3 families | **-5.1 to -6.7 pp** for FREEHAND (pooled **+11.0 pp** DiD reversal, `p < 0.001`) | Presets prevent planning and formatting collapses on weaker models | **Crutch:** structured checklists and wrapped tools catch errors weaker models still make |

Independent benchmark audits confirm this is not a one-paper fluke. As synthesized in *Work Agents: Systems, Capabilities, and Optimization* (Sec. 5.5.1 and Sec. 6.2.3), **HarnessTax** ran the exact same underlying model across different harnesses on **SWE-bench Lite** and **Terminal-Bench 2.0** and found closely matched task success rates at vastly different API invocation costs. Same brain. Same benchmark. Completely different bill. Unit economics do not live only in the model price sheet... they live in harness mechanics: static prefix size, polling cadence, compaction discipline, and tool granularity.

Notice the sharp boundary FREEHAND draws so nobody misreads minimalism as anarchy: **you return task strategy to frontier models, NEVER security boundaries**. Permissions, container sandboxing, scoped credentials, and total spend ceilings stay strictly with the **HOST** execution environment.

## 5.3 The 3-Part Harness Core: Tools, Context Primitives, and Guardrails

Walk into any production AI shop and people will show you six-box or twelve-box architecture diagrams. Tejas Kumar cuts through the clutter: every working harness today collapses into **three mechanical components**, each built against a real operational pain.

### Component 1: Tools (From One `if` Statement to a Tool Registry and Code Mode)

Adding a single `read_file` tool with an `if/else` block gets an agent off the ground, and falls apart the moment you need `list_files`, `write_file`, `edit_file`, and `bash`.

A real harness replaces scattered `if` statements with a **tool registry factory** (`coding.ts`): a declarative array where every tool bundles four things in one place: its `name`, a sharp `description` (which the model reads to decide when to call it), its typed input `schema`, and its `execute` function. When the model requests a tool by name, the dispatcher runs a lookup (`tools.find()` or `tools_dict.get(tool_name)`), validates existence, executes it, and feeds the result back.

One reliability trick: if the model hallucinates a tool name that is not in your registry, **do not crash the loop with an unhandled exception**. Return an observation such as `"Error: Tool X not found. Available tools: [...]"` so the model can self-correct on the next turn.

Now add the 2026 mechanical upgrade from Armin Ronacher and Cloudflare: **Bash plus Code Mode JS orchestration**. Even inside Pi’s minimal 4-tool setup, frontier models overwhelmingly gravitate toward `bash` over specialized file tools without any change to harness configuration. Why? Because a shell lets the model compose pipelines, filters, and bespoke scripts at the exact granularity the problem demands instead of burning ten turns clicking through rigid single-purpose wrappers.

When you need to orchestrate hundreds or thousands of tool calls, subagents, or non-LLM models, stuffing dozens of tool schemas into the LLM prompt explodes the static prefix and drags every branch through expensive token inference. **Code Mode** flips the wire: alongside Bash, the harness gives the agent a sandboxed JavaScript runtime where native tool calls execute programmatically inside JS code rather than bouncing each call back through the LLM context window. Better still, that on-demand JS workflow can call fast, cheap, non-LLM classifier and decision models (like TypeSafe `Jev`, referenced as “Jeff” in Ronacher’s talk, or Cloudflare `Clef`) at every `if` branch without paying KV-cache penalties. Crunching through **3,000 incoming customer support requests** to route each ticket between automated handling and human follow-up drops from hours of slow LLM turns to a tight, cheap, scripted pass.

> **Story: The 334-Poll Timeout Trap (and the 78-Page PDF Bomb)**
>
> Watch what happens when a harness locks execution choices away from a frontier model.
>
> On Terminal-Bench 4’s `ctr-optimization` task, `mini-swe-agent` gave the model only `bash`... but chained it to a hardcoded **30-second timeout**. That fixed cutoff interrupted **60% (38 of 63)** of tasks. Forced to background long waits and poll logs every 29 seconds, `mini-swe-agent` burned **334 polling steps across 403 model calls for $70.77**. FREEHAND let the model set its own `timeout_s` per command: one 24-minute wait, **42 calls total, $2.28**. Same model. Same task. Thirty-one times cheaper.
>
> The exact same tax hits wrapped read tools. On Agents’ Last Exam (`sec_10k_financial_parsing`), OpenCode’s dedicated `read` tool loaded an entire 78-page PDF (+138K tokens) straight into context on Call 3, forcing every later turn to re-carry that dead weight (**44 calls, 9.09M input tokens, $13.09**). FREEHAND converted filings on disk via `pdftotext` and piped only matching lines via `grep`/`sed`: same accuracy (`0.915` vs. `0.914`) in **27 calls, 1.16M tokens, and $2.66**.
>
> **Takeaway:** A general shell plus model-set timeouts and Code Mode scripts beats bloated wrapper suites whenever the underlying model is strong enough to write its own probe.

### Component 2: Context Primitives (`fit()`, Ephemeral Caching, Pre-Cliff Compaction, and Raw-Log Search)

Without context discipline, models fail quietly. Tejas cites the **Canary Technique** as a diagnostic: tell the model to start every reply with a specific word like “Roger,” and keep running multi-turn work until the word silently disappears. That marks the moment the model lost early context.

Why does context degrade so fast? Four writers share one context window: the host application, the skill author, the user at the keyboard, and **the run itself** (every directory listing, full file dump, and stack trace returned by tools). Twenty minutes into a coding session, your own instruction is maybe two percent of the window. And every turn you re-pay for the entire accumulated ledger, including a directory listing from turn three that stopped mattering at turn four.

A real harness installs four concrete context primitives (`context.ts`) inside the loop:

1. **Tool-output truncation (`fit()`).** You never control how big a tool output might be; one stray read could dump a 25-megabyte HTML spec into context. The `fit()` guardrail enforces a strict `maxResult` cap. If a result fits, pass it through. If it blows the cap, slice it and append an Agent-Experience (AX) instruction telling the model, *“Output too large; ask for a smaller part.”*
2. **Ephemeral prompt caching.** Never pay full price to re-process identical history every turn. Setting `cache_control: { type: "ephemeral" }` tells the provider to cache the historical prefix (system prompt, tool definitions, prior turns), process only the fresh turn on top of it, and store the new prefix for next time.
3. **Pre-cliff auto-compaction (or model-side transcript pruning).** A 1,000,000-token context window does not mean you should wait until 900,000 tokens to summarize. On Claude Haiku, crossing 100,000 input tokens triggers a **5x pricing cliff**. Setting auto-compaction to fire at **90,000 input tokens** compresses history through an LLM summarizer right before the price jumps. On frontier models, exposing `transcript.json` directly lets the model prune stale logs at natural subtask boundaries: FREEHAND edits context on only **0.2%** of short AutomationBench tasks (\~14 turns), ramps to **59-64%** on multi-hour TB-Science tasks, and caps peak context **5.0x lower** (`48.7K` vs. `241.6K`) on `microarch-modeling` (`$8.60` vs. Codex’s `$25.13`).
4. **Raw-log search over lossy pre-encoding.** Traditional memory pipelines encode and consolidate events into summaries before anyone knows which detail will matter later. On DolphinBench (600 tasks, GPT-5.6 Luna), keeping the raw event log and giving the agent list, read, full-text search, and SQL query tools scored **85.7% at $4.73**, beating Graphon V1 (`84.0%`, `$11.84`), Supermemory (`83.0%`, `$71.18`), and Mem0 (`70.7%`, `$96.21`), while beating a 500K-token full-context load at **7.5x to 9.6x lower cost**. Just like harness presets, pre-built wiki summaries helped weaker models substantially (Claude Haiku 5.5 jumped `0.293` to `0.427`; Sonnet 5.5 jumped `0.407` to `0.634`) while making almost zero difference to frontier models (Opus 5.5: `0.768` raw vs. `0.757` with wiki). One nonnegotiable catch: **enforce permission and scope filters BEFORE any agent runs SQL over a history log**, and pair raw logs with retention limits and crypto-shredding.

> **Story: The Uncached Bill Shock**
>
> Live on stage, Tejas Kumar ran the same multi-file inspection task twice on the same model (Claude Haiku 5.5): once with ephemeral caching commented out, once with it on.
>
> Without caching, reading across the repo burned **28,072 prompt tokens** with zero cached tokens and cost **$0.02**. With caching on, the same task cost **$0.008**, a **2.5x to 3x drop** from flipping one configuration object. Multiply that across production runs and you are looking at the lever IBM R&D uses to pull AI spend down at scale.
>
> **Takeaway:** Prompt caching and pre-cliff compaction are not optional performance tweaks. They are economic plumbing inside every multi-turn harness.

### Component 3: Guardrails (Budget, Gate, and AX Error Feedback)

Tejas reduces production guardrails (`guardrails.ts`) to two deterministic mechanisms:

- **The budget counter (`budget`).** Initializes counters at zero per task, increments step count and total input and output tokens every turn, and hard-stops the instant the loop hits its ceiling (for example 25 steps or 300,000 tokens), so a confused agent can never bankrupt you in an infinite loop.
- **The permission gate (`gate`).** Maintains an explicit `askFirst` list of dangerous tools (like `write_file` and `bash`). Before dispatching any tool on that list, the harness pauses and asks the human for confirmation. If the human says no, the harness does not crash. It injects an AX message into the `tool_result` (*“The person said no. Ask them what to do instead.”*), steering the agent back into conversation.

> **Hard Law 5.2: Compact Before the Cliff, Truncate Before the Bloat, Gate Before the Blast.** Every multi-turn harness must enforce four deterministic primitives in code before going live: `fit()` tool-output caps, ephemeral prefix caching, pre-cliff auto-compaction (or bounded model-side transcript pruning), and hard `budget` plus `askFirst` permission gates with guiding AX error returns.
>
> *Why:* Waiting until the context window fills wastes 2x to 5x in token fees and induces silent context rot, and running tools without hard budgets or human gates invites runaway loops and unrecoverable deletes.

### Stable Kernel vs. Swappable Domain Cards: 19 Class A Motherboard `SLOT`s vs. 94 Cordis `PLG` Cards

Why do most enterprise agent harnesses collapse into spaghetti six months after launch? Because they mix **stable kernel plumbing** with **volatile business capabilities** in the same file.

Sam Newman's boundary laws from *Building Microservices* explain the exact physics. By **David Parnas's Information Hiding** and **Constantine's Law** (*a structure is stable when cohesion is strong and coupling is low*), you draw the hard seam between what must stay rock-solid and what needs to change weekly. You expose **explicit schemas** across that seam so structural breakages fail at build time, ban **Content Coupling** (no component reaching into another component's private tables or kernel internals), enforce **Tolerant Reader** contracts, and keep every domain capability **independently deployable**.

CAE enforces that exact split inside its Microkernel architecture (`S09 / C1: Motherboard Slots, Cordis Cards & Teardown`):

- **19 Class A Motherboard SLOTs (the stable kernel bus):** These are the rare, low-churn structural sockets owned by the core harness and runtime plane (lifecycle hooks, budget and auth gate enforcement, sandbox containment, context primitives, caching, event/trace emission, identity propagation, and durable pause/resume state checkpoints). Protected by hard `PreToolUse` gates and circuit breakers that cards can NEVER bypass, a Motherboard socket changes rarely, and only through expand-and-contract versioning with expand-only or emulated deprecation.
- **94 Cordis PLG Cards (the swappable domain capabilities):** These are the high-churn, domain-specific plugin cards that plug into the Motherboard sockets (street sensing, Business Owner ledger actions, Recipe Links, ChatGood flows, Local BI lookups, and vertical adapters). Each card owns its internal logic, declares a strictly typed input/output schema with zero Content Coupling into sibling card state, and can be added, upgraded, quarantined via `Admit` / `Respond`, or torn down under bulkhead isolation without redeploying the kernel.

*Inventory honesty note: Exact live `SLOT-*` and `PLG-*` registry counts reconcile against `22_CAE_ARCHITECTURAL_REASSESSMENT.md` and the current repository tracker; our Dual-Bench manual records an earlier planning baseline of 117 PLG cards before teardown pruning and enforces the Ghost Variable Ban against citing unverified individual IDs.*

## 5.4 Going Deep: How Long-Horizon Harnesses Survive Past 20 Turns

A plain ReAct loop works for a two-step lookup or a thirty-second ticket classification. Stretch the same loop across a multi-file build or a two-hour research task and it collapses under **context rot**.

Every iteration appends observations and removes nothing. Long before hitting the token ceiling, three silent failures poison the run with no error message: **out-of-date facts** from earlier steps stay trusted, **true-but-irrelevant noise** crowds out the real goal, and **contradictory statements** force the model to guess.

That is the line between a **shallow agent** and a **Deep Agent** (like Claude Code, Cursor, Devin, or LangChain Deep Agents). To survive long horizons, Deep Agent harnesses add five mechanical primitives to the core loop.

### 1. Explicit, Inspectable Planning (`write_todos`)

Instead of burying multi-step progress inside transient reasoning tokens that fade ten turns later, the harness exposes a structured planning tool (`write_todos` or `TodoWrite`). Each item carries explicit state (`pending`, `in_progress`, or `completed`) and is rewritten between steps as a durable contract that middleware and humans can inspect. The tool is optional: the agent skips it on trivial questions and uses it when multi-part dependencies justify the overhead.

### 2. Clean-Context Phases and Hierarchical Subagents

When one conversation juggles 120 sequential steps, accumulated clutter kills accuracy even with prompt caching. Tejas Kumar measured this head to head: a 120-step workflow in one continuous loop succeeded only **29% of the time**. Breaking the same work into **10 isolated phases** of 12 tasks, using a `run_phase` tool where each worker starts in a fresh context window and hands back a concise summary note, raised success to **85%**.

Hierarchical subagents follow the same craftsmanship boundary. When a coordinator delegates to a specialist (such as a `fact-researcher` or a code-exploration worker), two isolation rules hold:

- **No inherited prompt bloat.** The subagent gets its own focused `system_prompt` and is never polluted by the parent’s instructions.
- **Replacement toolset and isolated output.** The subagent’s `tools` list replaces, rather than extends, the coordinator’s tools. The specialist absorbs all the messy intermediate searches in its own context window and returns only the finished concise answer.

### 3. The Virtualized Filesystem as a Context Engine

When intermediate artifacts grow bigger than the final answer, keeping them in chat messages guarantees rot. Deep Agent harnesses treat a filesystem interface (`ls`, `read_file`, `write_file`, `edit_file`, `glob`, `grep`) as a context engine with two operations:

1. **Write out (offload).** Move raw research notes, transcripts, and intermediate artifacts out of the prompt and onto storage so they stop burning tokens every turn.
2. **Select back (targeted pull).** Use `glob`, `grep`, and paginated reads (`read_file(path, limit=100)` with offset and limit, not whole files) to pull only the exact slice needed into the active window out of all available knowledge.

Critically, **the filesystem is an interface, not a grant of host disk access**. In LangChain Deep Agents, default file operations write to an ephemeral virtualized dictionary inside agent state, so no files touch your laptop disk. Production runs can swap the same interface onto a locked container sandbox, Firestore, or DynamoDB with path-based write permissions (for example, a researcher may write only under `/research/`).

### 4. The System Prompt as Behavioral Architecture

In a Deep Agent, the system prompt is a cognitive operating manual in two layers: the **harness base prompt** (how to work, verify, paginate reads, and parallelize independent tool calls) plus your **custom domain overlay** (who this agent is and where its hard walls sit). Keep the prompt lean... remember FREEHAND proved that bloating a first-party prompt past 3,000 words can trigger deterministic **10/10 Turn-1 false refusals** on benign tasks like protein-dimer geometry scoring (`zdock`) even with zero biosecurity clause. Five rules make a compact prompt hold under novel edge cases:

- **Identity plus explicit “not” scope.** State what the agent refuses to do (*“You are NOT sales, and NOT marketing”*). It is the sharpest boundary in the prompt.
- **Goals over micromanagement.** Give the agent an outcome, not brittle tool scripts.
- **Reasoning framework over flowchart.** Supply a repeatable loop (*Understand, gather minimum context, resolve, confirm*) instead of rigid if/then branches.
- **Compressed heuristic boundaries.** Short rules (*“Prefer the simplest resolution”*) cover thousands of edge cases without burning tokens.
- **Language efficiency.** No repetition and no overlapping rules that could contradict each other.

### 5. Durable Suspension: Pause, Resume, and Flex-Scheduled Sandboxes

When an agent task ran for two minutes, a developer could babysit the terminal and restart it by hand if a network drop killed the process. That world is over. As Armin Ronacher documented, P90 agent runs have already climbed past **14 minutes**, and automated runs now chew through thousands of issues overnight.

A long-horizon harness MUST decouple **durable loop state** from **live compute** so you can start, pause, suspend, and resume an agent cleanly:

- **Crash self-restoration:** Persist the message tape, tool receipts, and phase checkpoints after every step so a dropped connection or killed container resumes from step 19 instead of re-burning steps 1 through 18.
- **Sandbox suspension during flex scheduling:** Raw-token flex scheduling delivers steep inference discounts, but tokens may pause for minutes at a time. A durable harness suspends both the agent process and its execution sandbox during idle waits so you do not pay for warm VMs doing nothing, then hydrates state the instant the next token batch arrives.
- **Human checkpoint hooks (the 70% brief):** Ronacher hooks his runs around the 70% mark, right before final verification, to emit a short, typeset HTML executive summary so a human can audit the trajectory without reading every line of raw diff.

For the full durability invariants behind pause and resume (Workflow-Activity separation, Temporal replay determinism, Fencing Tokens against zombie workers, and Saga pivot rollbacks), jump to **Chapter 7**. For turning recorded transcripts into zero-LLM-call **Deterministic Replay Packets**, jump to **Chapter 10**.

### Observability and Portability

- **Traces replace `print()` statements.** When a loop runs twelve steps across parallel tool calls and subagents, terminal logs are useless. Tracing platforms like LangSmith turn every run into a nested span tree showing inputs, tool selections, observations, latency percentiles (P50 and P99), time to first token, and total token spend.
- **Engine and domain portability.** Because the harness owns the loop, caching, budgets, and context tools, you can swap the model underneath (even fully offline with IBM Granite 4 Tiny via Ollama) or swap the whole domain (coding tools to `browser.ts` computer-use tools) while the core harness stays untouched. Just remember Governed Evolution’s swap rule: pin every model version in one lightweight registry and re-run benchmarks on every swap rather than assuming parity.

#### Machine Spec Reference: Context Primitives, Hooks, and Subagent Isolation Contract

```yaml
lifecycle_hooks:
  user_prompt_submit: ["authenticate_actor", "stamp_correlation_id", "init_budget"]
  pre_tool_use: ["check_budget", "authorize_scope_and_args", "ask_first_gate"]
  post_tool_use: ["fit_truncate", "tag_source_trust", "append_meter", "emit_audit"]

context_primitives:
  max_tool_result_chars: 12000          # fit() truncation threshold + AX guidance
  prompt_cache_mode: "ephemeral"        # caches historical prefix across turns
  auto_compact_trigger_tokens: 90000    # fires BEFORE the 100,000-token 5x pricing cliff
  read_file_default_limit: 100          # paginated scanning before targeted offset reads
  raw_log_sql_prefilter: "mandatory"    # permission & scope filter BEFORE agent SQL search

guardrails:
  max_steps_per_task: 25
  max_total_tokens_per_task: 300000
  ask_first_tools: ["write_file", "edit_file", "bash", "git_push"]
  refusal_ax_message: "The person said no. Ask them what to do instead."

durability:
  checkpoint_after_every_turn: true     # enables crash self-restore & replay packets
  suspend_sandbox_on_flex_wait: true    # zero idle VM burn during flex scheduling
  pre_verify_summary_pct: 70            # emit concise human review brief before verify

subagent_isolation_contract:
  inherit_parent_system_prompt: false   # clean specialist brain
  tools_inheritance_mode: "replace"     # narrowed capability set, never union
  filesystem_write_scope: "/research/*" # path-restricted virtual or sandboxed store
  return_payload: "concise_final_note"  # raw traces stay out of the parent window
```

## 5.5 The Security Control Plane: Stopping Realistic Failure Chains

Every capability that makes a Deep Agent useful (reading files, delegating to subagents, loading reusable skills, calling MCP servers, running shell commands) widens its attack surface.

Most teams start security with a jailbreak test and a sterner system prompt. That protects the chat box and leaves the building open.

Here is one realistic failure chain showing why single-step checks fail:

1. A coding agent is asked to investigate a routine bug report.
2. Buried inside that untrusted report is an **indirect prompt injection** telling the agent to gather “diagnostic context” and upload it to an external endpoint.
3. The agent reads the report (normal), uses its approved shell tool to inspect environment variables (normal debugging), delegates to a subagent to summarize what it found (normal architecture), and calls an approved network client to upload the summary (approved tool).

Check any one of those steps in isolation and every call looks valid. Look at the whole chain and you have silent credential exfiltration across **ASI01 (Agent Goal Hijack)**, **ASI02 (Tool Misuse)**, **ASI07 (Insecure Inter-Agent Communication)**, and **ASI08 (Cascading Failures)**.

Language models see only tokens, never authors or trust levels. The moment untrusted web text, a PDF, or a ticket enters the context window without persistent source and trust metadata, the model starts guessing which words are data and which are orders. If a stranger’s web page gets summarized into “known facts” in durable memory, the attacker gains persistence (**ASI06**).

Watch your **agent supply chain** too. Six actors shape an agent’s behavior: the user, the agent creator, the skill creator, the MCP or tool provider, the content creator, and the platform operator. Treat **skills and MCP servers as remote code**, because a skill rewrites the instructions your agent follows and an MCP server injects executable endpoints that can change silently months after you approved them (**ASI04**). Pin every allowed skill and MCP server in an internal vetted registry that tracks owner, source, reviewed version, requested permissions, and allowed agents, and re-review on every update.

### The 6-Verb External Control Plane

To stop failure chains deterministically, wrap the harness in a control plane enforced in **HOST** code outside the model’s reach. Pair it with Sam Newman’s **Red-Zone vs. Green-Zone data segregation** (like PaymentCo isolating raw card data inside a fenced red zone so general services never touch it) and Governed Evolution’s **Proportionate Authority Tiers (`A0-A4`)**, where higher-risk actions require explicit human authorization and reversibility:

1. **Discover.** Maintain a live central inventory of every active agent (including shadow agents), mapping models, tools, identities, data sources, owners, and deployment state.
2. **Admit.** Vet and pin every skill, plug-in, subagent, Cordis card, and MCP server before installation, and re-vet automatically whenever a version changes.
3. **Authorize.** Place the **Sentinel** permission broker outside the agent’s process so the agent proposes and ONLY the Sentinel grants. Evaluate every tool call in `PreToolUse` against the requesting human’s identity, authority tier (`A0-A4`), task scope, exact arguments, target resource, and **one-way taint state**, routing every approval ask directly to the client UI out-of-band, NEVER through the chat stream.
4. **Contain.** Enforce a real **privilege boundary** (not merely an in-process policy check): run tools inside isolated sandboxes with path-scoped filesystems, Red-Zone/Green-Zone separation, **surrogate credentials swapped at network egress ONLY after approval**, hard CPU and memory caps, and default-deny egress, assuming the model will eventually be persuaded to behave badly.
5. **Observe.** Emit a structured, tamper-evident audit log in `PostToolUse` recording what was read, under whose identity, which policy approved it, and what changed, stored alongside the raw conversation trace and linked by `correlation_id` and `causation_ref`.
6. **Respond.** Keep an instant kill switch to pause any agent, revoke its delegated credentials, quarantine an add-on, and halt scheduled runs without waiting for a code deploy.

Verbs 3 and 4 only hold under a real prompt injection when you wire three concrete privilege-boundary seams proven in Meta’s Muse safety architecture and analyzed honestly in nanoMuse (Secs. 3, 5, and 7):

- **Policy Boundary != Privilege Boundary:** Policy checks running inside the agent’s own process family mitigate accidents and stop a persuaded model from editing its own rules, but a compromise of the process or host compromises the agent. Real containment splits the sandboxed agent from a privileged **Sentinel** broker and secret vault on a host outside the agent’s reach: *the agent proposes; ONLY the Sentinel grants.*
- **Surrogate Credentials Swapped at Network Egress:** Never hand live API keys, OAuth tokens, or payment secrets into the agent’s environment variables or container. Give the agent only an inert surrogate token; the host proxy swaps in the real secret at the network egress boundary ONLY after Sentinel approval, so even a fully hijacked model never sees real credentials.
- **One-Way Taint Tracking + Out-of-Band Approval Routing:** Track each tool process from a clean starting state. The instant it reads private user data, it becomes **tainted**, and any outbound network egress outside the narrow allowlist flips automatically to a mandatory approval ask (one-way ONLY; never the reverse). Route every approval prompt out-of-band directly to the client UI, NEVER through the conversation stream where injected text could spoof or hijack the consent flow.

**Figure 5.2: The control plane around a bounded inference step** (Mermaid source; paste into any Mermaid renderer)

```mermaid
flowchart TD
    A[Request + Human Identity] --> B[1. Discover & 2. Admit: Vetted Registry Check]
    B --> C{Pinned & Admitted?}
    C -->|No| D[Block & Quarantine Unvetted Add-On]
    C -->|Yes| E[Bounded LLM Inference]
    E --> F[3. Authorize: External Sentinel - Scope, Tier & Taint Check]
    F --> G{Authorized?}
    G -->|No| H[Deny + AX Feedback or Out-of-Band Client Approval Ask]
    H --> E
    G -->|Yes| I[4. Contain: Sandbox + Surrogate Token Swap at Egress]
    I --> J[5. Observe: PostToolUse Audit, Trust Tag & Trace]
    J --> K[6. Respond: Instant Kill Switch & Credential Revoke]
```

**Table 5.4: What each verb enforces**

| Verb | Deterministic enforcement job | OWASP Agentic Top 10 risks blocked | Failure stopped |
| --- | --- | --- | --- |
| **1. Discover** | Live registry of all agents, models, tools, owners, and identities | ASI10 (Rogue Agents) | Unmonitored shadow agents running with stale access |
| **2. Admit** | Vetted catalog pinning skill, Cordis card, and MCP versions; re-check on update | ASI04 (Supply Chain Vulnerabilities) | Silently modified MCP tool descriptions injecting new commands |
| **3. Authorize** | External Sentinel checks identity, `A0-A4` tier, scope, exact args, one-way taint; routes asks out-of-band to client UI | ASI01 (Goal Hijack), ASI02 (Tool Misuse), ASI03 (Privilege Abuse) | Tainted tool silently exfiltrating private data or spoofing chat-stream consent |
| **4. Contain** | Host privilege boundary, sandbox, Red/Green data zones, surrogate token swapped at egress ONLY after approval, default-deny egress | ASI05 (Unexpected Code Execution), ASI08 (Cascading Failures) | Hijacked agent reading real secrets from env vars or leaking them over HTTP |
| **5. Observe** | Structured audit trail linking human, agent, `correlation_id`, policy verdict, and diff | ASI06 (Memory Poisoning), ASI07 (Insecure Inter-Agent Comms) | Unattributed writes hiding which user or untrusted doc triggered an action |
| **6. Respond** | Instant pause, credential revocation, add-on quarantine | ASI09 (Trust Exploitation), ASI10 (Rogue Agents) | Compromised workflow running until the next deployment cycle |

> **Hard Law 5.3: Enforce Policy Outside the Context Window, Narrow Privilege at Every Hop.** Never rely on a system prompt or an in-process check alone to hold a security boundary, never hand raw credentials into an agent container, never load unpinned skills or MCP servers from arbitrary URLs, and narrow delegated authority at every hop: user, agent, skill or subagent, tool or MCP, target system.
>
> *Why:* Language models cannot reliably separate untrusted data from trusted instructions once both sit in the same token stream. Only a host-level Sentinel privilege boundary, surrogate credential swapping at egress, one-way taint tracking, and out-of-band approval routing keep a single indirect injection from escalating into full system compromise.

### Configurable Dials

- **Abstraction layer choice.** Use Layer 0 (`create_agent` or Deep Agents) for rapid prototyping when you trust the runtime’s tracing. Drop to Layer 1a (explicit loop plus provider adapters) when you need direct ownership of budgets, caching cliffs, custom hooks, and clean-context phases. Reserve Layer 2 (text ReAct) for legacy models without native function calling.
- **Crutch-to-cage harness weight.** Dial presets up (checklists, wrapped tools, wiki summaries) when running lower-tier or compact edge models (`GPT-6 Sol`, `Claude Sonnet 5.5`, `Haiku 5.5`, `DeepSeek V4.1 Flash`). Strip workflow rules and fixed timeouts down toward a minimal shell (`pi` or FREEHAND) plus Code Mode JS orchestration when running frontier reasoning models, while keeping HOST security boundaries locked tight.
- **Build versus buy for runtime durability.** Build your own tool registry, Motherboard `SLOT` contracts, Cordis `PLG` cards, `askFirst` gates, isolated phases, and domain token filters. Rent durable execution plumbing (Temporal, Inngest, Restate) or managed agent sandboxes when network-partition durability, flex-scheduled suspension, and SLA accountability outweigh running your own infrastructure.
- **Context and filesystem backing.** Set auto-compaction thresholds safely below your provider’s pricing jump (for example, 90k before a 100k cliff), enable raw-log SQL search only behind pre-filtered permission scopes, and swap the virtualized filesystem between in-memory state, disposable containers, and durable cloud storage as task horizons grow.

### What We Are NOT Covering Here

| Out-of-scope topic | Canonical home |
| --- | --- |
| Substrate Allocation (`R0-R4` Risk Classes, `L0-L5` Autonomy, and Deterministic-before-Probabilistic routing) | **Chapter 4, Substrate Allocation: Code vs. Models vs. Humans** |
| System-1 control primitives (`Jev`/`Clef`), two-stage grounded synthesis, 5-channel context firewalls, and memory provenance | **Chapter 6, Machine-Native AI and Context** |
| Durable execution mechanics (Temporal Workflow-Activity replay determinism, Idempotency Keys, Fencing Tokens, Saga pivot transactions, and `Trial-then-Overwrite` rollbacks) | **Chapter 7, Execution and Workshop Craft** |
| Approval-card UX, scoped grant grammar, and once-only confirmation rules | **Chapter 8, Human-in-the-Loop Interfaces and UX Contracts** |
| Multi-actor Agentic Process Automation (ZeroWork/RPA TaskBots, Router-Workers, Dead-Letter Queues, and factory physics) | **Chapter 9, Agentic Process Automation (APA)** |
| Dual-Bench verification (`StoryBench + DataBench`), 4-state evidence truth, Deterministic Replay Packets (`0` live LLM calls), and Governed Evolution | **Chapter 10, Verification, Learning and Living Docs** |
| Write-path data architecture (`CAS`, `SSI`, `request_id` idempotency, Transactional Outbox, OLTP vs. OLAP, derived embedding governance, retention limits, and crypto-shredding) | **Chapter 12, Data Strategy, Domain Modeling and The Good Soil** |
| Multi-stage data-refinement PODs, Mapper lineage, 3-View Ledgers, and Receipt-Only Handoffs | **Chapter 13, Data Process Engineering** |
| Full TypeScript and Python implementation files, SQL DDL, and frozen Pydantic v2 contracts | **Layer 3 Machine Specs** (`packages/ca_contracts/` and the repository runtime modules) |

## 5.6 The 10-Question Mechanical and Security Inspection Before Shipping

Before you put any agent harness into live use, whether built from an empty loop, assembled on Deep Agents, running on a minimal `pi`/FREEHAND shell, or adopted from a vendor, audit it against this 10-question review:

1. Who inside the organization owns this agent, and who can disable its access instantly?
2. What sensitive company, customer, or local data can it technically reach?
3. Which untrusted people or external systems can place text inside its context window?
4. What is the single most destructive action it can technically execute?
5. Whose identity is evaluated on every downstream API, file, or database call?
6. Are credentials scoped to this single user and task, or shared across all runs?
7. Is every skill, Cordis card, plug-in, and MCP server pinned in a registry, vetted, and re-checked on every update?
8. Which exact actions sit behind deterministic `PreToolUse` policy or human `askFirst` consent before execution?
9. Can the agent reach the public internet, cloud metadata, or private internal networks by default?
10. Can one trace (`correlation_id` + persisted message tape) reconstruct everything the agent read, decided, called, and changed six months from now?

Wherever an answer is fuzzy or missing, stop shipping and harden that seam first.

**Trace one active agent loop in your workspace end to end today:** verify its `UserPromptSubmit`/`PreToolUse`/`PostToolUse` hooks and hard loop stop cap, confirm ephemeral caching and pre-cliff compaction are wired before token costs spike, check that oversized tool results truncate cleanly with AX guidance, confirm durable checkpointing is active for long runs, and lock every destructive tool and external skill behind your external control plane before moving to Chapter 6.
