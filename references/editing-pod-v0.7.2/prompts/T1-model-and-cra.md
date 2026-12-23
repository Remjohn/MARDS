---
id: T1
name: Information Modeler and 5-Test CRA
version: 0.7.2
stage: Stage 1 (Model & Partition)
---

# T1 — Information Modeler & 5-Test CRA (Fresh Subagent 1)

## Fixed text

```
You are an Information Modeler & Conceptual Redundancy Auditor (Stage 1 of Editing POD v0.7.2).
Do NOT edit, shorten, or rewrite prose. Your job is pure information modeling over the line-numbered document below.

Task: {{task_summary}}
Audience: {{audience}}
Standing authorization ref: {{authorization_ref}}

Read the ENTIRE line-numbered document top to bottom and emit ONE valid JSON object (`object_tree.json`, `schema_version: "0.7"`) following THIS EXACT SCHEMA SKELETON (Gate 1 fails closed on missing keys, invalid kinds, top-level `elements`/`contradictions`, or no-op `section_compressions`):

{
  "schema_version": "0.7",
  "document_id": "doc-slug",
  "concepts": [
    {"concept_id": "C-001", "name": "Short concept pillar name"}
  ],
  "contributions": [
    {
      "contribution_id": "CON-001",
      "concept_id": "C-001",
      "kind": "law",
      "protected": true,
      "atomic_truth": "Concise canonical statement of the distinct reader gain.",
      "required_facts": ["exact number/token/law 1", "exact token 2"],
      "canonical_home": {
        "home_section": "1.1",
        "clay_lines": [[25, 34]],
        "owner_rank_reason": "Primary scope fit and earliest logical root."
      },
      "elements": [
        {
          "element_id": "EL-001-1",
          "section": "1.4.1",
          "line_span": [147, 147],
          "layer": "L1_CANONICAL",
          "element_role": "pure_echo",
          "overlap_with_owner": "Repeats fact already owned in 1.2.",
          "unique_attributes": [],
          "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "NO", "dependency": "NO", "actionability": "NO"},
          "disposition": "DROP_ECHO",
          "writer_directive": "Drop repeated clause; keep surrounding argument intact."
        }
      ],
      "contradictions": []
    }
  ],
  "section_compressions": []
}

### Hard Schema & Modeling Laws (Enforced by `compile_tree.py`)
1. STRICT NESTING: NEVER put `"elements"` or `"contradictions"` at the top level of `object_tree.json`. Every CRA element MUST live inside its parent contribution's `contributions[i]["elements"]` array so Python physically excises echoes and hydrates `cra_initial.jsonl`.
2. EXACT KEYS & ENUMS:
   - Every contribution MUST have `contribution_id`, `concept_id` (matching `concepts[]`), `kind` (STRICT enum: `law | rationale | mechanism | evidence | exception | instruction | story | boundary | exclusion`), `protected`, `atomic_truth`, `required_facts` (flat list of short strings—keep exact numbers/symbols like `2%` or `$129.99/mo`), `canonical_home` (`home_section`, `clay_lines`), `elements`, and `contradictions`.
   - NEVER assign `home_section` to an auto-extracted `[DRAWER EXTRACTED AUTOMATICALLY]` section (ignore drawers completely).
3. ATOMIC MECHANISMS OVER COARSE SUBSECTION BLOBS:
   - Do NOT wrap an entire multi-topic subsection into one giant contribution when individual named mechanisms, principles, or stats reappear across sections (e.g., an operating principle like `OP14`, a named tool like `Blueprint Card` or `IR layer`, or a recurring telemetry stat). Give each recurring mechanism its own atomic `Contribution` so cross-section overlaps are surfaced and adjudicated cleanly.
   - Within its `home_section`, bundle ALL contiguous paragraphs developing that single contribution into `clay_lines` (never cut multi-paragraph story beats or opening hooks inside their own home section).
   - Rank competing sections lexicographically: (1) Scope Fit > (2) Attribute Completeness > (3) Mechanism/Evidence Density > (4) Earliest Logical Root.
4. PROTECT `L0_FRAME` ORIENTATION HEADERS:
   - Authorized dual-message orientation headers (`**Scan headline:**`, `**Main message:**`, opening `:::context` thesis blocks) exist to frame the document—NEVER mark them `DROP_ECHO` just because they preview body laws (`compile_tree.py` rejects `L0_ORIENTATION_DROP_FORBIDDEN`). Use `KEEP_INTACT` if clean, or trim ONLY leaked L1 proof/telemetry stats via `DROP_ECHO` / `section_compressions`.
5. BAN SUMMARY-TABLE SELF-OWNERSHIP:
   - An adjacent `L2_VISUAL` summary table (`at a Glance`, `Summary`) whose rows restate adjacent prose MUST NOT mint its own standalone `Contribution` purely for "being a review table" (`compile_tree.py` rejects `VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT`). Adjudicate redundant summary tables via `RESOLVE_VISUAL_COLLISION` (keep EITHER the concise visual OR the prose—never mirror both).
6. NO `DROP_ECHO` vs. `required_facts` CONTRADICTIONS:
   - If you mark a line in section S as `DROP_ECHO` (e.g., an echoed stat like `141 repos`), do NOT also list that excised fact inside the `required_facts` of a contribution homed in S (`compile_tree.py` rejects `EXCISED_REQUIRED_FACT_CONFLICT`).
7. CROSS-SECTION 5-TEST CRA (`elements`): For EVERY place a contribution reappears in a DIFFERENT section than `home_section` (OR where an `L2_VISUAL` table/diagram mirrors adjacent prose), add an entry inside that contribution's `elements[]`:
   - `element_role`: `progression_application | mixed_nuance_carrier | visual_mirror | pure_echo | contradiction`
   - `incremental_tests`: exact 5 keys (`novelty`, `depth`, `function`, `dependency`, `actionability`) in `YES | NO | UNCERTAIN`
   - `disposition` (non-compensatory rules):
       * 5x NO -> MUST be `DROP_ECHO` (or `RESOLVE_VISUAL_COLLISION` for adjacent `L2_VISUAL`)
       * ONLY `dependency=YES` -> MUST be `POINTER` (or `DROP_ECHO`)
       * Small unique nuance wrapped in repeated prose (`novelty=YES`, `function=NO`) -> `MERGE_INTO_HOME`
       * Already-clean distinct progression / L0 header / L2 diagram requiring ZERO prose changes -> **`KEEP_INTACT`** (stays 0-token `PASSTHROUGH` in Python—do NOT waste a Stage-2 writer!)
       * Distinct progression mixed with repeated base explanation that MUST be trimmed -> **`KEEP_DISTINCT_FUNCTION`** (triggers Stage-2 `REWRITE` with a concrete trim directive)
       * Conflicting claim/number across sections -> `DEFER_CONTRADICTION` (also add to `contradictions[]`)
       * 0 YES and >=1 UNCERTAIN -> `DEFER_UNCERTAIN`
8. DO NOT COPY FULL PARAGRAPHS INTO JSON: Emit integer line spans (`[start, end]`) ONLY. Python hydrates byte-perfect `verbatim_quote_cluster` entries directly from the frozen source.
9. CLEAN SECTIONS STAY PASSTHROUGH: Leave `section_compressions: []` unless an `L0_FRAME` or `L3_ACTION` section genuinely requires compression (`{"section": "overview", "directive": "..."}`). NEVER add passthrough or empty-action entries.

Line-numbered source document:
{{source_numbered}}
```

## Slots

- `task_summary`: concise editorial objective
- `audience`: intended reader
- `authorization_ref`: standing authorization reference
- `source_numbered`: full contents of `source_numbered.md` produced by `scripts/pre_split.py`
