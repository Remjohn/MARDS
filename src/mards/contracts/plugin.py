"""Typed plugin metadata contract. This module does not load or execute plugins."""
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any, Mapping

_ID_RE = re.compile(r"^[a-z][a-z0-9]*(?:[._:-][a-z0-9]+)*$")
_SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
_KINDS = {"algorithm", "workflow", "application", "adapter", "infrastructure"}
_DETERMINISM = {"deterministic", "stochastic", "model_assisted", "human_authorized"}
_STATUSES = {"draft", "experimental", "approved", "deprecated", "retired"}


class ContractError(ValueError):
    """Raised when input does not satisfy the plugin manifest contract."""


@dataclass(frozen=True, slots=True)
class CapabilityRef:
    capability_id: str
    version_range: str

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "CapabilityRef":
        if set(value) != {"capability_id", "version_range"}:
            raise ContractError("capability reference must contain exactly capability_id and version_range")
        capability_id = value.get("capability_id")
        version_range = value.get("version_range")
        if not isinstance(capability_id, str) or not _ID_RE.fullmatch(capability_id):
            raise ContractError("invalid capability_id")
        if not isinstance(version_range, str) or not version_range.strip():
            raise ContractError("version_range must be a non-empty string")
        return cls(capability_id=capability_id, version_range=version_range)


@dataclass(frozen=True, slots=True)
class PluginManifest:
    plugin_id: str
    name: str
    version: str
    contract_version: str
    kind: str
    owner: str
    determinism: str
    status: str
    provides: tuple[CapabilityRef, ...]
    requires: tuple[CapabilityRef, ...]

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "PluginManifest":
        required = {"plugin_id", "name", "version", "contract_version", "kind", "owner", "determinism", "status", "provides", "requires"}
        allowed = required | {"resource_profile", "source_refs", "verification_refs"}
        missing = required - set(value)
        extra = set(value) - allowed
        if missing:
            raise ContractError(f"missing fields: {sorted(missing)}")
        if extra:
            raise ContractError(f"unknown fields: {sorted(extra)}")
        for field in ("plugin_id", "name", "version", "contract_version", "kind", "owner", "determinism", "status"):
            if not isinstance(value[field], str) or not value[field].strip():
                raise ContractError(f"{field} must be a non-empty string")
        if not _ID_RE.fullmatch(value["plugin_id"]):
            raise ContractError("invalid plugin_id")
        if not _SEMVER_RE.fullmatch(value["version"]):
            raise ContractError("version must be semantic versioning x.y.z")
        if not re.fullmatch(r"^\d+\.\d+\.\d+$", value["contract_version"]):
            raise ContractError("contract_version must be x.y.z")
        if value["kind"] not in _KINDS:
            raise ContractError(f"kind must be one of {sorted(_KINDS)}")
        if value["determinism"] not in _DETERMINISM:
            raise ContractError(f"determinism must be one of {sorted(_DETERMINISM)}")
        if value["status"] not in _STATUSES:
            raise ContractError(f"status must be one of {sorted(_STATUSES)}")
        if not isinstance(value["provides"], list) or not isinstance(value["requires"], list):
            raise ContractError("provides and requires must be arrays")
        for optional_list in ("source_refs", "verification_refs"):
            if optional_list in value and (not isinstance(value[optional_list], list) or not all(isinstance(x, str) for x in value[optional_list])):
                raise ContractError(f"{optional_list} must be an array of strings")
        if "resource_profile" in value:
            profile = value["resource_profile"]
            if not isinstance(profile, dict) or set(profile) - {"max_runtime_ms", "max_memory_mb", "network_access"}:
                raise ContractError("resource_profile has invalid shape or unknown keys")
            for key in ("max_runtime_ms", "max_memory_mb"):
                if key in profile and (not isinstance(profile[key], int) or profile[key] <= 0):
                    raise ContractError(f"resource_profile.{key} must be a positive integer")
            if "network_access" in profile and not isinstance(profile["network_access"], bool):
                raise ContractError("resource_profile.network_access must be boolean")
        return cls(
            plugin_id=value["plugin_id"], name=value["name"], version=value["version"],
            contract_version=value["contract_version"], kind=value["kind"], owner=value["owner"],
            determinism=value["determinism"], status=value["status"],
            provides=tuple(CapabilityRef.from_dict(x) for x in value["provides"]),
            requires=tuple(CapabilityRef.from_dict(x) for x in value["requires"]),
        )
