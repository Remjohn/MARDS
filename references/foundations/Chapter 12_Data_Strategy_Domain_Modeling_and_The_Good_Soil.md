---
title: "Chapter 12: Data Strategy, Domain Modeling and The Good Soil"
section_id: "ch-12-data-strategy-domain-modeling-good-soil"
pillar: "Master Principles Manual - Chapter 12 (Data Strategy, Domain Modeling and Sovereign Data Ethics)"
layer: "Standards"
status: "DRAFT_READY_FOR_REVIEW"
voice_register: "TTT-07 Warrior / TTT-04 Craftsman"
---

# Chapter 12: Data Strategy, Domain Modeling and The Good Soil {#ch-12-data-strategy-domain-modeling-good-soil}

:::context

Everyone in tech talks about AI models as if the model weights were the business. They are not.

Base models are already a fast-cheapening commodity. Public internet text is drying up: major publishers now lock down crawlers (45% of Google's C4 training corpus is restricted) while the open web floods with synthetic AI outputs that degrade future models trained on them. As Chip Huyen documents across the AI industry, only three competitive advantages exist: technology, distribution, and **proprietary data**. Big Tech shares the model technology and owns digital ad distribution. That leaves **clean, structured, real-world local data** - fed by ethical, consent-verified street capture of high-context neighborhood demand, verified video craft proof, and idle capacity clocks, what we call **The Good Soil** - as the deepest technical moat a Data Activation company can build.

Calling yourself a "data company" while dumping sloppy JSON blobs into unguarded tables is NOT a moat. It is a swamp - what Joe Reis and Matt Housley call a **WORN** ("Write Once, Read Never") dumping ground that turns promising data systems into internal superfund sites. Over 50% of Business Intelligence (BI) failures happen before a single chart is drawn, because teams skip business requirements, starve definitions of context, and sprint straight into database tools. Ludwig Wittgenstein's warning opens Martin Kleppmann's chapter on data models for a reason: **"The limits of my language mean the limits of my world"**. A data model is a wayfinding map across a complex information landscape. It does not merely store rows on disk; it governs how every human Operator, every analytical query, and every AI agent thinks about reality.

This chapter sets our complete Data Strategy: how we model local reality with zero ambiguity, separate authoritative writes from fast analytical views, lock down bitemporal lineage and write-path integrity against concurrency bugs and coding-agent SQL slop, govern derived vector embeddings with zero privacy side-doors, and enforce sovereign data ethics that win town trust instead of copying Big Tech surveillance.

**Scan headline:** Models Are Commodities. Clean Domain Models and Sovereign Local Data Are the Moat.

**Main message:** Raw storage is cheap and base LLMs are interchangeable; the real moat of a Data Activation company is **how cleanly it models local reality, protects the write path, and derives fast truth from one immutable source of record**. Reverse-engineer every schema from real decisions, separate live operational locks from analytical scans, preserve bitemporal and causal provenance on every claim, block privacy side-doors in derived vectors, and treat personal privacy as a non-negotiable human decision right.

:::

---

## 12.1 Why Domain Modeling Is Your Real Technical Moat {#sec-12-1-domain-modeling-moat}

Ask any founder why their AI agents hallucinate, burn ten times too many tokens, or miss obvious local business opportunities, and they blame the prompt or the model size.

Wrong layer. Look at the empirical proof across modern AI engineering:

* **Doing the right task beats data, and data beats compute.** Diogo Almeida, co-author of GPT-4 and InstructGPT, corrects Richard Sutton's Bitter Lesson for real software: **algorithms do not beat data, and compute does not beat task clarity**. Data quality beats raw scale every time - Gunasekar et al. trained a tiny **1.3B** coding model on just 7B curated tokens that beat vastly larger models.
* **Clean schemas let a 4B model crush a 235B giant.** In Snorkel AI and UC Berkeley's `FinQA` benchmark, a **4-billion-parameter** model trained for under **$500** beat its **235-billion-parameter** sibling (~60% vs. 51% pass@1) purely through verified SQL tables and disciplined querying. Why did the 235B giant fail? Not weak reasoning - it failed from **schema hallucination** (inventing columns that did not exist), **context flooding** (running lazy `SELECT *` scans that drowned its window), and **poor error recovery**.
* **Domain modeling beats prompt engineering.** As Jason Liu (*Instructor* / Pydantic structured outputs) puts it: once your code, prompt, and schema share one typed domain object, engineering shifts **into domain modeling rather than prompt engineering**. Cloudflare's Neolab proved the exact math in production: placing fast System-1 extraction (`Cleric`) and decision (`Cleft`) models over strictly typed structures slashed LLM calls from 5 down to 1, cut spend by **72%**, and cut token burn by **94%**.

In Operation Cavalier Activation, this engineering truth hits Main Street directly. Two shops twenty yards apart hold the exact same physical opportunity: a bakery whose ovens sit 80% idle at 3:00 PM and 180 local soccer parents hunting for a fast family dinner at 5:15 PM. Without a sharp data model, those two facts stay trapped as unstructured chatter in separate heads.

### Decision-Driven BI Lineage: Kill "Linear Shortcuts" Before Writing Code

We break that paralysis with **Reverse-Engineered Schema Capture**: we NEVER hoard speculative "big data" hoping someone finds a use for it someday. We start from the exact local decision we want to activate (the **Supreme Guiding Product Question**), define the minimal schema columns needed to drive that decision, and reverse-engineer our Busy Block 3-Question sidewalk interviews and Silent Block consultations straight from those columns.

Bert Brijs (*Business Analysis for Business Intelligence*) exposes why most analytics teams fail this step. Under budget and schedule pressure, teams build **"linear shortcuts"** - settling for a single lazy correlation (like an $R$ of 0.65) and blinding themselves to the wider root causes driving real outcomes. Worse, growing companies bleed speed across **Three Deltas**:

1. **Delta 1 (Signal Registration):** how long real street signals take to reach records before middle layers filter or distort them.
2. **Delta 2 (Interpretation):** how long it takes to validate what the signal means and weigh real alternatives.
3. **Delta 3 (Operational Adaptation):** how long it takes to turn insight into changed behavior on the ground.

Good local BI compresses all three deltas through **Information Democracy** (putting clean evidence straight into the hands of Operators and Business Owners rather than locking it inside ivory-tower reports) and **Reciprocity**: the only reliable way to capture honest field data from busy owners or operators is to hand them back sharper operational intelligence than they could ever assemble on their own. When wiring automated operational loops, separate Brijs's three explicit variable classes cleanly: **Control variables** (the target safety, budget, and SLA bounds), **Essential variables** (live observed ground state), and **Action variables** (the exact levers permitted to steer).

And hold Brijs's **Fourth Law** close: **"Measure only what you can measure, but... don't forget to manage the immeasurable"**. When Brijs surveyed 85 ICT professionals on what makes an "efficient restaurant" or "efficient house," over 80% reduced both to raw throughput and speed - almost nobody mentioned warmth, comfort, or trust. Follow analyst Gerard Wolfs's rule: **"Always look for the story behind the figures"**. Managing Main Street strictly by numbers is like describing a neighborhood by reading street names off a map.

### Conceptual, Logical and Physical Clarity (Wayfinding Over Jargon)

Steve Hoberman (*Data Modeling Made Simple*) gives us the cleanest way to test whether a schema actually works: treat it as a **wayfinding map**. When Hoberman got lost before dawn in France with no shared spoken language, a gas station attendant drew lines for streets, circles for roundabouts, and two boxes for origin and destination - zero clutter, zero guesswork, straight to the door.

A data model delivers two things when built right: **Communication** (both *during* design, when teams hash out whether `Ingredient` differs from `Raw Material`, and *after*, as a shared map for new engineers) and **Precision** (so two readers NEVER look at the same box and read two different rules). To protect that precision, we lock three Hoberman disciplines into every CAE schema review:

* **Pick the right "camera settings" and keep models "on the ground":** Choose scope (project vs. program), time (`Today` vs. `Tomorrow`), and perspective (`Business` vs. `Application`) explicitly, and build **on the ground** with concrete business terms rather than hiding complexity inside blurry "business clouds" (`Document`, `Item`) or generic "database clouds" (`Object`, `Attribute`).
* **Separate Conceptual, Logical and Physical models cleanly:** Like a photographer's proof sheet, film negative, and printed photo, our **Conceptual Data Model (CDM)** locks the basic, critical business concepts and vocabulary; our **Logical Data Model (LDM)** locks technology-free entities, attributes, domains, and keys; and our **Physical Data Model (PDM)** translates that negative into tuned PostgreSQL tables, indexes, and partitions.
* **Ban the Three Precision Killers and enforce Domains at the gate:** Never ship (1) **weak definitions** (where nobody knows if a `Job Applicant` counts as an `Employee`), (2) **dummy data** (shoving fake values like `99` or `Not Applicable` into required columns to dodge constraints), or (3) **vague verbs** (`associate` or `have` instead of concrete actions like `place` or `redeem`). Assign every attribute an explicit **Format, List, or Range Domain** so garbage values (`R2D2` inside a cent column, or February 30th in a date field) get rejected BEFORE touching disk.

That is why we **unslop the vocabulary BEFORE a single table is created**. Borrowing extractive Silicon Valley nouns (`merchant`, `lead`, `impression`, `software_fee`) drags predatory platform assumptions straight into your database. Naming entities cleanly (`Business Owner`, `Production & fulfillment`, `Care Deposit`, `Evidence Moment`) locks **Meaning -> Representation -> Behaviour** across one unified system - matching the Dual-Bench standard where every concept ties its human definition to its exact schema fields and runtime rules. Remember the boundary too: a schema can be structurally valid yet semantically wrong, or semantically clear yet operationally incomplete. Models make meaning inspectable; human judgment verifies whether that meaning is true.

:::axiom

**Announce - Hard Law 12.1: Model Reality First; Reverse-Engineer Capture From Decisions.** Never create a table or collection script by dumping raw unstructured blobs "just in case"; start from the exact human or machine decision to activate, unslop entity definitions and domains on the ground first, ban dummy data and weak verbs, and enforce explicit schemas at write time.

**Why:** Ambiguous schemas and linear shortcuts cause frontier models to hallucinate columns, drown context windows, and trap high-value local signals inside unusable WORN data swamps.

:::

---

## 12.2 The Polyglot Data Model: Relational Core, Qualified Graphs and Bounded Simplicity {#sec-12-2-polyglot-data-model}

Here is the trap that wrecks ambitious startups: reading a distributed systems textbook and immediately spinning up six separate databases (MongoDB, Neo4j, Elasticsearch, Snowflake, Kafka, and Redis) before serving a hundred real shops.

Martin Kleppmann, Sam Newman, and Joe Reis & Matt Housley all fire the exact same warning shot. **Architecture is strategic (the what, why, and when); tools are tactical (the how)**. If a single machine and a **Modular Monolith** (clean internal domain boundaries inside one deployable codebase) do the job cleanly, do NOT open Pandora's box of distributed infrastructure prematurely. Reis & Housley call blind copying of Big Tech clusters **cargo-cult engineering** and **resume-driven development**. Instead, anchor on **immutable, Lindy-effect foundations** (SQL, relational engines, embedded files, object storage) and make **reversible "two-way door" choices** that keep switching costs low - ignoring vendor **benchmark wars** that compare a 787 jet against a Tesla Model S Plaid using cherry-picked datasets.

Knowing *which* representational model fits *which* shape of local truth is a superpower. Our Data Strategy combines **four clean data models** inside one tight, low-moving-parts stack: `SQLite` at the local edge, `PostgreSQL 17.6` at the core, and `DuckDB` for local analytics.

### 1. Relational + JSONB Hybrid Core (Party/Role Separation, Fixed-Asset Capacity and Data Outlives Code)

Edgar Codd's relational model has outlived fifty years of hype because it puts relationships in the open, eliminates update anomalies through normalization (1NF through 3NF), and lets a declarative query planner pick the fastest path automatically. Document stores (`JSON` trees) fit isolated one-to-few records loaded whole, but they collapse the moment data becomes an interconnected **many-to-one** or **many-to-many** web.

Local towns are pure many-to-many webs: one neighbor visits twelve shops, holds an `ACTIVE_REGULAR` role at the bakery while acting as a `NEWCOMER` at the barber, and joins three community groups. That is why CAE anchors on a **normalized relational core** using a universal Party/Role pattern (`ca_party` separating living people and organizations from their time-bound roles and relationships, matching Hoberman's abstraction of a `Person` playing multiple `Roles`). We apply the same concrete entity discipline to **fixed-asset capacity** (such as bakery oven slots, barber chairs, or Tuesday 2:00-4:30 PM quiet tables): model physical assets, availability windows, and utilization events as explicit relational entities - distinguishing **strong entities** (standalone identity like a Shop or Neighbor) from **weak entities** (dependent identity like a specific Order Line or Capacity Slot) - rather than burying capacity inside free text. Native PostgreSQL **`JSONB`** is reserved strictly for flexible, self-contained nested leaf metadata where rigid columns would cause pointless table shredding.

One hard law governs every table on disk: **Data Outlives Code**. Application code deploys in minutes, while rows written five years ago stay on disk. Every schema migration MUST preserve:

* **Backward compatibility:** new code reads old rows cleanly via defaults and safe nulls.
* **Forward compatibility:** old code ignores new fields without stripping them on update.

NEVER let external modules reach directly into another domain's internal tables. Sam Newman calls that **Content Coupling** (or *pathological coupling*), and Jeff Bezos's famous API mandate banned direct cross-team database reads for the same reason: it destroys information hiding and turns clean boundaries into a distributed ball of mud.

### 2. "Things, Not Strings," Entity Resolution and Wikidata Qualified Statements

In *Knowledge Graphs* (carried forward from our Chapter 12 baseline), Kejriwal, Knoblock, and Szekely distill the central rule of real-world knowledge representation: **model things, not strings**.

The bare string "Marco's" is hopelessly ambiguous on its own - is it the bakery on Main Street, the pizzeria three towns over, or a supplier? A clean knowledge model resolves duplicate mentions into canonical unique entity IDs (**Instance Matching** / entity resolution), reinforced by what Reis & Housley describe as **Master Data Management (MDM) golden records** that harmonize standardized addresses, shop identifiers, and partner identities across disparate feeds. Entity resolution MUST run deterministic-first (exact normalized keys, verified phone/address/tax IDs) before any fuzzy or probabilistic matching, and ambiguous candidate merges MUST route to human review with full audit receipts so two distinct local businesses never silently collide into one corrupted record. Within this graph, strictly separate **Entities** (shops, neighbors, corridors) from **Literals** (strings, dates, cent amounts), and model **Events** (a Friday Proof Drop, a Crisis Visit, a Thursday Welcome Dinner) as **second-order entities** linking people, places, and timestamps.

Even stronger for CAE is adopting the **Wikidata Qualified Statement Model** over bare `(subject, predicate, object)` triples. Bare triples shatter on local nuance: `(Shop A, offers_special, Garlic Mash)` drops *when* it runs, *who* verified it, *what* units and price apply, and *which* claim replaced an older one. Wikidata attaches three mandatory layers to every factual claim:

* **Qualifiers (`n-ary` context):** time intervals (`start_time` / `end_time`), units of measure, and daypart scope (e.g., *Tuesday 2:00-4:30 PM only*).
* **References (provenance):** a direct pointer to the authenticated primary source (`evidence_moment_id`, field audio clip, or verified receipt) so anyone can inspect trustworthiness.
* **Rank (`preferred`, `normal`, `deprecated`):** never pretend local reality is static or contradiction-free. When a shop updates hours or pricing, mark the old statement `deprecated` and promote the verified update to `preferred` without erasing history.

### 3. Pragmatic 3-Tier Graph Traversal and the Two-Graph Boundary

Variable-hop many-to-many queries (*"find cross-store bundles linking a bakery, a coffee roaster, and a diner within 400 meters"*) turn ugly in pure SQL: Kleppmann shows a multi-hop traversal needing **31 lines** of brittle `WITH RECURSIVE` SQL versus **4 crisp lines** of **Cypher**.

Yet deploying heavy W3C Semantic Web stacks (`OWL`, `RDF/XML`, `SPARQL`, `SWRL`) for an operating local platform is academic quicksand. We run a clean **3-Tier Graph Graduation Path**:

1. **Tier 1 (Local Edge):** lightweight `SQLite` recursive CTEs for 1-to-2 hop corridor lookups and git-native `INDEX.yaml` project graphs.
2. **Tier 2 (Unified Core):** property graphs directly inside **PostgreSQL via Apache AGE (Cypher)** - keeping relational tables, `JSONB`, `pgvector` embeddings, and graph traversals under one ACID roof with zero extra servers.
3. **Tier 3 (Scale-Out Analytics):** dedicated graph engines (`Neo4j GDS`) ONLY when multi-county community detection genuinely outgrows PostgreSQL.

Enforce one structural firewall from the Dual-Bench Architecture Manual: **keep two graphs permanently separate**. The **product's local knowledge graph** maps live businesses, neighbors, needs, corridors, and services. The **StoryBench project graph** maps doctrine, standards, code paths, tests, and evidence. Never mix operational town data and engineering documentation inside one tangled store.

### 4. Kimball's 4-Step Dimensional Modeling and the Enterprise Bus Matrix

Normalized 3NF tables protect operational writes, yet they crawl on cross-town analytical scans and frustrate human analysts. Ralph Kimball and Margy Ross (*The Data Warehouse Toolkit*) frame the analytical architect's role with the **Publishing Metaphor**: you are a *publisher of the right data*. Your backroom staging area is the restaurant kitchen (strictly off-limits to user queries), while your presentation layer is the dining room - simple, legible, and fast.

Whenever we design an analytical star schema (such as `ca_corridor_demand_fact_rollup` for sub-5ms Silent Block pitch cards or Local BI scorecards), we execute **Kimball's 4-Step Dimensional Design Process** in strict order:

1. **Select the business process (never a department silo):** Model one natural operational process per fact table (e.g., street interviews, Care Deposit redemptions, corridor demand checks) and publish once so finance, operations, and field teams never argue over clashing numbers.
2. **Declare the grain first (always atomic):** State *exactly* what one fact row represents (e.g., *one verified neighbor request line item per interview*), capturing the most **atomic** grain available. You can always roll atomic facts up; you can NEVER un-aggregate a premature summary when a sharper question arrives.
3. **Choose rich, flat dimensions with integer surrogate keys:** Decorate each fact row with descriptive **Dimension Tables** (`Date`, `Corridor`, `Business`, `Neighbor Cohort`, `Offer/Promotion`) filled with full plain-English labels rather than cryptic codes. Always build an explicit **`Date` dimension** (day-of-week, holiday, season, weekday/weekend, local school calendar - none of which raw SQL date functions know). Join dimensions via meaningless **4-byte integer surrogate keys** (shielding history if operational IDs ever get recycled), ban `NULL` foreign keys in fact tables (point non-applicable rows to an explicit `"No Promotion in Effect"` surrogate row), retain transaction ticket IDs as **degenerate dimensions**, and resist **snowflaking** dimensions or building 25-dimension **"centipede"** fact tables.
4. **Identify the exact numeric facts:** Keep facts true to the declared grain and tag their math cleanly: **additive** facts (cent amounts, unit counts) sum across every dimension; **semi-additive** snapshots (wallet balances, daily inventory or oven capacity on hand) CANNOT be summed across dates (average them by dividing by the exact date count, never raw SQL `AVG()`); **non-additive** ratios (gross margin, conversion rate) MUST store numerator and denominator separately so queries take the *ratio of the sums*; and **factless fact tables** capture *what did NOT happen* (such as active local promotions that generated zero redemptions).

Tie every analytical mart together with **Kimball's Enterprise Data Warehouse Bus Matrix**: share standardized **Conformed Dimensions** (identical tables or strict mathematical subsets) and identically defined **Conformed Facts** across every process so multi-mart "drill across" queries never create stovepipe drift. Never treat analytical rollups as the primary write target.

---

## 12.3 Systems of Record, Derived Data and Separating OLTP From OLAP {#sec-12-3-systems-of-record-oltp-olap}

One architectural distinction from Martin Kleppmann clears away 80% of data confusion overnight: **every single dataset in your company is either a System of Record or a Derived Data System**.

* **System of Record (source of truth):** holds the canonical, authoritative version of every fact. New inputs write here FIRST, normalized so each fact lives in one home. If any cache, search index, vector store, or dashboard disagrees with the System of Record, the System of Record wins by definition.
* **Derived Data System:** any fast-read copy transformed from the System of Record - secondary indexes, full-text indexes, `pgvector` HNSW semantic indexes, materialized views, Kimball star schemas, DuckDB Parquet snapshots, and trained ML models. **If a derived dataset breaks or gets wiped, you delete it and rebuild it deterministically from the System of Record**.

Kimball states the operational twin of this law: **operational systems *turn* the wheels (one record at a time), while analytical systems *watch* the wheels turn (scanning thousands of rows at once)**. Copying a normalized OLTP schema verbatim onto a second server creates a useless "pseudo data warehouse" that still chokes joins and confuses users. Respecting that split unlocks four high-leverage capabilities.

### 1. Separate Live Transactions (OLTP) From Heavy Scans (OLAP) Locally

Row-oriented B-Tree engines (`SQLite`, `PostgreSQL`) excel at **OLTP**: reading and updating specific rows by key with predictable millisecond latency. Analytical **OLAP** scans do the opposite, sweeping millions of historical rows across just 3 or 4 columns (`corridor_id`, `category`, `week`, `demand_count`). Running heavy OLAP scans on live OLTP tables punishes paying users with row locks and I/O contention. Reis & Housley cite a real grocery chain analyst who ran `SELECT *` on a live operational inventory database and knocked it offline for three days.

Column-oriented formats (`Parquet`, `Apache Arrow` vectorized in-memory tables, and `DuckDB`) invert the disk layout: values from the same column sit contiguously, giving 10:1 compression ratios, aggressive column pruning, and vectorized CPU scans so a single Apple Silicon workstation crunches tens of millions of rows in seconds with zero cloud warehouse bill. That makes local `DuckDB` over `Parquet` the workhorse for analyzing ZeroWork CSVs, replay traces, and ML/LoRA dataset curation without touching the live transactional store. Respect the physical trade-off too: file-based columnar engines use **copy-on-write (COW)**, making single-row in-place transactional updates brutally expensive, so always load columnar analytics in batches or micro-batches. For repeated storefront and corridor dashboards inside PostgreSQL, precompute **Materialized Views** (`CREATE MATERIALIZED VIEW ...`) to turn million-row aggregations into instant lookups.

### 2. Immutability, Event Logs, CQRS and Reverse ETL Guardrails

Traditional CRUD tables trick engineers into overwriting history in place. Accountants knew better five hundred years ago: **never erase a ledger entry**. When a mistake happens, append a compensating entry so the audit trail remains intact.

Kleppmann captures the mathematical duality: **current application state is the integral of an immutable event stream over time, and a changelog is the derivative of state**. Splitting write-tuned event logs from fast-read views (**CQRS** - Command Query Responsibility Segregation) lets schemas evolve safely. When you need a new pitch card or BI rollup, stand up the derived view side-by-side from the historical log - just like 19th-century railways laid a third "dual-gauge" rail to switch track widths without stopping trains.

One warning from Reis & Housley whenever analytical outputs flow back into operational tools (**Reverse ETL**, such as pushing demand scores or partner priorities back into Operator queues): **Reverse ETL creates live feedback loops**. If a buggy scoring model feeds inflated bids or bad outreach priorities straight back into production without hard deterministic caps, the loop amplifies its own mistake until budget or town trust burns down. Put explicit bounds and monitoring on every derived write-back.

### 3. Kill Dual-Write Races With CDC, Outbox and Upstream Data Contracts

Watch how naive engineering teams permanently corrupt their own data. A Business Owner updates their offer, and application code makes two separate writes - one to PostgreSQL and one to a search index or cache. If two concurrent requests reorder over the network, PostgreSQL stores `B` while the search index permanently stores `A` with ZERO error thrown. If the process crashes between write 1 and write 2, both stores drift apart forever.

The fix requires zero fragile two-phase commit (`XA`) locks: funnel every mutation through ONE authoritative System of Record and publish downstream updates via **Change Data Capture (CDC)** or the **Transactional Outbox Pattern**. With an Outbox, application code writes the business row AND the outgoing event inside **one atomic database transaction**; an asynchronous worker tails the outbox table (or PostgreSQL write-ahead log via logical replication) to update search indexes, caches, `pgvector` embeddings, webhooks, and analytics in strict commit order. Pair CDC with explicit **upstream data contracts** (versioned agreements defining schema, extraction cadence, quality checks, and owners) so an upstream column rename never breaks downstream pipelines silently.

### 4. Bitemporal Reality, Device Clock Skew, Causal Lineage and Slowly Changing Dimensions

In street operations, Operators capture interviews and receipts on mobile phones that drop signal and sync hours later. Never confuse **Processing Time** (when your server received the packet) with **Event Time** (when the neighbor spoke on Main Street) - windowing by processing time turns an offline upload backlog into a fake demand spike.

Because phone clocks drift or get altered manually, log **three timestamps** on offline mobile sync events:

1. Event time per device clock.
2. Send time per device clock.
3. Receive time per server clock.

Subtract `(3 - 2)` to adjust for device clock skew.

Next, apply **Governed Evolution Addendum v1.1 (Patch 1)** across every operational and analytical ledger:

* **Bitemporal Time (`valid_time` vs. `recorded_time`):** Always store **`valid_time`** (`occurred_at`, when a fact became true in the physical town) separately from **`recorded_time`** (when the system ingested or corrected it).
* **Causal Workflow Lineage (`correlation_id` + `causation_ref`):** Stamp every derived event, alert, and state transition with a chain-wide **`correlation_id`** and immediate parent **`causation_ref`** so post-mortems can reconstruct *exactly* what the system knew at the millisecond a decision fired.
* **Four-State Evidence Truth:** Tag every claim and observation with its honest evidence class - `SPECIFIED`, `SIMULATED`, `TESTED`, `PRODUCTION_OBSERVED`, or unverified `REPORTED` - and NEVER auto-promote a claim without new proof. Remember the golden telemetry rule: **absence of telemetry is NOT proof of safety**.

Finally, handle changing descriptive attributes (like a shop moving pricing tiers, changing categories, or switching districts) using **Kimball's Slowly Changing Dimensions (SCDs)** rather than overwriting history blindly. In staging, compute a row-level **CRC checksum** across incoming dimension attributes so you detect changes instantly without grinding field-by-field comparisons across millions of rows.

:::evidence title="Kimball Slowly Changing Dimension (SCD) Strategy Matrix"

| SCD Type | Physical mechanism | What happens to historical facts | Primary CAE / Good Soil use case |
| --- | --- | --- | --- |
| **Type 1 (Overwrite)** | Overwrite attribute in place on existing dimension row | History is erased; old facts look as if new value always applied | Fixing genuine typos or formatting errors (never for business tier changes) |
| **Type 2 (Add Row)** | Insert a new dimension row with a fresh integer surrogate key + effective/expiration timestamps | History partitions cleanly; pre-change facts stay linked to old surrogate key | Primary workhorse: shop pricing tiers, partner active status, corridor boundaries |
| **Type 3 (Add Column)** | Add a `prior_value` column alongside `current_value` on the same row | Supports two simultaneous views ("alternate reality") for one transition only | Temporary side-by-side comparison during a planned county/district redistricting |
| **Type 6 Hybrid (2 + 3 + 1)** | Add new Type 2 row AND overwrite a `current_value` column across all rows for that natural key | Lets analysts slice history either as-was (historical column) OR rolled up as-is (current column) | Multi-year corridor cohort reviews needing both point-in-time accuracy and current taxonomy rollups |

:::

:::diagram title="Single Write Path, Bitemporal Outbox and Governed Derived Views (10 nodes)"

```mermaid
flowchart TD
    A[Field App & Web Inputs] --> B[Domain & Schema Write Gate]
    B --> C[PostgreSQL 17.6 System of Record]
    C -->|Single Atomic Tx| D[Transactional Outbox + Bitemporal Stamp]
    D -->|CDC / Worker| E[Full-Text GIN & Cache]
    D -->|CDC / Worker| F[Materialized Views & Star Marts]
    D -->|CDC / Worker| G[DuckDB & Parquet Local OLAP]
    D -->|CDC + Scope Stamp| H[pgvector HNSW Derived Index]
    F --> I[Silent Block Pitch Cards & Local BI]
    H -->|Strict RLS + Hybrid Order| J[Grounded AI Retrieval]
```

:::

Every input clears the schema gate into ONE System of Record; a single atomic transaction stamps `valid_time`, `recorded_time`, `correlation_id`, and `causation_ref` into the Outbox, which feeds four rebuildable derived views with zero dual-write races.

---

## 12.4 Write-Path Integrity, Concurrency and Anti-Slop Query Discipline {#sec-12-4-write-path-integrity-sql-hygiene}

Read-only bugs are annoying. **Write-path bugs are permanent**. Stateless services recover on restart; stateful databases remember your mistakes forever.

Even teams bragging *"we run an ACID database!"* quietly ship silent corruption because **SQL isolation labels are dangerously misleading**. Under standard Snapshot Isolation ("Repeatable Read" in PostgreSQL, misleadingly labeled "Serializable" in Oracle), two subtle concurrency bugs slip past naive application code:

* **Lost updates:** two concurrent workers read a `$1.00` Care Deposit or credit balance, subtract `$0.50` in Python memory, and write back `$0.50` - silently erasing an entire deduction.
* **Write skew and phantoms:** two transactions read the same precondition (checking whether a block already has an active category exclusive, or whether a neighbor used a monthly credit), both see zero conflicts, and both insert rows that together shatter the invariant.

Even flawless database transactions CANNOT stop **duplicate execution across flaky cellular networks**. When a mobile phone submits a credit deduction over weak signal, the server commits it, the response packet drops, and the app retries - executing a second transaction and double-charging the owner.

:::story title="The Horizon Shortfall: When Weak Write Paths Destroy Real Lives"

Between 1999 and 2019, hundreds of local sub-postmasters across Britain were prosecuted, bankrupted, and imprisoned for theft because their Post Office branch accounting system - Horizon - reported cash shortfalls in their ledgers.

Years later, forensic audits proved the shortfalls were NOT human theft. They came from software bugs and missing ACID transactional guarantees inside the underlying ledger, hardened by a legal presumption that computer output is infallible. Innocent local shopkeepers lost their livelihoods, their reputations, and in tragic cases their lives because engineers treated write-path integrity and end-to-end auditing as afterthoughts.

**Elevated takeaway:** When software touches real Main Street money, reputation, and livelihoods, sloppy writes are not "tech debt" - they are a moral failure. Never trust a database to guard invariants you did not explicitly enforce, test, and audit end to end.

:::

We seal our write path and query layer with **four non-negotiable engineering shields**.

### Shield 1: Atomic CAS, Integer Cents and Serializable Isolation on Money and Uniqueness

Never run Python read-modify-write arithmetic on balances or counters, and NEVER store currency in floating-point columns (store integer cents strictly: `2999`, `50`). Guard single-row mutations with **atomic Compare-And-Swap (`UPDATE ... WHERE version = expected`)** or atomic SQL increments, and enforce **PostgreSQL Serializable Snapshot Isolation (`SSI`)** plus hard database `UNIQUE` constraints on multi-row invariants like single-category block exclusivity and `$0.50` per-neighbor-per-month deduplication.

### Shield 2: End-to-End Idempotency Keys (`request_id`) and Fencing Tokens

Applying Saltzer, Reed, and Clark's **End-to-End Argument**, low-level TCP deduplication never protects against user retries or agent timeouts. Every state-mutating call MUST carry a client-generated unique **`request_id`** enforced by a database uniqueness constraint inside the same transaction so retrying a timed-out request executes **effectively-once** with zero double charges. On long-running leased workers, attach monotonically increasing **fencing tokens** so a paused "zombie" worker waking up after a garbage-collection pause or laptop sleep is rejected at storage immediately.

### Shield 3: Separate Integrity From Timeliness, Practice DODD and Vacuum Cleanly

Kleppmann splits the mushy word "consistency" into two crisp halves: **Timeliness** (seeing the newest copy instantly - relaxing it produces harmless *eventual consistency*) versus **Integrity** (zero lost, corrupted, or double-counted facts - breaking it causes permanent *perpetual inconsistency*). Always put **Integrity ahead of Timeliness**, and run periodic **self-auditing checksums** (cryptographic hashes / Merkle chains) plus live backup-restore drills so silent corruption surfaces early.

Adopt Reis & Housley's warning that **"Data is a silent killer"**: unlike code regressions that mostly appear on deploys, data breaks silently when upstream meanings drift or dead tuples pile up. Practice **Data Observability Driven Development (DODD)** - testing null counts, domain bounds, row-volume spikes, and schema conformance at every pipeline boundary - and maintain PostgreSQL **`VACUUM`** hygiene so dead update/delete tuples never bloat tables or poison query planner statistics.

### Shield 4: The 6-Rule Coding-Agent SQL Hygiene Gate and Postgres Index Checklist

Coding agents love generating SQL that passes toy unit tests and melts down in production. Every PR touching SQL or ORM code MUST pass six hard rules plus index verification:

1. **Zero `RBAR` (Row-By-Agonizing-Row) loops:** ban Python `for` loops issuing per-row `UPDATE` or `N+1` ORM queries; use single set-based bulk statements or joins.
2. **Zero production `SELECT *`:** fetch ONLY the exact columns required - stopping schema-drift breaks, enabling index-only scans, eliminating columnar I/O waste, and blocking agent context flooding.
3. **Index-safe predicates and row-explosion checks:** never wrap an indexed column in a function inside `WHERE` (e.g., `WHERE DATE(ts) = ...`), replace leading wildcards (`LIKE '%foo%'`) with indexed full-text search (`to_tsvector` + `GIN`), and audit many-to-many join keys against **row explosion** (where repeated keys on both sides multiply rows silently and crash memory).
4. **No lazy `UNION` / `DISTINCT` band-aids:** use `UNION ALL` for disjoint sets, and repair broken joins instead of hiding duplicates behind expensive `DISTINCT` sorts.
5. **Parameterized / prepared statements only:** eliminates SQL injection and reuses cached execution plans.
6. **Mandatory `EXPLAIN ANALYZE` + matching Postgres index type:** never guess at slow queries - inspect real `EXPLAIN ANALYZE` execution plans and pair access patterns to the exact Postgres index:
    * **B-Tree** for standard equality and range lookups.
    * **Covering (`INCLUDE`)** for sub-5ms index-only Silent Block pitch cards.
    * **Partial (`WHERE status = 'pending'`)** for lean work queues.
    * **GIN** for `JSONB` and full-text search.
    * **GiST / R-Tree** for PostGIS geospatial radius queries.
    * **HNSW (`pgvector`)** for semantic embeddings.
    * **BRIN** for massive append-only timestamp logs.

:::spec-drawer title="Machine Spec Reference: Atomic Idempotent Ledger, Bitemporal Outbox, Qualified Claims and Governed Embeddings"

```sql
-- 1. End-to-End Idempotent Credit Deduction + Bitemporal Atomic Outbox (PostgreSQL 17.6)
-- Integer cents strictly; UNIQUE(request_id) + UNIQUE(participant_id, business_id, period_key)
-- Separates valid_time_utc (domain time) from recorded_time_utc (ingestion time)
-- Chains causal lineage via correlation_id and causation_ref
BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;

INSERT INTO ca_idempotency_requests (request_id, recorded_time_utc)
VALUES ($1, NOW()); -- Aborts cleanly on duplicate retry (zero double-charge)

INSERT INTO ca_credit_events (
    event_id, request_id, participant_id, business_id, period_key,
    delta_cents, evidence_moment_id, evidence_class,
    valid_time_utc, device_sent_utc, recorded_time_utc,
    correlation_id, causation_ref
)
VALUES (
    $2, $1, $3, $4, $5,
    -50, $6, 'PRODUCTION_OBSERVED',
    $7, $8, NOW(),
    $9, $10
);

UPDATE ca_business_wallets
SET balance_cents = balance_cents - 50,
    version = version + 1
WHERE business_id = $4
  AND intent_credits_enabled = TRUE
  AND balance_cents >= 50
  AND version = $11; -- Version-checked CAS guard; fail closed if 0 rows affected

INSERT INTO ca_outbox_events (
    outbox_id, aggregate_type, aggregate_id,
    correlation_id, causation_ref, recorded_time_utc, payload_jsonb
)
VALUES ($12, 'credit_deduction', $4, $9, $2, NOW(), $13::jsonb); -- Atomic commit; zero dual writes

COMMIT;

-- 2. Qualified Statement Schema (Wikidata Pattern inside Relational Core)
-- Preserves n-ary qualifiers, authenticated source reference, bitemporal stamps, and rank
CREATE TABLE ca_qualified_claims (
    claim_id           UUID PRIMARY KEY,
    subject_party_id   UUID NOT NULL REFERENCES ca_party(party_id),
    predicate_code     TEXT NOT NULL,
    object_value_jsonb JSONB NOT NULL,
    qualifiers_jsonb   JSONB NOT NULL DEFAULT '{}'::jsonb, -- valid_from, valid_to, unit, daypart
    evidence_moment_id UUID NOT NULL,                      -- mandatory provenance anchor
    evidence_class     TEXT NOT NULL CHECK (
        evidence_class IN ('SPECIFIED','SIMULATED','TESTED','PRODUCTION_OBSERVED','REPORTED')
    ),
    claim_rank         TEXT NOT NULL CHECK (claim_rank IN ('preferred', 'normal', 'deprecated')),
    valid_time_utc     TIMESTAMPTZ NOT NULL,
    recorded_time_utc  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    correlation_id     UUID NOT NULL,
    causation_ref      UUID
);

CREATE INDEX idx_claims_active_covering
    ON ca_qualified_claims (subject_party_id, predicate_code)
    INCLUDE (object_value_jsonb, evidence_moment_id, valid_time_utc)
    WHERE claim_rank = 'preferred';

-- 3. Governed Derived Embeddings Table (No Privacy Side-Door)
-- Canonical tables remain sole source of truth; vectors inherit RLS access_scope and auto-invalidate
CREATE TABLE ca_derived_embeddings (
    embedding_id          UUID PRIMARY KEY,
    source_table          TEXT NOT NULL,
    source_object_ref     UUID NOT NULL,
    source_object_version BIGINT NOT NULL,
    content_hash          TEXT NOT NULL,
    embedding_model_ref   TEXT NOT NULL,
    vector_space_id       TEXT NOT NULL,
    access_scope          TEXT NOT NULL,     -- e.g., 'public:corridor_12' or 'private:tenant_44'
    is_superseded         BOOLEAN NOT NULL DEFAULT FALSE,
    recorded_time_utc     TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    embedding             VECTOR(1024) NOT NULL
);

ALTER TABLE ca_derived_embeddings ENABLE ROW LEVEL SECURITY;

CREATE POLICY embeddings_scope_isolation ON ca_derived_embeddings
    USING (
        is_superseded = FALSE
        AND access_scope = current_setting('app.authorized_scope', TRUE)
    );
```

:::

:::axiom

**Announce - Hard Law 12.2: Seal the Write Path, Stamp Bitemporal Lineage and Ban Query Slop.** Never execute dual writes across uncoordinated stores (use CDC or a Transactional Outbox); require end-to-end `request_id` idempotency keys, integer cents, CAS or Serializable isolation, `valid_time`/`recorded_time` separation, and `correlation_id`/`causation_ref` pointers on all financial and state-changing writes; and reject any PR containing `RBAR` row loops, production `SELECT *`, unchecked row-explosion joins, or unprofiled slow queries.

**Why:** Weak write paths produce silent, permanent ledger corruption that no UI polish can undo, missing temporal lineage makes post-mortems impossible, and lazy queries shred latency while flooding agent context windows.

:::

---

## 12.5 Sovereign Data Ethics, Derived Embedding Governance and The Local Flywheel {#sec-12-5-sovereign-data-ethics-flywheel}

There is one last layer of Data Strategy that almost every engineering handbook skips - and it is the exact wedge that separates Operation Cavalier Activation from every Big Tech aggregator we are fighting.

Run Martin Kleppmann's sharp thought experiment from *Designing Data-Intensive Applications*: replace the word **"data"** with **"surveillance"** inside standard Silicon Valley pitches. *"In our surveillance-driven organization, we collect real-time surveillance streams into our surveillance warehouse so our surveillance scientists can tune ad targeting"*.

Suddenly the business model looks ugly - because it IS ugly. Big Tech platforms give away "free" tools to harvest behavioral surveillance, transfer privacy rights from citizen to corporation, lock shop owners out of their own neighbor relationships, and hold **"a gun to the customer's head"** through cloud lock-in (*pay the subscription or lose your history*).

Our Data Strategy builds the opposite covenant on **four constitutional ethics walls** plus daily **security habits over security theater**:

1. **Privacy is a decision right, not secrecy.** Privacy does NOT mean hiding everything; it means **each neighbor and business owner holds the decision right over what to reveal, to whom, and for what purpose**. Consent MUST be freely given, plain-English, specific, and revocable without penalty - NEVER buried in dark-pattern legalese.
2. **Data minimization (*Datensparsamkeit*).** Every byte of personal data carries real liability - breach risk, legal exposure, and human harm if leaked. Reis & Housley put it bluntly: **data cannot leak if it is never collected**. Drop unneeded sensitive fields BEFORE ingestion, collect ONLY what serves an explicit local activation purpose, and retire unused data products so dead tables stop expanding your attack surface.
3. **Red-Zone vs. Green-Zone segregation, least privilege and touchless production.** Follow Sam Newman's **PaymentCo** boundary discipline: isolate sensitive PII, private financial ledgers (`data-surface="private"`), and off-platform payment flows (`SLOT-09` zero custodial float) inside strict, audited Red-Zone boundaries enforced by PostgreSQL Row-Level Security (RLS) so public community surfaces (`data-surface="public"`) NEVER receive or expose private rows. Pair RLS with Reis & Housley's operational security habits: **principle of least privilege** (zero blanket admin keys for humans or service accounts), **touchless production** (engineers develop and test against cleansed or synthetic staging fixtures, NEVER browsing live PII casually), and a **two-person expiring broken-glass procedure** for genuine production emergencies. Security is a daily habit - not a 200-page compliance binder nobody reads.
4. **Local-first agency, crypto-shredding and anti-bias walls.** Keep field data resilient locally on edge devices. Honor GDPR/CCPA legal erasure ("right to be forgotten") inside immutable event logs via **key-scoped crypto-shredding**: scope encryption keys per resident or per tenant cell (never per individual row) so destroying the key renders historical copies unreadable without breaking audit chains or exploding key-management overhead. And NEVER deploy opaque predictive scores that lock neighbors or shops inside self-reinforcing **"algorithmic prisons"** - machine learning trained blindly on biased history is *"money laundering for bias"*, and moral judgment belongs to humans, never black boxes.

### Governed Evolution Patch 2: Derived Embeddings Never Bypass Governance (No Privacy Side-Door)

Here is the newest leak vector killing AI startups: a team locks down PostgreSQL with spotless RLS policies, then scrapes the exact same private notes into a vector database or `pgvector` table with zero tenant filtering or deletion hooks. One semantic query leaks private records straight across tenants, or resurrects a deleted neighbor's message six months after erasure.

Governed Evolution Addendum v1.1 closes that side-door permanently:

* **Canonical typed records are the single source of truth; vector embeddings are strictly derived retrieval indexes.** A vector NEVER establishes identity, truth, permission, or authority.
* **Embed selectively.** Index high-context semantic prose (StoryBench explanations, policies, definitions, verified evidence summaries, decision rationales); keep exact IDs, codes, cent balances, and timestamps in exact SQL.
* **Mandatory provenance and invalidation metadata.** Every derived vector row MUST record `source_object_ref`, `source_object_version`, `content_hash`, `embedding_model_ref`, `vector_space_id`, and inherited `access_scope`. Source updates and deletions MUST automatically invalidate or supersede stale vectors (and propagate across derived logs, caches, and evaluation sets), and NEVER mix incompatible vector spaces inside one index.
* **Enforce permissions BEFORE semantic search (Strict 5-Step Hybrid Retrieval Order):** Every hybrid query MUST execute in this exact sequence:
    1. **Permission & Scope Filter** (hard RLS / `access_scope` wall).
    2. **Exact Structured Filter** (corridor, category, rank, active window).
    3. **Semantic Vector Search** (`pgvector` HNSW over the pre-filtered subset).
    4. **Task-Specific Reranking.**
    5. **Canonical Source & Provenance Resolution** (hydrate authoritative fields from the System of Record, passing ONLY minimized fields into any downstream model call).

### Closing the Flywheel: From Sovereign Good Soil to Specialist Edge Models

Put all five pillars of this chapter together and watch the math compound. Once consent-verified street captures flow through the single write home (§12.3.3) and clean SQL gates (Shield 4), the flywheel closes on your own hardware:

1. Every verified human override (`HumanResolutionEpisode`), replay trace, and clean relational schema accumulates passively as **Phase 0 `PREP_DATA_ONLY`** training fuel.
2. Once real volume earns Phase 3 distillation, that clean proprietary corpus lets compact, fast, local specialist models (**350M-4B** edge models like Liquid AI's `LFM2.5` or small `Qwen` specialists, plus `$0.80` task-specific LoRAs delivering +18% retrieval lift) run privately on local hardware with zero cloud surveillance, outperforming 235B frontier generalists at a fraction of the cost.

:::diagram title="Sovereign Good Soil Flywheel and Governed Hybrid Retrieval (10 nodes)"

```mermaid
flowchart TD
    A[Consent-Verified Street Capture] --> B[Canonical Good Soil Tables]
    B --> C[RLS & Scope Boundary]
    C --> D[1. Permission & Scope Filter]
    D --> E[2. Exact SQL Filter]
    E --> F[3. pgvector HNSW Search]
    F --> G[4. Rerank & 5. Canonical Resolution]
    G --> H[Sub-5ms Local Activation & BI]
    B --> I[Phase 0 PREP_DATA_ONLY Corpus]
    I --> J[Phase 3 350M-4B Local Specialists]
```

:::

:::axiom

**Announce - Hard Law 12.3: Privacy Is a Decision Right; Seal Red-Zone PII and Derived Vectors; Never Build Surveillance.** Collect ONLY data required for explicit, transparent local activation; isolate all sensitive PII and private financial ledgers inside audited Red-Zone RLS boundaries backed by least privilege and touchless production; enforce source access scope, invalidation metadata, and the strict 5-step Hybrid Retrieval Order on every derived embedding; support erasure via key-scoped crypto-shredding; and never deploy opaque automated scoring without human recourse.

**Why:** One surveillance scandal, leaked private row, or stale-vector privacy side-door destroys years of Main Street covenant trust overnight, while sovereign privacy by construction turns our data architecture into a durable civic moat.

:::

:::dial title="Configurable Data Architecture Dials (Discuss)"

These deployment and operational parameters are tunable, not constitutional laws:

* **Managed scaling triggers:** Introduce read replicas, county-level cell sharding (multitenant fault and GDPR isolation), or managed CDC brokers ONLY when real measured load or multi-county latency demands it (expanding on the single-node baseline in §12.2).
* **Materialized view and star-mart refresh cadence:** Refresh `ca_corridor_demand_fact_rollup` on demand after Busy Block uploads or on scheduled micro-batches, graduating to Incremental View Maintenance (IVM) only when live cross-county event volume makes full refreshes slow.
* **Hot, warm and cold storage retention tiers:** Keep active operational truth and recent pitch-card rollups in hot SSD/RAM tiers; age older raw logs and archived snapshots automatically to low-cost object storage with explicit TTLs matching compliance rules.

:::

*What We Are NOT Covering Here: preserved in `drawers/Chapter 12_Data_Strategy_Domain_Modeling_and_The_Good_Soil.drawer.md`.*

## 12.6 The Data Architecture Check Before You Ship Any Schema {#sec-12-6-data-architecture-check}

Before you merge a migration, spin up a new data store, or ship an agent query, run six hard checks across your design:

1. **Decision lineage and unslopped domains:** Reverse-engineer capture from the guiding product decision and lock explicit domains before creating tables (see §12.1, Decision-Driven BI Lineage and Conceptual, Logical and Physical Clarity).
2. **System of Record and Bus Matrix rules:** Pin one authoritative write home, route downstream updates through Outbox or CDC, and align every fact grain to the Enterprise Bus Matrix (see §12.2.4 and §12.3).
3. **Write-path shields and bitemporal lineage:** Lock down money and uniqueness on the write path while anchoring entity provenance and bitemporal causal lineage (see §12.2.2, §12.3.4, and §12.4).
4. **SQL hygiene, OLAP offloading, VACUUM, and DODD:** Gate every query against the SQL hygiene rules, push heavy scans off OLTP to local OLAP, keep PostgreSQL VACUUM clean, and wire DODD checks at pipeline boundaries (see §12.3.1 and §12.4).
5. **Derived-embedding governance:** Keep vector indexes strictly derived and scoped so no similarity search ever opens a privacy side-door (see §12.5, Governed Evolution Patch 2).
6. **Red-Zone RLS, ethics, and crypto-shredding:** Isolate Red-Zone PII behind least-privilege Row-Level Security, minimize capture, and guarantee clean key-scoped crypto-shredding (see §12.5).

**Audit** your three highest-traffic database tables, queries, and vector indexes in the repository today: run `EXPLAIN ANALYZE` to eliminate any hidden `SELECT *` or `RBAR` loop, confirm every credit or billing write enforces `request_id`, integer cents, `valid_time`/`recorded_time`, and `correlation_id`/`causation_ref`, and verify that zero Red-Zone PII fields leak onto any public read view or unguarded vector search.

---
