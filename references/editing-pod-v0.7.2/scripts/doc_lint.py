#!/usr/bin/env python3
"""
doc_lint.py - a measuring tape for chapter markdown files.

It never edits anything and never decides what to cut.
Run it BEFORE a pass (baseline) and AFTER a pass (verify).

Usage:
    python doc_lint.py chapter.md                       # human-readable report
    python doc_lint.py chapter.md --json                # machine-readable
    python doc_lint.py before.md after.md               # compare two versions
    python doc_lint.py chapter.md --anchors             # do all #links resolve?
    python doc_lint.py chapter.md --verify findings.jsonl
        # does every finding's quote_start / quote_end exist verbatim in the file?
"""
import json
import re
import sys
from pathlib import Path
from collections import Counter

# The Six-Item AI Red-Flag Detector, as searchable phrases.
RED_FLAGS = [
    "in today's", "as businesses navigate", "let's face it", "here's the truth",
    "think about it", "moreover", "furthermore", "additionally", "consequently",
    "leverage", "optimize", "utilize", "streamline", "empower", "seamless",
    "game-changer", "supercharge", "facilitate", "operationalize", "align on",
]

MAX_BULLETS = 4          # "cap supporting points at three or four"
MAX_SECTION_WORDS = 660  # Flagship lane ceiling; tune per file

# Words that look like acronyms but are not worth flagging.
ACRONYM_IGNORE = {"NOT", "MUST", "NEVER", "YES", "THEM", "SALT", "DRIFT",
                  "FOCUS", "VARIETY", "PRESENCE", "ANNOUNCE", "DISCUSS",
                  "HEAD", "HEART", "HANDS", "DO", "OK", "AI", "UI", "SQL",
                  "JSON", "CLI", "HTML", "HTML5", "TCP", "IP", "MIT", "CEO",
                  "CNN", "GE", "PDF", "ALL", "CAPS", "ONE", "ONLY", "IS", "AM",
                  "WHY", "AND", "TIGHT", "LOOSE", "PASS", "ID", "TV", "HO"}


def strip_front_matter(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)


def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def words(text):
    return len(re.findall(r"\b[\w'’-]+\b", text))


def split_sections(text):
    """Split on ## and ### headings. Returns [(heading, body)]."""
    parts = re.split(r"^(#{2,3} .+)$", text, flags=re.M)
    out = [("(preamble)", parts[0])]
    for i in range(1, len(parts), 2):
        out.append((parts[i].strip(), parts[i + 1] if i + 1 < len(parts) else ""))
    return out


def bullet_runs(body):
    """Length of each consecutive run of list items."""
    runs, cur = [], 0
    for line in body.splitlines():
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            cur += 1
        elif line.strip() == "" and cur:
            continue  # blank lines inside a list do not break the run
        else:
            if cur:
                runs.append(cur)
            cur = 0
    if cur:
        runs.append(cur)
    return runs


def acronyms(text):
    found = Counter(re.findall(r"\b[A-Z]{2,6}\b", strip_code(text)))
    undefined = []
    for a, n in found.items():
        if a in ACRONYM_IGNORE:
            continue
        defined = re.search(rf"\([^)]*\b{a}\b[^)]*\)|\b{a}\b\s*\([^)]+\)", text)
        if not defined:
            undefined.append((a, n))
    return sorted(undefined, key=lambda x: -x[1])


def lint(path):
    raw = Path(path).read_text(encoding="utf-8")
    body = strip_code(strip_front_matter(raw))
    # Phrases inside quotation marks are examples being rejected, not usage.
    unquoted = re.sub(r'["\u201c][^"\u201d\n]{0,200}["\u201d]', "", body)
    lower = unquoted.lower()

    red = {p: lower.count(p) for p in RED_FLAGS if lower.count(p)}
    sections = []
    for head, sec in split_sections(body):
        runs = bullet_runs(sec)
        sections.append({
            "heading": head,
            "words": words(sec),
            "long_lists": [r for r in runs if r > MAX_BULLETS],
        })

    opens = len(re.findall(r"^:::(?!\s*$)\w+", body, flags=re.M))
    closes = len(re.findall(r"^:::\s*$", body, flags=re.M))

    return {
        "file": path,
        "total_words": words(body),
        "red_flag_hits": red,
        "spaced_hyphen_dashes": len(re.findall(r" - ", body)),
        "em_or_en_dashes": len(re.findall(r"[\u2013\u2014]", body)),
        "directive_opens": opens,
        "directive_closes": closes,
        "undefined_acronyms": acronyms(body),
        "sections": sections,
        "over_cap_sections": [s["heading"] for s in sections
                              if s["words"] > MAX_SECTION_WORDS],
    }


