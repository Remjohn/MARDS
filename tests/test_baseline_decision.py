import csv
import hashlib
import html
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DECISION_NAME = "OWNER-DECISION-0001-22-module-baseline.md"
DECISION_PATH = ROOT / "governance" / "decisions" / DECISION_NAME
CATALOGUE_PATH = ROOT / "planning" / "module-catalogue.json"


def _normalise(value):
    return (
        html.unescape(value)
        .replace(r"\_", "_")
        .replace(r"\*", "*")
        .replace(r"\:", " :")
        .replace(r"\.", ".")
        .strip()
    )


def _source_modules(snapshot):
    text = snapshot.read_text(encoding="utf-8")
    start = text.index(r"# 3\. The revised 22 canonical modules")
    end = text.index(r"# 4\. The most important addition", start)
    section = text[start:end]
    modules = {}
    layer = None
    current = None
    for line in section.splitlines():
        match = re.match(r"^## Layer (\d+) - ", line)
        if match:
            layer = match.group(1)
            continue
        match = re.match(r"^### Module (\d+) - (.+)$", line)
        if match:
            current = int(match.group(1))
            modules[current] = {
                "name": html.unescape(match.group(2)),
                "layer": layer,
                "responsibilities": [],
            }
            continue
        match = re.match(r"^\d+\.\s+\*\*(.+?)\*\*\s+-\s+(.+)$", line)
        if match and current:
            modules[current]["responsibilities"].append(
                (html.unescape(match.group(1)), html.unescape(match.group(2)))
            )
    return modules


class BaselineDecisionTests(unittest.TestCase):
    def test_decision_record_scope_and_change_control(self):
        text = DECISION_PATH.read_text(encoding="utf-8")
        for required in (
            "owner-approved working baseline",
            "M01–M22",
            "M23/M24",
            "Change control",
            "does **not** imply",
            "historical proposals",
        ):
            self.assertIn(required, text)

    def test_catalogue_matches_source_and_module_manifests(self):
        catalogue = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
        self.assertEqual(catalogue["catalogue_status"], "owner_approved_working_baseline")
        self.assertEqual(catalogue["module_count"], 22)
        self.assertEqual(catalogue["decision_ref"], f"governance/decisions/{DECISION_NAME}")
        self.assertEqual(set(catalogue["layer_titles"]), {f"{n:02d}" for n in range(1, 7)})

        expected_ids = [f"M{n:02d}" for n in range(1, 23)]
        self.assertEqual([m["module_id"] for m in catalogue["modules"]], expected_ids)
        self.assertNotIn("M23", expected_ids)
        self.assertNotIn("M24", expected_ids)

        snapshot = ROOT / catalogue["source_snapshot"]
        source_modules = _source_modules(snapshot)
        self.assertEqual(len(source_modules), 22)
        catalogue_by_id = {m["module_id"]: m for m in catalogue["modules"]}

        for number in range(1, 23):
            module_id = f"M{number:02d}"
            manifest_path = ROOT / "modules" / module_id / "module.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            source = source_modules[number]
            self.assertEqual(manifest["module_id"], module_id)
            self.assertEqual(manifest["canonical_name"], catalogue_by_id[module_id]["canonical_name"])
            self.assertEqual(manifest["layer"], catalogue_by_id[module_id]["layer"])
            self.assertEqual(manifest["layer"]["id"], source["layer"])
            self.assertEqual(_normalise(manifest["canonical_name"]), _normalise(source["name"]))
            self.assertEqual(len(manifest["responsibilities"]), 8)
            self.assertEqual(len(source["responsibilities"]), 8)
            for actual, expected in zip(manifest["responsibilities"], source["responsibilities"]):
                self.assertEqual(_normalise(actual["name"]), _normalise(expected[0]), module_id)
                self.assertEqual(
                    _normalise(actual["responsibility"]), _normalise(expected[1]), module_id
                )

    def test_source_hash_and_navigation(self):
        catalogue = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
        snapshot = ROOT / catalogue["source_snapshot"]
        with (ROOT / "references" / "source_file_index.csv").open(encoding="utf-8", newline="") as handle:
            row = next(
                row for row in csv.DictReader(handle)
                if row["archive_path"] == catalogue["catalogue_source"]
            )
        self.assertEqual(hashlib.sha256(snapshot.read_bytes()).hexdigest(), row["sha256"])

        for relative in (
            "AGENTS.md",
            "README.md",
            "planning/STATUS.md",
            "governance/README.md",
            "planning/README.md",
            "docs/architecture/REPOSITORY_MAP.md",
        ):
            self.assertIn(DECISION_NAME, (ROOT / relative).read_text(encoding="utf-8"), relative)


if __name__ == "__main__":
    unittest.main()
