#!/usr/bin/env python3
"""Automated acceptance & pipeline verification suite for Editing POD v0.7.2."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PACK_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = PACK_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import assemble_doc
import compile_tree
import doc_lint
import pre_split
import validate_audit


class TestEditingPodV072(unittest.TestCase):

    def test_01_all_scripts_py_compile_cleanly(self):
        for name in ("pre_split.py", "compile_tree.py", "assemble_doc.py", "validate_audit.py", "doc_lint.py", "fill_prompt.py"):
            res = subprocess.run([sys.executable, "-m", "py_compile", str(SCRIPTS / name)], capture_output=True, text=True)
            self.assertEqual(res.returncode, 0, f"{name}: {res.stderr}")

    def test_02_pre_split_manual01_sec1_roundtrip_and_ascii_visuals(self):
        src = PACK_ROOT / "examples" / "manual01_sec1_slice.md"
        with tempfile.TemporaryDirectory() as td:
            res = pre_split.pre_split_document(src, Path(td))
            self.assertEqual(res["schema_version"], "0.7")
            self.assertEqual(res["eol"], "\\n")
            reconstructed = "".join(s["raw_text"] for s in res["sections"]).encode("utf-8")
            self.assertEqual(hashlib.sha256(reconstructed).hexdigest(), res["source_sha256"])

            by_id = {s["sec_id"]: s for s in res["sections"]}
            self.assertTrue(by_id["1"]["is_container_only"])
            for sid in ("1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "1.8", "1.9"):
                self.assertIn(sid, by_id)
                self.assertFalse(by_id[sid]["is_drawer"])
            # All 3 ASCII-art boxes (1.1 unfenced, 1.5 Unicode fenced, 1.8 ASCII fenced) detected!
            for sid in ("1.1", "1.5", "1.8"):
                self.assertEqual([v["kind"] for v in by_id[sid]["visuals"]], ["ascii_box_diagram"])
            # source_numbered.md uses L0001: prefixes and NO micro-block B001 IDs
            numbered = (Path(td) / "source_numbered.md").read_text(encoding="utf-8")
            self.assertIn("L0001:", numbered)
            self.assertNotIn("B001", numbered)

    def test_03_pre_split_auto_extracts_appendix_and_protects_epigraph(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        with tempfile.TemporaryDirectory() as td:
            res = pre_split.pre_split_document(src, Path(td))
            by_id = {s["sec_id"]: s for s in res["sections"]}
            self.assertTrue(by_id["preamble"]["has_epigraph"])
            self.assertEqual(len(res["drawer_sections"]), 1)
            drawer_id = res["drawer_sections"][0]
            self.assertTrue(by_id[drawer_id]["is_drawer"])
            self.assertEqual([v["kind"] for v in by_id["1.1"]["visuals"]], ["ascii_box_diagram"])
            numbered = (Path(td) / "source_numbered.md").read_text(encoding="utf-8")
            self.assertIn("DRAWER EXTRACTED AUTOMATICALLY", numbered)
            self.assertNotIn("Synthetic draft word target", numbered)

    def test_04_compile_tree_rejects_5x_no_keep_and_same_section_l1_cuts(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree = json.loads((PACK_ROOT / "examples" / "sample_object_tree.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as td:
            ps = pre_split.pre_split_document(src, Path(td))
            src_txt = src.read_text(encoding="utf-8")

            # (a) 5x NO silently marked KEEP_DISTINCT_FUNCTION must FAIL CLOSED
            bad1 = json.loads(json.dumps(tree))
            bad1["contributions"][0]["elements"][1]["disposition"] = "KEEP_DISTINCT_FUNCTION"
            r1 = compile_tree.validate_and_compile_tree(bad1, ps, src_txt)
            self.assertEqual(r1["status"], "VALIDATION_ERROR")
            self.assertTrue(any("CRA_DISPOSITION_VIOLATION" in e for e in r1["errors"]))

            # (b) Same-section L1 continuation cut inside multi-paragraph story 1.2 must FAIL CLOSED
            bad2 = json.loads(json.dumps(tree))
            bad2["contributions"][1]["elements"].append({
                "element_id": "EL-BAD-STORY-CUT",
                "section": "1.2",
                "line_span": [20, 20],
                "layer": "L1_CANONICAL",
                "element_role": "pure_echo",
                "overlap_with_owner": "Continuation beat",
                "unique_attributes": [],
                "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "NO", "dependency": "NO", "actionability": "NO"},
                "disposition": "DROP_ECHO",
                "writer_directive": "Cut middle of story",
            })
            r2 = compile_tree.validate_and_compile_tree(bad2, ps, src_txt)
            self.assertEqual(r2["status"], "VALIDATION_ERROR")
            self.assertTrue(any("SAME_SECTION_CONTINUATION_VIOLATION" in e for e in r2["errors"]))

            # (c) Bad verbatim evidence_quote must FAIL CLOSED
            bad3 = json.loads(json.dumps(tree))
            bad3["contributions"][0]["elements"][1]["evidence_quote"] = "Totally hallucinated quote not in source."
            r3 = compile_tree.validate_and_compile_tree(bad3, ps, src_txt)
            self.assertEqual(r3["status"], "VALIDATION_ERROR")
            self.assertTrue(any("evidence_quote not found verbatim" in e for e in r3["errors"]))

    def test_05_compile_tree_hydrates_quote_cluster_excises_echoes_and_auto_passthroughs(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree_p = PACK_ROOT / "examples" / "sample_object_tree.json"
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            pre_split.pre_split_document(src, tdp)
            rc = subprocess.run(
                [sys.executable, str(SCRIPTS / "compile_tree.py"), str(tree_p), "--run-dir", str(tdp)],
                capture_output=True, text=True,
            )
            self.assertEqual(rc.returncode, 0, rc.stderr)

            compiled = json.loads((tdp / "object_tree.compiled.json").read_text(encoding="utf-8"))
            con1 = compiled["contributions"][0]
            # Byte-perfect verbatim_quote_cluster hydrated directly inside Contribution object
            self.assertEqual(len(con1["verbatim_quote_cluster"]), 6)  # 1 home + 5 elements
            self.assertIn("SLOP occurs whenever producers spend less effort", con1["verbatim_quote_cluster"][0]["verbatim_text"])
            self.assertIn("EFFORT ASYMMETRY SUMMARY", con1["verbatim_quote_cluster"][1]["verbatim_text"])

            # Auto-passthrough sections (preamble, 1.2 story, 1.4 standalone rule) copied byte-for-byte with 0 LLM tokens!
            manifest = json.loads((tdp / "packet_manifest.json").read_text(encoding="utf-8"))
            modes = {s["sec_id"]: s["mode"] for s in manifest["sections"]}
            self.assertEqual(modes["preamble"], "PASSTHROUGH")
            self.assertEqual(modes["1.2"], "PASSTHROUGH")
            self.assertEqual(modes["1.4"], "PASSTHROUGH")
            self.assertEqual(modes["1.1"], "REWRITE")
            self.assertEqual(modes["1.3"], "REWRITE")
            self.assertEqual(modes["1.5"], "REWRITE")
            self.assertTrue((tdp / "drafts" / "sec_1.2.md").is_file())
            self.assertTrue((tdp / "drafts" / "sec_1.4.md").is_file())
            self.assertFalse((tdp / "packets" / "sec_1.2.md").exists())

            # Dropped echo tokens physically EXCISED from 1.3 and 1.5 packets!
            pkt_13 = (tdp / "packets" / "sec_1.3.md").read_text(encoding="utf-8")
            self.assertNotIn("producers must never export thinking costs", pkt_13)
            self.assertIn("cap active pull requests at 3 per reviewer", pkt_13)
            self.assertIn("REMOVED ECHO", pkt_13)

            pkt_15 = (tdp / "packets" / "sec_1.5.md").read_text(encoding="utf-8")
            self.assertNotIn("Another way to say the core rule", pkt_15)
            self.assertIn("M4 Max 64GB", pkt_15)
            self.assertIn("DEFER_CONTRADICTION", pkt_15)

            # Relocated MERGE_INTO_HOME clay physically delivered into 1.1 packet!
            pkt_11 = (tdp / "packets" / "sec_1.1.md").read_text(encoding="utf-8")
            self.assertIn("Incoming Unique Nuances Relocated Here", pkt_11)
            self.assertIn("emergency P0 security hotfixes", pkt_11)

            # cra_initial.jsonl written and non-empty
            cra_rows = [json.loads(ln) for ln in (tdp / "cra_initial.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
            self.assertEqual(len(cra_rows), 6)

    def test_06_end_to_end_assemble_lint_and_dual_audit_gate(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree_p = PACK_ROOT / "examples" / "sample_object_tree.json"
        orig_sha = hashlib.sha256(src.read_bytes()).hexdigest()

        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            pre_split.pre_split_document(src, tdp)
            subprocess.run([sys.executable, str(SCRIPTS / "compile_tree.py"), str(tree_p), "--run-dir", str(tdp)], check=True, capture_output=True)

            # Simulate clean Stage-2 sparse writer outputs for ONLY the 3 REWRITE sections (1.1, 1.3, 1.5)
            (tdp / "drafts" / "sec_1.1.md").write_text(
                "## 1.1 The Effort-Asymmetry Law\n\n"
                "SLOP occurs whenever producers spend less effort creating an artifact than readers must spend understanding it. "
                "Every unreviewed AI dump shifts cognitive debt onto the operator. "
                "(Exception: emergency P0 security hotfixes are exempt from the 60-word summary cap when deploying on the M5 MacBook Pro node.)\n",
                encoding="utf-8",
            )
            (tdp / "drafts" / "sec_1.3.md").write_text(
                "## 1.3 Operational Consequence and Constraints\n\n"
                "Applying the Effort-Asymmetry Law (see §1.1), review queues must cap active pull requests at 3 per reviewer and enforce a 15-minute review timer.\n",
                encoding="utf-8",
            )
            (tdp / "drafts" / "sec_1.5.md").write_text(
                "## 1.5 Hardware Allocation\n\n"
                "Workstations run on Apple M4 Max 64GB unified memory for local verification.\n",
                encoding="utf-8",
            )

            # Gate 2: Assemble
            ra = subprocess.run(
                [sys.executable, str(SCRIPTS / "assemble_doc.py"), "--run-dir", str(tdp), "--out-name", "Benchmark", "--verify-source", str(src)],
                capture_output=True, text=True,
            )
            self.assertEqual(ra.returncode, 0, ra.stderr)
            self.assertEqual(hashlib.sha256(src.read_bytes()).hexdigest(), orig_sha)

            cand = tdp / "output" / "Benchmark.candidate.md"
            drawer = tdp / "output" / "Benchmark.drawer.md"
            self.assertNotIn(b"\r\n", cand.read_bytes())
            cand_txt = cand.read_text(encoding="utf-8")
            self.assertNotIn("EFFORT ASYMMETRY SUMMARY", cand_txt)
            self.assertNotIn("Another way to say the core rule", cand_txt)
            self.assertIn("emergency P0 security hotfixes", cand_txt)
            self.assertIn("Picture a normal Tuesday morning.", cand_txt)  # Passthrough story intact
            self.assertIn("SQLite compare-and-swap", cand_txt)  # Passthrough 1.4 intact
            self.assertTrue(drawer.is_file())
            self.assertIn("Synthetic draft word target", drawer.read_text(encoding="utf-8"))

            # Gate 2b: doc_lint
            rl = subprocess.run([sys.executable, str(SCRIPTS / "doc_lint.py"), str(src), str(cand)], capture_output=True, text=True)
            self.assertEqual(rl.returncode, 0, rl.stderr)
            self.assertTrue(doc_lint.check_anchors(str(cand)))

            # Gate 3: validate_audit fails closed if residual_unjustified == True
            ver_ok = {
                "schema_version": "0.7",
                "authorization_ref": "AUTH-TEST",
                "final_user_review": "pending",
                "all_protected_survive": True,
                "protected_total": 4,
                "protected_surviving": 4,
                "protected_missing": [],
                "per_contribution": [
                    {"contribution_id": f"CON-00{i}", "section": s, "survives": True, "evidence_excerpt": "ok"}
                    for i, s in ((1, "1.1"), (2, "1.2"), (3, "1.4"), (4, "1.5"))
                ],
            }
            (tdp / "verification_report.json").write_text(json.dumps(ver_ok, indent=2), encoding="utf-8")
            (tdp / "cra_final.jsonl").write_text(
                json.dumps({"schema_version": "0.7", "cluster_id": "CRA-CON-001", "contribution_id": "CON-001",
                            "sections_present": ["1.1", "1.3"], "residual_unjustified": True, "failing_sections": ["1.3"],
                            "reason": "Simulated residual echo"}) + "\n",
                encoding="utf-8",
            )
            r_fail = subprocess.run(
                [sys.executable, str(SCRIPTS / "validate_audit.py"), "--run-dir", str(tdp), "--candidate", str(cand), "--drawer", str(drawer)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(r_fail.returncode, 0)
            self.assertIn("RESIDUAL_REDUNDANCY_FAILED", r_fail.stderr)
            self.assertIn("1.3", r_fail.stderr)

            # Now set residual_unjustified=False -> AUDIT_PASSED (exit 0)
            (tdp / "cra_final.jsonl").write_text(
                json.dumps({"schema_version": "0.7", "cluster_id": "CRA-CON-001", "contribution_id": "CON-001",
                            "sections_present": ["1.1", "1.3"],
                            "incremental_tests": {"novelty": "YES", "depth": "YES", "function": "YES", "dependency": "NO", "actionability": "YES"},
                            "residual_unjustified": False, "failing_sections": [],
                            "reason": "1.3 contains only operational PR cap + 1-line pointer to 1.1."}) + "\n",
                encoding="utf-8",
            )
            r_pass = subprocess.run(
                [sys.executable, str(SCRIPTS / "validate_audit.py"), "--run-dir", str(tdp), "--candidate", str(cand), "--drawer", str(drawer)],
                capture_output=True, text=True,
            )
            self.assertEqual(r_pass.returncode, 0, r_pass.stderr)
            self.assertIn("AUDIT_PASSED", r_pass.stdout)

    def test_07_fill_prompt_t1_t2_t3_zero_empty_slots(self):
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            cases = [
                ("T1-model-and-cra.md", {"task_summary": "Model doc", "audience": "Engineers", "authorization_ref": "AUTH-1", "source_numbered": "L0001: # Doc"}),
                ("T2-sparse-writer.md", {"authorization_ref": "AUTH-1", "voice_contract": "Founder DNA", "section_packet": "# Packet 1.1"}),
                ("T3-dual-audit.md", {"authorization_ref": "AUTH-1", "compiled_tree": "{}", "candidate_text": "# Cand", "drawer_text": "NONE"}),
            ]
            for tpl, slots in cases:
                sf = tdp / f"{tpl}.json"
                of = tdp / f"{tpl}.filled.md"
                sf.write_text(json.dumps(slots), encoding="utf-8")
                r = subprocess.run(
                    [sys.executable, str(SCRIPTS / "fill_prompt.py"), str(PACK_ROOT / "prompts" / tpl), str(sf), "--out", str(of)],
                    capture_output=True, text=True,
                )
                self.assertEqual(r.returncode, 0, f"{tpl}: {r.stderr}")
                self.assertNotIn("{{", of.read_text(encoding="utf-8"))

    def test_08_doc_lint_zero_red_flags_and_anchors_on_v070_docs(self):
        for rel in ("README.md", "CHANGELOG.md", "spec/Architecture_v0.7.md", "spec/Contribution_Schema_v0.7.md"):
            p = PACK_ROOT / rel
            r = subprocess.run([sys.executable, str(SCRIPTS / "doc_lint.py"), str(p), "--json"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            d = json.loads(r.stdout)[0]
            self.assertEqual(sum(d["red_flag_hits"].values()), 0, f"Red flags in {rel}: {d['red_flag_hits']}")
            self.assertTrue(doc_lint.check_anchors(str(p)), f"Broken anchor in {rel}")


    def test_09_compile_tree_rejects_top_level_elements_and_noop_compressions_without_keyerror(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree = json.loads((PACK_ROOT / "examples" / "sample_object_tree.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as td:
            ps = pre_split.pre_split_document(src, Path(td))
            src_txt = src.read_text(encoding="utf-8")

            # (a) Top-level 'elements' must fail closed
            bad_top = json.loads(json.dumps(tree))
            bad_top["elements"] = [{"element_id": "EL-TOP"}]
            r1 = compile_tree.validate_and_compile_tree(bad_top, ps, src_txt)
            self.assertEqual(r1["status"], "SCHEMA_ERROR")
            self.assertTrue(any("TOP_LEVEL_ELEMENTS_FORBIDDEN" in e for e in r1["errors"]))

            # (b) No-op passthrough entry in section_compressions must fail closed
            bad_noop = json.loads(json.dumps(tree))
            bad_noop["section_compressions"] = [{"section": "1.2", "passthrough": True, "actions": [], "directive": "keep"}]
            r2 = compile_tree.validate_and_compile_tree(bad_noop, ps, src_txt)
            self.assertEqual(r2["status"], "VALIDATION_ERROR")
            self.assertTrue(any("NO_OP_SECTION_COMPRESSION" in e for e in r2["errors"]))

            # (c) Missing concept_id / atomic_truth returns VALIDATION_ERROR cleanly (no KeyError crash)
            bad_keys = json.loads(json.dumps(tree))
            del bad_keys["contributions"][0]["concept_id"]
            del bad_keys["contributions"][0]["atomic_truth"]
            r3 = compile_tree.validate_and_compile_tree(bad_keys, ps, src_txt)
            self.assertEqual(r3["status"], "VALIDATION_ERROR")
            self.assertTrue(any("missing atomic_truth" in e for e in r3["errors"]))

    def test_10_human_pointer_labels_passthrough_acronym_override_and_hygiene_guards(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree_p = PACK_ROOT / "examples" / "sample_object_tree.json"
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            pre_split.pre_split_document(src, tdp)
            subprocess.run([sys.executable, str(SCRIPTS / "compile_tree.py"), str(tree_p), "--run-dir", str(tdp)], check=True, capture_output=True)

            # Verify human-readable pointer labels in Section 7 of packet (no raw §preamble slug)
            pkt_13 = (tdp / "packets" / "sec_1.3.md").read_text(encoding="utf-8")
            self.assertIn("**§1.1 (The Effort-Asymmetry Law)**", pkt_13)
            self.assertNotIn("`§preamble`", pkt_13)

            # Minimal post-lint edit on a PASSTHROUGH draft (sec_1.4.md) is cleanly honored by assemble_doc.py!
            d14 = tdp / "drafts" / "sec_1.4.md"
            d14.write_text(d14.read_text(encoding="utf-8").replace("SQLite", "SQLite (embedded SQL)"), encoding="utf-8")
            (tdp / "drafts" / "sec_1.1.md").write_text("## 1.1 The Effort-Asymmetry Law\n\nSLOP shifts cognitive debt. Exception: emergency P0 security hotfixes exempt from 60-word summary cap on M5 MacBook Pro.\n", encoding="utf-8")
            (tdp / "drafts" / "sec_1.3.md").write_text("## 1.3 Operational Consequence and Constraints\n\nCap active pull requests at 3 per reviewer (see §target-1) with a 15-minute review timer.\n", encoding="utf-8")
            (tdp / "drafts" / "sec_1.5.md").write_text("## 1.5 Hardware Allocation\n\nApple M4 Max 64GB (local memory tier) (local memory tier) runs local verification.\n", encoding="utf-8")

            subprocess.run([sys.executable, str(SCRIPTS / "assemble_doc.py"), "--run-dir", str(tdp), "--out-name", "Hygiene"], check=True, capture_output=True)
            cand = tdp / "output" / "Hygiene.candidate.md"
            drawer = tdp / "output" / "Hygiene.drawer.md"
            self.assertIn("SQLite (embedded SQL)", cand.read_text(encoding="utf-8"))

            # Gate 3 catches BOTH raw slug leak (§target-1) AND doubled parenthetical!
            ver_ok = {
                "schema_version": "0.7", "authorization_ref": "AUTH-1", "final_user_review": "pending",
                "all_protected_survive": True, "protected_total": 4, "protected_surviving": 4, "protected_missing": [],
                "per_contribution": [{"contribution_id": f"CON-00{i}", "section": s, "survives": True} for i, s in ((1, "1.1"), (2, "1.2"), (3, "1.4"), (4, "1.5"))],
            }
            (tdp / "verification_report.json").write_text(json.dumps(ver_ok), encoding="utf-8")
            (tdp / "cra_final.jsonl").write_text("", encoding="utf-8")
            res = validate_audit.validate_dual_audit(tdp, cand, drawer)
            self.assertEqual(res["status"], "AUDIT_FAILED")
            self.assertTrue(any("RAW_SLUG_LEAK_DETECTED" in e for e in res["errors"]))
            self.assertTrue(any("DUPLICATE_PARENTHETICAL_EXPANSION" in e for e in res["errors"]))


    def test_11_pre_split_protects_numbered_exclusions_teaching_section_binds_directives_and_yaml_h1(self):
        ch2_like = (
            "---\n"
            "title: \"Chapter 2\"\n"
            "status: \"DRAFT\"\n"
            "---\n\n"
            "# Chapter 2: Communicating {#ch-2}\n\n"
            ":::context\n\n"
            "**Scan headline:** Win Eight Seconds.\n\n"
            "**Main message:** Keep it crisp.\n\n"
            ":::\n\n"
            "## 2.2 Pillar 1\n\n"
            "### 4. Treat Detail Like SALT and Write Explicit Exclusions\n\n"
            "This numbered teaching section explains salt and exclusions with over 150 words "
            + ("detail " * 160) + "\n\n"
            "1. Rule one\n"
            "2. Rule two\n"
            "3. Rule three\n\n"
            ":::axiom\n\n"
            "**Hard Law 2.3** Keep canonical records interactive-first.\n\n"
            ":::\n\n"
            "### What We Are NOT Covering Here (12-Chapter Exclusions)\n\n"
            "- Ch 1: A\n- Ch 2: B\n- Ch 3: C\n- Ch 4: D\n- Ch 5: E\n- Ch 6: F\n- Ch 7: G\n\n"
            "## 2.6 Audit\n\n"
            "Final body line.\n\n"
            ":::receipt\n\n"
            "### Work, Voice, Audit & Source Reading Verification Receipt\n\n"
            "| Check | Result |\n| --- | --- |\n| Pass | OK |\n\n"
            ":::\n"
        )
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            src = tdp / "ch2_reg.md"
            src.write_text(ch2_like, encoding="utf-8")
            res = pre_split.pre_split_document(src, tdp)
            by_id = {s["sec_id"]: s for s in res["sections"]}

            # (a) YAML frontmatter + H1 + :::context unified in preamble
            self.assertIn("# Chapter 2: Communicating", by_id["preamble"]["raw_text"])
            self.assertIn(":::context", by_id["preamble"]["raw_text"])

            # (b) Numbered teaching section 2.2.4 with :::axiom stays in BODY (NOT drawer!)
            self.assertIn("2.2.4", by_id)
            self.assertFalse(by_id["2.2.4"]["is_drawer"])
            self.assertIn("Hard Law 2.3", by_id["2.2.4"]["raw_text"])

            # (c) Real routing catalog and receipt ARE drawers, and :::receipt is bound into the drawer!
            self.assertEqual(len(res["drawer_sections"]), 2)
            receipt_sec = next(s for s in res["sections"] if "receipt" in s["heading"].lower())
            self.assertTrue(receipt_sec["is_drawer"])
            self.assertTrue(receipt_sec["raw_text"].lstrip().startswith(":::receipt"))
            self.assertNotIn(":::receipt", by_id["2.6"]["raw_text"])

            # (d) Directives balanced in BOTH body and drawer
            body_txt = "".join(s["raw_text"] for s in res["sections"] if not s["is_drawer"])
            drawer_txt = "".join(s["raw_text"] for s in res["sections"] if s["is_drawer"])
            body_lf = body_txt.replace("\r\n", "\n")
            self.assertEqual(body_lf.count("\n:::\n") + (1 if body_lf.rstrip().endswith(":::") else 0), 2)
            self.assertIn(":::receipt", drawer_txt)
            self.assertTrue(drawer_txt.rstrip().endswith(":::"))

    def test_12_keep_intact_preserves_passthrough_and_logs_cra(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree = json.loads((PACK_ROOT / "examples" / "sample_object_tree.json").read_text(encoding="utf-8"))
        # Add a KEEP_INTACT reference inside clean section 1.4 -> section 1.4 MUST remain PASSTHROUGH!
        tree["contributions"][0]["elements"].append({
            "element_id": "EL-001-INTACT",
            "section": "1.4",
            "line_span": [34, 34],
            "layer": "L1_CANONICAL",
            "element_role": "progression_application",
            "overlap_with_owner": "Applies deterministic verification to vault transitions.",
            "unique_attributes": ["SQLite compare-and-swap vault", "SHA-256 receipt hashing"],
            "incremental_tests": {"novelty": "YES", "depth": "YES", "function": "YES", "dependency": "NO", "actionability": "YES"},
            "disposition": "KEEP_INTACT",
            "writer_directive": "Already clean; keep intact as zero-token passthrough.",
        })
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            ps = pre_split.pre_split_document(src, tdp)
            res = compile_tree.validate_and_compile_tree(tree, ps, src.read_text(encoding="utf-8"))
            self.assertEqual(res["status"], "COMPILED_OK", res.get("errors"))
            modes = {s["sec_id"]: s["mode"] for s in res["manifest"]["sections"]}
            self.assertEqual(modes["1.4"], "PASSTHROUGH")
            self.assertTrue(any(r.get("element_id") == "EL-001-INTACT" and r.get("disposition") == "KEEP_INTACT" for r in res["cra_records"]))

    def test_13_compile_tree_blocks_l0_drop_visual_self_ownership_and_excised_fact_conflict(self):
        doc = (
            "# Chapter Test\n\n"
            "## Overview\n\n"
            "**Scan headline:** AI Amplifies Judgment.\n\n"
            "**Main message:** SLOP is effort asymmetry.\n\n"
            "## 1.1 Law One\n\n"
            "Ronacher started 141 Git repos in one year.\n\n"
            "## 1.2 Outcome Over Outputs\n\n"
            "Outputs are easy to fake like 141 shiny new Git repositories.\n\n"
            "Outcomes are stubborn and require verified pass^k reliability.\n\n"
            "| Trade-off | Rule |\n"
            "| --- | --- |\n"
            "| 1. Law One | No slop |\n"
            "| 2. Outcome | Use pass^k |\n"
        )
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            src = tdp / "doc.md"
            src.write_text(doc, encoding="utf-8")
            ps = pre_split.pre_split_document(src, tdp)

            # (a) L0_ORIENTATION_DROP_FORBIDDEN on **Scan headline:**
            tree_l0 = {
                "schema_version": "0.7", "document_id": "T-L0",
                "concepts": [{"concept_id": "C-1", "name": "Law"}],
                "contributions": [{
                    "contribution_id": "CON-1", "concept_id": "C-1", "kind": "law", "protected": True,
                    "atomic_truth": "Ronacher telemetry 141 repos.", "required_facts": ["141 Git repos"],
                    "canonical_home": {"home_section": "1.1", "clay_lines": [[11, 11]]},
                    "elements": [{
                        "element_id": "EL-L0", "section": "overview", "line_span": [5, 5],
                        "layer": "L0_FRAME", "element_role": "pure_echo", "overlap_with_owner": "Preview",
                        "unique_attributes": [],
                        "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "NO", "dependency": "NO", "actionability": "NO"},
                        "disposition": "DROP_ECHO", "writer_directive": "Drop scan headline",
                    }],
                    "contradictions": [],
                }],
                "section_compressions": [],
            }
            r_l0 = compile_tree.validate_and_compile_tree(tree_l0, ps, doc)
            self.assertEqual(r_l0["status"], "VALIDATION_ERROR")
            self.assertTrue(any("L0_ORIENTATION_DROP_FORBIDDEN" in e for e in r_l0["errors"]))

            # (b) EXCISED_REQUIRED_FACT_CONFLICT + VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT
            tree_bad = {
                "schema_version": "0.7", "document_id": "T-CONFLICT",
                "concepts": [{"concept_id": "C-1", "name": "Law"}],
                "contributions": [
                    {
                        "contribution_id": "CON-1", "concept_id": "C-1", "kind": "evidence", "protected": True,
                        "atomic_truth": "Ronacher 141 repos.", "required_facts": ["141 Git repos"],
                        "canonical_home": {"home_section": "1.1", "clay_lines": [[11, 11]]},
                        "elements": [
                            {
                                "element_id": "EL-DROP-141", "section": "1.2", "line_span": [15, 15],
                                "layer": "L1_CANONICAL", "element_role": "pure_echo", "overlap_with_owner": "Repeats 141",
                                "unique_attributes": [],
                                "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "NO", "dependency": "NO", "actionability": "NO"},
                                "disposition": "DROP_ECHO", "writer_directive": "Drop 141 echo",
                            },
                            {
                                "element_id": "EL-MIR-1", "section": "1.2", "line_span": [21, 21],
                                "layer": "L2_VISUAL", "element_role": "visual_mirror", "overlap_with_owner": "Mirrors CON-1",
                                "unique_attributes": ["table row"],
                                "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "YES", "dependency": "NO", "actionability": "NO"},
                                "disposition": "KEEP_INTACT", "writer_directive": "Keep row",
                            },
                        ],
                        "contradictions": [],
                    },
                    {
                        "contribution_id": "CON-2", "concept_id": "C-1", "kind": "law", "protected": True,
                        "atomic_truth": "Outcomes require pass^k.",
                        "required_facts": ["pass^k", "141 shiny new Git repositories"],  # CONFLICT with EL-DROP-141!
                        "canonical_home": {"home_section": "1.2", "clay_lines": [[15, 17]]},
                        "elements": [{
                            "element_id": "EL-MIR-2", "section": "1.2", "line_span": [22, 22],
                            "layer": "L2_VISUAL", "element_role": "visual_mirror", "overlap_with_owner": "Mirrors CON-2",
                            "unique_attributes": ["table row"],
                            "incremental_tests": {"novelty": "NO", "depth": "NO", "function": "YES", "dependency": "NO", "actionability": "NO"},
                            "disposition": "KEEP_INTACT", "writer_directive": "Keep row",
                        }],
                        "contradictions": [],
                    },
                    {
                        "contribution_id": "CON-TBL", "concept_id": "C-1", "kind": "evidence", "protected": True,
                        "atomic_truth": "Summary table at a glance.", "required_facts": [],
                        "canonical_home": {"home_section": "1.2", "clay_lines": [[19, 22]]},  # SELF-OWNERSHIP CONFLICT!
                        "elements": [], "contradictions": [],
                    },
                ],
                "section_compressions": [],
            }
            r_bad = compile_tree.validate_and_compile_tree(tree_bad, ps, doc)
            self.assertEqual(r_bad["status"], "VALIDATION_ERROR")
            self.assertTrue(any("EXCISED_REQUIRED_FACT_CONFLICT" in e for e in r_bad["errors"]))
            self.assertTrue(any("VISUAL_MIRROR_SELF_OWNERSHIP_CONFLICT" in e for e in r_bad["errors"]))

    def test_14_validate_audit_catches_unbalanced_directives_in_candidate_or_drawer(self):
        src = PACK_ROOT / "examples" / "synthetic_5test_benchmark.md"
        tree_p = PACK_ROOT / "examples" / "sample_object_tree.json"
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            pre_split.pre_split_document(src, tdp)
            subprocess.run([sys.executable, str(SCRIPTS / "compile_tree.py"), str(tree_p), "--run-dir", str(tdp)], check=True, capture_output=True)
            cand = tdp / "cand.md"
            drawer = tdp / "drawer.md"
            cand.write_text("# Cand\n\nSLOP cognitive debt P0 60 1,800 600 412 SQLite SHA-256 M4 Max 64GB\n\n:::axiom\nUnclosed block\n", encoding="utf-8")
            drawer.write_text("# Drawer\n\nStray close\n:::\n", encoding="utf-8")
            ver_ok = {
                "schema_version": "0.7", "authorization_ref": "AUTH-1", "final_user_review": "pending",
                "all_protected_survive": True, "protected_total": 4, "protected_surviving": 4, "protected_missing": [],
                "per_contribution": [{"contribution_id": f"CON-00{i}", "section": s, "survives": True} for i, s in ((1, "1.1"), (2, "1.2"), (3, "1.4"), (4, "1.5"))],
            }
            (tdp / "verification_report.json").write_text(json.dumps(ver_ok), encoding="utf-8")
            (tdp / "cra_final.jsonl").write_text("", encoding="utf-8")
            res = validate_audit.validate_dual_audit(tdp, cand, drawer)
            self.assertEqual(res["status"], "AUDIT_FAILED")
            self.assertTrue(any("UNBALANCED_DIRECTIVES (candidate)" in e for e in res["errors"]))
            self.assertTrue(any("UNBALANCED_DIRECTIVES (drawer)" in e for e in res["errors"]))


if __name__ == "__main__":
    unittest.main()