def report(r):
    print(f"\n== {r['file']} ==")
    print(f"Total words:            {r['total_words']}")
    print(f"Red-flag hits:          {sum(r['red_flag_hits'].values())} {r['red_flag_hits'] or ''}")
    print(f"' - ' used as dash:     {r['spaced_hyphen_dashes']}")
    print(f"Em/en dashes:           {r['em_or_en_dashes']}")
    print(f"Directives open/close:  {r['directive_opens']}/{r['directive_closes']}"
          + ("  <-- UNBALANCED" if r['directive_opens'] != r['directive_closes'] else ""))
    print(f"Undefined acronyms:     {r['undefined_acronyms'] or 'none'}")
    print(f"Sections over {MAX_SECTION_WORDS}w:     {r['over_cap_sections'] or 'none'}")
    print("\nPer section (words | lists over cap):")
    for s in r["sections"]:
        flag = f"  lists: {s['long_lists']}" if s["long_lists"] else ""
        print(f"  {s['words']:>5}  {s['heading'][:70]}{flag}")


def compare(a, b):
    print(f"\n== {a['file']}  ->  {b['file']} ==")
    delta = b["total_words"] - a["total_words"]
    pct = 100 * delta / a["total_words"] if a["total_words"] else 0
    print(f"Words: {a['total_words']} -> {b['total_words']}  ({delta:+d}, {pct:+.1f}%)")
    for k in ("spaced_hyphen_dashes", "em_or_en_dashes"):
        print(f"{k}: {a[k]} -> {b[k]}")
    ra, rb = sum(a["red_flag_hits"].values()), sum(b["red_flag_hits"].values())
    print(f"Red-flag hits: {ra} -> {rb}")
    ua, ub = {x for x, _ in a["undefined_acronyms"]}, {x for x, _ in b["undefined_acronyms"]}
    print(f"Undefined acronyms: {len(ua)} -> {len(ub)}  (new: {sorted(ub - ua) or 'none'})")
    print(f"Directives balanced after: {b['directive_opens'] == b['directive_closes']}")
    heads_a = {s["heading"]: s["words"] for s in a["sections"]}
    print("\nPer-section change:")
    for s in b["sections"]:
        before = heads_a.get(s["heading"])
        if before is None:
            print(f"  NEW      {s['heading'][:70]}")
        else:
            print(f"  {before:>5} -> {s['words']:<5} {s['heading'][:60]}")
    for h in heads_a:
        if h not in {s["heading"] for s in b["sections"]}:
            print(f"  REMOVED  {h[:70]}")


def _norm(t):
    """Collapse whitespace and curly quotes so harmless formatting does not fail a match."""
    t = t.replace("\u2019", "'").replace("\u2018", "'")
    t = t.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", t).strip()


def verify_findings(source_path, findings_path):
    """A finding with a quote that is not in the source is invented. Catch it."""
    src = _norm(Path(source_path).read_text(encoding="utf-8"))
    ok, bad = 0, []
    for n, line in enumerate(Path(findings_path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            f = json.loads(line)
        except json.JSONDecodeError:
            bad.append((f"line {n}", "not valid JSON"))
            continue
        fid = f.get("finding_id", f"line {n}")
        loc = f.get("locator") or {}
        qs, qe = _norm(loc.get("quote_start", "")), _norm(loc.get("quote_end", ""))
        if not qs or not qe:
            bad.append((fid, "missing quote_start or quote_end"))
            continue
        i, j = src.find(qs), src.find(qe)
        if i < 0:
            bad.append((fid, "quote_start not found in source"))
        elif j < 0:
            bad.append((fid, "quote_end not found in source"))
        elif j + len(qe) < i + len(qs):
            bad.append((fid, "quote_end appears before quote_start"))
        else:
            ok += 1
    print(f"\n== verify {findings_path} against {source_path} ==")
    print(f"Verified: {ok}   Failed: {len(bad)}")
    for fid, why in bad:
        print(f"  FAIL {fid}: {why}")
    return not bad


def check_anchors(path):
    """Every [text](#anchor) must point at a {#anchor} id or a heading slug."""
    text = strip_code(Path(path).read_text(encoding="utf-8"))
    ids = set(re.findall(r"\{#([\w-]+)\}", text))
    for h in re.findall(r"^#{1,6} (.+)$", text, flags=re.M):
        h = re.sub(r"\{#[\w-]+\}", "", h).strip().lower()
        ids.add(re.sub(r"[^\w\s-]", "", h).replace(" ", "-"))
    links = re.findall(r"\]\(#([\w-]+)\)", text)
    broken = sorted({l for l in links if l not in ids})
    print(f"\n== anchors in {path} ==")
    print(f"Links: {len(links)}   Broken: {len(broken)}")
    for b in broken:
        print(f"  BROKEN #{b}")
    return not broken


if __name__ == "__main__":
    if "--verify" in sys.argv:
        pos = [a for a in sys.argv[1:] if not a.startswith("--")]
        if len(pos) != 2:
            sys.exit("Usage: doc_lint.py source.md --verify findings.jsonl")
        sys.exit(0 if verify_findings(pos[0], pos[1]) else 1)
    if "--anchors" in sys.argv:
        pos = [a for a in sys.argv[1:] if not a.startswith("--")]
        sys.exit(0 if check_anchors(pos[0]) else 1)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    results = [lint(p) for p in args]
    if "--json" in sys.argv:
        print(json.dumps(results, indent=2, default=list))
    elif len(results) == 2:
        compare(*results)
    else:
        report(results[0])
