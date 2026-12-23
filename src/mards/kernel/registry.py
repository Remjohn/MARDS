"""Deterministic metadata registry; it does not load or execute plugin code."""
from __future__ import annotations

from dataclasses import dataclass
import re

from mards.contracts.plugin import PluginManifest


class RegistryError(ValueError):
    """Raised when plugin metadata cannot be safely registered or resolved."""


@dataclass(frozen=True, slots=True)
class CapabilityProvider:
    plugin_id: str
    plugin_version: str
    capability_id: str
    version_range: str


class PluginRegistry:
    """In-memory metadata catalogue with fail-closed ambiguous resolution."""

    def __init__(self) -> None:
        self._manifests: dict[tuple[str, str], PluginManifest] = {}

    def register(self, manifest: PluginManifest) -> None:
        key = (manifest.plugin_id, manifest.version)
        if key in self._manifests:
            raise RegistryError(f"duplicate plugin registration: {key[0]}@{key[1]}")
        if manifest.status not in {"experimental", "approved"}:
            raise RegistryError("only experimental or approved manifests can be registered")
        self._manifests[key] = manifest

    def get(self, plugin_id: str, version: str) -> PluginManifest:
        try:
            return self._manifests[(plugin_id, version)]
        except KeyError as exc:
            raise RegistryError(f"plugin not registered: {plugin_id}@{version}") from exc

    def providers(self, capability_id: str) -> tuple[CapabilityProvider, ...]:
        found = []
        for manifest in self._manifests.values():
            for capability in manifest.provides:
                if capability.capability_id == capability_id:
                    found.append(CapabilityProvider(manifest.plugin_id, manifest.version, capability_id, capability.version_range))
        return tuple(sorted(found, key=lambda x: (x.plugin_id, x.plugin_version)))

    @staticmethod
    def _ranges_intersect(left: str, right: str) -> bool:
        """Support exact x.y.z and major-wildcard N.x ranges; reject other syntax."""
        pattern = re.compile(r"^(\d+)\.(x|\d+)\.(x|\d+)$")
        # Also accept compact major wildcard form such as 1.x.
        def parse(value: str):
            if re.fullmatch(r"\d+\.x", value):
                major = int(value.split('.')[0])
                return (major, None, None)
            match = pattern.fullmatch(value)
            if not match:
                raise RegistryError(f"unsupported capability version range: {value}")
            major, minor, patch = match.groups()
            return (int(major), None if minor == 'x' else int(minor), None if patch == 'x' else int(patch))
        a, b = parse(left), parse(right)
        for av, bv in zip(a, b):
            if av is not None and bv is not None and av != bv:
                return False
        return True

    def resolve(self, capability_id: str, *, plugin_id: str | None = None,
                required_version_range: str | None = None) -> CapabilityProvider:
        candidates = self.providers(capability_id)
        if plugin_id is not None:
            candidates = tuple(x for x in candidates if x.plugin_id == plugin_id)
        if required_version_range is not None:
            candidates = tuple(x for x in candidates if self._ranges_intersect(x.version_range, required_version_range))
        if not candidates:
            raise RegistryError(f"no provider found for capability: {capability_id}")
        if len(candidates) != 1:
            raise RegistryError(f"ambiguous capability provider for {capability_id}; pin plugin_id explicitly")
        return candidates[0]

    def manifests(self) -> tuple[PluginManifest, ...]:
        return tuple(sorted(self._manifests.values(), key=lambda x: (x.plugin_id, x.version)))
