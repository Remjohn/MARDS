# Editing POD v0.7.2 — Contribution Schema, Ranking & 5-Test CRA Contract

## 1. The `Contribution` Object (`object_tree.json` -> `object_tree.compiled.json`)

Every `Contribution` represents ONE distinct reader gain across the entire document. Stage 1 emits compact integer line spans (`clay_lines`, `line_span`) and flat string `required_facts`; `scripts/compile_tree.py` validates every rule and hydrates `verbatim_quote_cluster` directly inside each object from the frozen baseline.

```json
{
  "contribution_id": "CON-001",
  "concept_id": "C-001",
  "kind": "law",
  "protected": true,
  "atomic_truth": "Physical human proximity owns the street front-end while deterministic software runs silently as the backend pipe.",
  "required_facts": ["The Fortress Core", "SQLite CAS", "zero unanchored scrapers"],
  "canonical_home": {
    "home_section": "1.1",
    "clay_lines": [[25, 34]],
    "owner_rank_reason": "Primary thesis scope; earliest logical dependency root."
  },
  "elements": [
    {
      "element_id": "EL-001-1",
      "section": "1.4",
      "line_span": [65, 66],
      "layer": "L1_CANONICAL",
      "element_role": "progression_application",
      "overlap_with_owner": "Repeats human-front vs. automated-backend framing owned by §1.1.",
      "unique_attributes": ["contiguous corridor saturation", "SQLite CAS", "zero unanchored scrapers"],
      "incremental_tests": {
        "novelty": "YES",
        "depth": "YES",
        "function": "YES",
        "dependency": "NO",
        "actionability": "YES"
      },
      "disposition": "KEEP_DISTINCT_FUNCTION",
      "writer_directive": "Keep only corridor saturation and radical code minimalism rules; point to §1.1."
    }
  ],
  "contradictions": [],
  "verbatim_quote_cluster": [
    {"quote_id": "Q-CON-001-HOME", "section": "1.1", "role": "canonical_owner", "disposition": "CANONICAL_HOME", "verbatim_text": "<hydrated by Python>"}
  ]
}
```

## 2. Canonical Owner Ranking (Lexicographic Dominance)

No numeric point totals are permitted. Competing sections for a contribution are ranked strictly in priority order:

1. **Scope Fit:** `PRIMARY_TOPIC > SUPPORTING_CONTEXT > TANGENTIAL`
2. **Attribute Completeness:** `COMPLETE > PARTIAL > FRAGMENT`
3. **Mechanism & Evidence Density:** `LAW_PLUS_PROOF > EXPLANATION_ONLY > ASSERTION_ONLY`
4. **Structural Order:** `EARLIEST_DEPENDENCY_ROOT`

All contiguous paragraphs inside the winning `home_section` developing that contribution belong together in `canonical_home.clay_lines`. Non-visual `L1_CANONICAL` continuation paragraphs inside `home_section` cannot be cut (`SAME_SECTION_CONTINUATION_VIOLATION`).

## 3. Non-Compensatory 5-Test CRA Matrix (Enforced by `compile_tree.py`)

Every non-canonical element (`section != home_section`, or `layer == L2_VISUAL` collision) is scored on five binary/ternary questions (`YES | NO | UNCERTAIN`):

| Test | Question Against `canonical_home` |
| --- | --- |
| `novelty` | Does it introduce a fact, number, boundary, or exception absent from `home_section`? |
| `depth` | Does it materially deepen causal mechanics beyond paraphrasing? |
| `function` | Does it perform a distinct instructional or operational job (e.g., law -> org chart, timeline, checklist)? |
| `dependency` | Would deleting it break a concrete downstream anchor or transition? |
| `actionability` | Does it unlock a decision, dial, or field action not enabled in `home_section`? |

### Deterministic Disposition Rules

| Condition | Mandatory Disposition | Python Packet Action |
| --- | --- | --- |
| `element_role == "contradiction"` | `DEFER_CONTRADICTION` | Preserved verbatim in both sections; surfaced in `tree_report.md` |
| All 5 tests == `NO` | `DROP_ECHO` (or `RESOLVE_VISUAL_COLLISION` for `L2_VISUAL`) | Excised from secondary section clay before Stage 2 runs |
| Only `dependency == YES` (other 4 == `NO`) | `POINTER` (or `DROP_ECHO`) | Excised and replaced with 1-line pointer marker |
| `novelty == YES`, `function == NO` (unique nuance in repeated wrapper) | `MERGE_INTO_HOME` | Wrapper excised from secondary section; verbatim clay routed into `home_section` packet |
| Clean distinct progression / L0 header / L2 diagram requiring zero edits (`>=1 YES` + `unique_attributes`) | `KEEP_INTACT` | Logged in `cra_initial.jsonl`; keeps section 0-token `PASSTHROUGH` |
| Distinct progression mixed with repeated base explanation (`function == YES` or `actionability == YES`) | `KEEP_DISTINCT_FUNCTION` | Triggers Stage-2 `REWRITE` to strip repeated base explanation |
| Zero `YES` and `>=1` `UNCERTAIN` | `DEFER_UNCERTAIN` | Retained unchanged and surfaced at final delivery |

## 4. Dual Final Audit Closure Contract (`validate_audit.py`)

A run closes (`AUDIT_PASSED`, exit `0`) only when:

1. `verification_report.json` confirms `all_protected_survive == true` and `final_user_review == "pending"`.
2. Every high-signal numeric/threshold/identifier token from every protected `required_facts` list is verified present in `candidate.md` or `drawer.md`.
3. `cra_final.jsonl` proves `residual_unjustified_count == 0` (and contains zero `5x NO` entries marked `residual_unjustified: false`).
