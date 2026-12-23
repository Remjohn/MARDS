import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import unittest
from mards.contracts.plugin import PluginManifest
from mards.kernel.registry import PluginRegistry, RegistryError


def manifest(plugin_id: str, cap: str = "mards.media.source.inspect") -> PluginManifest:
    return PluginManifest.from_dict({
        "plugin_id": plugin_id, "name": plugin_id, "version": "0.1.0", "contract_version": "1.0.0",
        "kind": "algorithm", "owner": "M02", "determinism": "deterministic", "status": "experimental",
        "provides": [{"capability_id": cap, "version_range": "1.x"}], "requires": [],
    })


class PluginRegistryTests(unittest.TestCase):
    def test_register_and_resolve_single_provider(self):
        registry = PluginRegistry()
        registry.register(manifest("mards.plugin.one"))
        provider = registry.resolve("mards.media.source.inspect")
        self.assertEqual(provider.plugin_id, "mards.plugin.one")

    def test_duplicate_registration_rejected(self):
        registry = PluginRegistry()
        value = manifest("mards.plugin.one")
        registry.register(value)
        with self.assertRaises(RegistryError):
            registry.register(value)

    def test_ambiguous_provider_fails_closed(self):
        registry = PluginRegistry()
        registry.register(manifest("mards.plugin.one"))
        registry.register(manifest("mards.plugin.two"))
        with self.assertRaises(RegistryError):
            registry.resolve("mards.media.source.inspect")

    def test_explicit_provider_resolves_ambiguity(self):
        registry = PluginRegistry()
        registry.register(manifest("mards.plugin.one"))
        registry.register(manifest("mards.plugin.two"))
        provider = registry.resolve("mards.media.source.inspect", plugin_id="mards.plugin.two")
        self.assertEqual(provider.plugin_id, "mards.plugin.two")

    def test_version_range_intersection(self):
        registry = PluginRegistry()
        registry.register(manifest("mards.plugin.one"))
        provider = registry.resolve("mards.media.source.inspect", required_version_range="1.x")
        self.assertEqual(provider.plugin_id, "mards.plugin.one")

    def test_incompatible_version_range_fails_closed(self):
        registry = PluginRegistry()
        registry.register(manifest("mards.plugin.one"))
        with self.assertRaises(RegistryError):
            registry.resolve("mards.media.source.inspect", required_version_range="2.x")

    def test_draft_plugin_not_registered(self):
        registry = PluginRegistry()
        draft = PluginManifest.from_dict({
            "plugin_id":"mards.plugin.draft", "name":"Draft", "version":"0.1.0", "contract_version":"1.0.0",
            "kind":"algorithm", "owner":"M02", "determinism":"deterministic", "status":"draft", "provides":[], "requires":[]
        })
        with self.assertRaises(RegistryError):
            registry.register(draft)


if __name__ == "__main__":
    unittest.main()
