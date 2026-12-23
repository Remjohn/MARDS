import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import unittest
from mards.contracts.plugin import ContractError, PluginManifest


VALID = {
    "plugin_id": "mards.conscious_cuts.source.inspect",
    "name": "Source Inspector",
    "version": "0.1.0",
    "contract_version": "1.0.0",
    "kind": "algorithm",
    "owner": "M02",
    "determinism": "deterministic",
    "status": "experimental",
    "provides": [{"capability_id": "mards.media.source.inspect", "version_range": "1.x"}],
    "requires": [],
}


class PluginContractTests(unittest.TestCase):
    def test_valid_manifest_parses(self):
        manifest = PluginManifest.from_dict(VALID)
        self.assertEqual(manifest.plugin_id, VALID["plugin_id"])
        self.assertEqual(manifest.provides[0].capability_id, "mards.media.source.inspect")

    def test_missing_field_rejected(self):
        value = dict(VALID)
        value.pop("owner")
        with self.assertRaises(ContractError):
            PluginManifest.from_dict(value)

    def test_unknown_field_rejected(self):
        value = dict(VALID, arbitrary_authority=True)
        with self.assertRaises(ContractError):
            PluginManifest.from_dict(value)

    def test_invalid_id_rejected(self):
        value = dict(VALID, plugin_id="Not Valid")
        with self.assertRaises(ContractError):
            PluginManifest.from_dict(value)

    def test_bad_capability_ref_rejected(self):
        value = dict(VALID, provides=[{"capability_id":"BAD ID", "version_range":"1.x"}])
        with self.assertRaises(ContractError):
            PluginManifest.from_dict(value)


if __name__ == "__main__":
    unittest.main()
