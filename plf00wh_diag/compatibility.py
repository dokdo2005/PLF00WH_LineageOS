"""Offline, metadata-only compatibility analysis for PLF00WH AB767.

This module deliberately has no subprocess, device, filesystem-device, or
network integration. Inputs are sanitized evidence documents and small text or
XML metadata files only.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from typing import Any


SCHEMA_VERSION = "1.0"
MAX_INPUT_BYTES = 1_048_576
STATUSES = {"Confirmed", "Reported", "Inferred", "Unknown"}
OUTCOMES = {"Compatible", "Incompatible", "Unknown", "Blocked"}

ANDROID_API_EXPORT_KIND = "android_public_api"
ANDROID_API_ALLOWED_KEYS = {
    "android.build.model", "android.build.device", "android.build.product",
    "android.build.hardware", "android.build.board", "android.version.release",
    "android.version.sdk_int", "android.version.security_patch",
    "android.abi.supported", "android.abi.supported_32_bit",
    "android.abi.supported_64_bit", "android.process.is64_bit",
    "android.memory.total_bytes", "android.memory.available_bytes",
    "android.memory.low_ram_device", "android.storage.filesystem.total_bytes",
    "android.storage.filesystem.available_bytes", "android.graphics.gl.vendor",
    "android.graphics.gl.renderer", "android.graphics.gl.version",
    "android.display.width_px", "android.display.height_px",
    "android.display.density_dpi", "android.display.refresh_rate_hz",
    "android.display.supported_modes", "android.api.minimum_level",
    "android.feature.opengles", "android.feature.vulkan",
    "android.feature.touchscreen", "android.feature.wifi",
    "android.feature.bluetooth", "android.feature.usb_host",
    "android.feature.usb_accessory", "android.feature.audio_output",
    "android.feature.audio_low_latency", "android.feature.sensor_accelerometer",
    "android.feature.sensor_gyroscope", "android.feature.sensor_light",
}
ANDROID_API_PRIVATE_TOKENS = (
    "serial", "imei", "meid", "mac", "ssid", "bssid", "account", "token",
    "credential", "private_key", "certificate", "auth", "payment", "psam",
    "security_partition", "installed_app", "raw_log", "user_path",
)

GSI_CANDIDATES: tuple[dict[str, Any], ...] = (
    {"version": "18.1", "android_release": "11", "api_level": 30, "abi": "arm64", "vendor_interface": "Treble/VNDK/VINTF", "kernel": "4.19 baseline comparison", "partition": "A/B or A-only must be evidenced", "avb": "boot-chain compatibility required", "source_reference": "https://source.android.com/docs/core/tests/vts/gsi", "requirement_confidence": "Confirmed platform requirement; device fit Unknown"},
    {"version": "19.1", "android_release": "12L", "api_level": 32, "abi": "arm64", "vendor_interface": "Treble/VNDK/VINTF", "kernel": "vendor kernel/framework compatibility required", "partition": "layout must be evidenced", "avb": "boot-chain compatibility required", "source_reference": "https://source.android.com/docs/core/tests/vts/gsi", "requirement_confidence": "Reported/Confirmed platform requirements; device fit Unknown"},
    {"version": "20", "android_release": "13", "api_level": 33, "abi": "arm64", "vendor_interface": "Treble/VNDK/VINTF", "kernel": "vendor kernel/framework compatibility required", "partition": "layout must be evidenced", "avb": "boot-chain compatibility required", "source_reference": "https://source.android.com/docs/core/tests/vts/gsi", "requirement_confidence": "Reported/Confirmed platform requirements; device fit Unknown"},
    {"version": "21", "android_release": "14", "api_level": 34, "abi": "arm64", "vendor_interface": "Treble/VNDK/VINTF", "kernel": "vendor kernel/framework compatibility required", "partition": "layout must be evidenced", "avb": "boot-chain compatibility required", "source_reference": "https://source.android.com/docs/core/tests/vts/gsi", "requirement_confidence": "Reported/Confirmed platform requirements; device fit Unknown"},
    {"version": "22.x", "android_release": "15", "api_level": 35, "abi": "arm64", "vendor_interface": "Treble/VINTF; VNDK behavior changed", "kernel": "vendor kernel/framework compatibility required", "partition": "layout must be evidenced", "avb": "boot-chain compatibility required", "source_reference": "https://source.android.com/docs/core/architecture/kernel", "requirement_confidence": "Reported/Confirmed platform requirements; device fit Unknown"},
)


class CompatibilityInputError(ValueError):
    pass


def _redact(value: Any, key: str = "") -> Any:
    lowered = key.lower()
    if any(token in lowered for token in ("serial", "mac_address", "auth_key", "token", "credential", "signature", "user_path")):
        return "<redacted>"
    if isinstance(value, dict):
        result = {str(k): _redact(v, str(k)) for k, v in value.items()}
        evidence_key = str(result.get("key", "")).lower()
        if any(token in evidence_key for token in ("serial", "mac_address", "auth_key", "token", "credential", "signature", "user_path")) and "value" in result:
            result["value"] = "<redacted>"
        return result
    if isinstance(value, list):
        return [_redact(item, key) for item in value]
    return value


def _read_limited(path: Path) -> str:
    if not path.is_file():
        raise CompatibilityInputError(f"input is not a regular file: {path}")
    if path.stat().st_size > MAX_INPUT_BYTES:
        raise CompatibilityInputError(f"input exceeds {MAX_INPUT_BYTES} bytes")
    return path.read_text(encoding="utf-8")


def _record(key: str, value: Any, status: str = "Reported", source: str = "offline input", **extra: Any) -> dict[str, Any]:
    return {"key": key, "value": value, "status": status, "source": source, **extra}


def _document(records: list[dict[str, Any]], model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    return _redact({
        "schema_version": SCHEMA_VERSION,
        "synthetic": True,
        "device": {"model": model or "PLF00WH", "firmware_profile": profile or "PLF00WH_AB767"},
        "evidence": records,
    })


def validate_document(document: Any, expected_model: str = "PLF00WH", expected_profile: str = "PLF00WH_AB767") -> list[str]:
    errors: list[str] = []
    if not isinstance(document, dict):
        return ["document must be an object"]
    if document.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"unsupported schema_version: {document.get('schema_version')!r}")
    device = document.get("device", {})
    if not isinstance(device, dict):
        errors.append("device must be an object")
    else:
        if device.get("model") not in {None, expected_model}:
            errors.append("input model is not PLF00WH")
        if device.get("firmware_profile") not in {None, expected_profile}:
            errors.append("input firmware profile is not PLF00WH_AB767")
    records = document.get("evidence")
    if not isinstance(records, list):
        errors.append("evidence must be a list")
        return errors
    for index, item in enumerate(records):
        if not isinstance(item, dict):
            errors.append(f"evidence[{index}] must be an object")
            continue
        if not isinstance(item.get("key"), str) or not item["key"]:
            errors.append(f"evidence[{index}].key is required")
        if item.get("status") not in STATUSES:
            errors.append(f"evidence[{index}].status is invalid")
        if "value" not in item:
            errors.append(f"evidence[{index}].value is required")
        for field in ("applicable_model", "applicable_profile", "limitations"):
            if field in item and not isinstance(item[field], (str, list, type(None))):
                errors.append(f"evidence[{index}].{field} has an invalid type")
        if document.get("export_kind") == ANDROID_API_EXPORT_KIND:
            key = item.get("key")
            if isinstance(key, str) and (key not in ANDROID_API_ALLOWED_KEYS or any(token in key.lower() for token in ANDROID_API_PRIVATE_TOKENS)):
                errors.append(f"privacy-sensitive or non-allowlisted Android API key is rejected: {key}")
    return errors


def parse_properties(text: str, model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    records: list[dict[str, Any]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition("=")
        if not separator:
            key, separator, value = line.partition(":")
        if not separator:
            continue
        key, value = key.strip(), value.strip()
        records.append(_record(key, value, "Reported", "sanitized Android property text", applicable_model=model or "PLF00WH", applicable_profile=profile or "PLF00WH_AB767"))
    return _document(records, model, profile)


def parse_kernel_config(text: str, model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    records: list[dict[str, Any]] = []
    for line in text.splitlines():
        match = re.match(r"\s*(CONFIG_[A-Z0-9_]+)=(.*)", line)
        if match:
            records.append(_record(f"kernel_config.{match.group(1)}", match.group(2), "Reported", "sanitized kernel configuration", applicable_model=model or "PLF00WH", applicable_profile=profile or "PLF00WH_AB767"))
    return _document(records, model, profile)


def parse_vintf_xml(text: str, kind: str = "manifest", model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    if re.search(r"<!DOCTYPE|<!ENTITY|\bSYSTEM\b|\bPUBLIC\b", text, flags=re.IGNORECASE):
        raise CompatibilityInputError("external entities and DTD declarations are not allowed")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise CompatibilityInputError(f"invalid VINTF XML: {exc}") from exc
    records: list[dict[str, Any]] = []
    version = root.attrib.get("version")
    if version:
        records.append(_record("vintf.version", version, "Reported", f"offline VINTF {kind} XML"))
    fcm = root.attrib.get("target-level") or root.attrib.get("target-level".replace("-", "_"))
    if fcm:
        records.append(_record("vintf.target_fcm_level", fcm, "Reported", f"offline VINTF {kind} XML"))
    for hal in root.iter():
        if hal.tag.rsplit("}", 1)[-1] == "hal":
            name = hal.attrib.get("format") or "declared-hal"
            records.append(_record("vintf.hal", name, "Reported", f"offline VINTF {kind} XML"))
    return _document(records, model, profile)


def parse_metadata_json(text: str, kind: str, model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise CompatibilityInputError(f"invalid JSON: {exc.msg}") from exc
    if not isinstance(payload, dict):
        raise CompatibilityInputError("metadata JSON must be an object")
    if "schema_version" in payload and "evidence" in payload:
        return _redact(payload)
    def normalized_key(key: str) -> str:
        if kind == "partition":
            return key if key.startswith("partition.") or key in {"ab_layout", "dynamic_partitions", "super_partition"} else f"partition.{key}"
        if kind == "avb":
            return {
                "metadata_present": "avb.metadata",
                "boot_header_version": "boot.header_version",
                "bootloader_lock_state": "bootloader.lock_state",
                "verified_boot_state": "verified_boot_state",
            }.get(key, f"avb.{key}")
        return f"{kind}.{key}"
    records = [_record(normalized_key(key), value, "Reported", f"offline {kind} metadata") for key, value in payload.items()]
    return _document(records, model, profile)


def load_input(path: Path, kind: str | None = None, model: str | None = None, profile: str | None = None) -> dict[str, Any]:
    text = _read_limited(path)
    selected = kind or ("xml" if path.suffix.lower() == ".xml" else "properties" if path.suffix.lower() in {".prop", ".properties"} else "json")
    if selected == "json":
        try:
            document = parse_metadata_json(text, "metadata", model, profile)
        except CompatibilityInputError:
            raise
    elif selected in {"properties", "android-properties"}:
        document = parse_properties(text, model, profile)
    elif selected in {"kernel-config", "config"}:
        document = parse_kernel_config(text, model, profile)
    elif selected in {"xml", "vintf-manifest", "vintf-matrix"}:
        document = parse_vintf_xml(text, "matrix" if selected == "vintf-matrix" else "manifest", model, profile)
    else:
        raise CompatibilityInputError(f"unsupported input kind: {selected}")
    errors = validate_document(document)
    if errors:
        raise CompatibilityInputError("; ".join(errors))
    return document


def _records(document: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = {}
    for record in document.get("evidence", []):
        result.setdefault(record["key"], []).append(record)
    return result


def _value(records: dict[str, list[dict[str, Any]]], *keys: str) -> tuple[Any, str, bool]:
    found: list[dict[str, Any]] = []
    for key in keys:
        found.extend(records.get(key, []))
    if not found:
        return None, "Unknown", False
    values = {json.dumps(item.get("value"), sort_keys=True) for item in found}
    conflict = len(values) > 1
    priority = {"Confirmed": 4, "Reported": 3, "Inferred": 2, "Unknown": 1}
    status = max((item.get("status", "Unknown") for item in found), key=lambda item: priority.get(item, 0))
    return ("<conflict>" if conflict else found[0].get("value")), status, conflict


def _bool(value: Any) -> bool | None:
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.lower() in {"true", "false"}:
        return value.lower() == "true"
    return None


def _android_api_analysis(records: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    def item(*keys: str) -> dict[str, Any]:
        value, status, conflict = _value(records, *keys)
        return {"value": value, "status": status, "conflict": conflict}

    supported = item("android.abi.supported")
    supported_value = supported["value"] if isinstance(supported["value"], list) else []
    process = item("android.process.is64_bit")
    return {
        "identity": {key: item(f"android.build.{key}") for key in ("model", "device", "product", "hardware", "board")},
        "android_version": {key: item(f"android.version.{key}") for key in ("release", "sdk_int", "security_patch")},
        "abi": {
            "supported_abis": {**supported, "value": supported_value or None},
            "supported_32_bit": item("android.abi.supported_32_bit"),
            "supported_64_bit": item("android.abi.supported_64_bit"),
            "process_is64_bit": process,
            "interpretation": "App process bitness and supported ABI lists are separate from SoC architecture.",
        },
        "memory_storage": {
            "total_bytes": item("android.memory.total_bytes"),
            "available_bytes": item("android.memory.available_bytes"),
            "low_ram_device": item("android.memory.low_ram_device"),
            "filesystem_total_bytes": item("android.storage.filesystem.total_bytes"),
            "filesystem_available_bytes": item("android.storage.filesystem.available_bytes"),
            "limitation": "RAM and filesystem capacity do not identify physical RAM or eMMC model.",
        },
        "graphics_display": {
            f"android.graphics.gl.{key}": item(f"android.graphics.gl.{key}") for key in ("vendor", "renderer", "version")
        } | {f"android.display.{key}": item(f"android.display.{key}") for key in ("width_px", "height_px", "density_dpi", "refresh_rate_hz", "supported_modes")},
        "framework_features": {
            key.removeprefix("android.feature."): {**record, "declaration_only": True}
            for key, values in records.items() if key.startswith("android.feature.")
            for record in [{"value": _value(records, key)[0], "status": _value(records, key)[1], "conflict": _value(records, key)[2]}]
        },
        "unsupported_api_fields": [
            record["key"] for values in records.values() for record in values
            if record["key"] == "android.api.minimum_level" and isinstance(record.get("value"), int) and record["value"] > 30
        ],
        "limitations": [
            "Framework feature declarations are not proof that a HAL or peripheral works.",
            "GL strings identify the exposed renderer, not complete driver compatibility.",
            "Public APIs do not expose GPT, partitions, AVB, bootloader, Loader, or MaskROM state.",
        ],
    }


def analyze(document: dict[str, Any]) -> dict[str, Any]:
    errors = validate_document(document)
    if errors:
        raise CompatibilityInputError("; ".join(errors))
    records = _records(document)
    conflicts = [key for key, items in records.items() if len({json.dumps(i.get("value"), sort_keys=True) for i in items}) > 1]
    missing: list[str] = []

    abi_value, abi_status, abi_conflict = _value(records, "ro.product.cpu.abi", "userspace_abi")
    abilist, abilist_status, abilist_conflict = _value(records, "ro.product.cpu.abilist", "userspace_abilist")
    kernel_arch, kernel_status, _ = _value(records, "kernel_architecture")
    cpu_arch, cpu_status, _ = _value(records, "cpu_architecture", "soc_architecture")
    abi_list = [part.strip() for part in str(abilist).split(",") if part.strip()] if abilist not in (None, "<conflict>") else []
    if abi_value is None: missing.append("userspace ABI (ro.product.cpu.abi/abilist)")
    abi_analysis = {
        "soc_architecture": {"value": cpu_arch, "status": cpu_status},
        "kernel_architecture": {"value": kernel_arch, "status": kernel_status},
        "userspace_abi": {"value": abi_value, "status": abi_status},
        "userspace_abis": {"value": abi_list or None, "status": abilist_status},
        "supports_32_bit_userspace": any("armeabi-v7a" in item or item == "armeabi" for item in abi_list),
        "supports_64_bit_userspace": any("arm64" in item for item in abi_list) or (isinstance(abi_value, str) and "arm64" in abi_value),
        "gsi_architecture_requirement": "arm64" if cpu_arch in {"arm64", "aarch64", "ARM64"} else "Unknown",
        "conflict": abi_conflict or abilist_conflict,
    }

    treble, treble_status, treble_conflict = _value(records, "ro.treble.enabled", "treble")
    vndk, vndk_status, vndk_conflict = _value(records, "ro.vndk.version", "vndk.version")
    vintf_version, vintf_status, _ = _value(records, "vintf.version")
    fcm, fcm_status, _ = _value(records, "vintf.target_fcm_level", "target_fcm_level")
    if treble is None: missing.append("Treble (ro.treble.enabled)")
    if vndk is None: missing.append("VNDK version")
    if vintf_version is None: missing.append("VINTF manifest version")
    treble_analysis = {"treble_enabled": {"value": _bool(treble) if treble is not None else None, "status": treble_status}, "vndk_version": {"value": vndk, "status": vndk_status}, "vintf_version": {"value": vintf_version, "status": vintf_status}, "target_fcm_level": {"value": fcm, "status": fcm_status}, "formal_libvintf_validation": "Required", "conflict": treble_conflict or vndk_conflict}

    partition_keys = ("partition.ab", "ab_layout", "dynamic_partitions", "super_partition", "partition.system", "partition.vendor", "partition.product", "partition.odm", "partition.candidate_images")
    partition_analysis: dict[str, Any] = {"evidence": {}, "conflict": False}
    for key in partition_keys:
        value, status, conflict = _value(records, key)
        partition_analysis["evidence"][key] = {"value": value, "status": status}
        partition_analysis["conflict"] |= conflict
    candidates = partition_analysis["evidence"].get("partition.candidate_images", {}).get("value")
    size_comparison: dict[str, str] = {}
    if isinstance(candidates, dict):
        for name, candidate in candidates.items():
            target = partition_analysis["evidence"].get(f"partition.{name}", {}).get("value")
            candidate_size = candidate.get("size_bytes") if isinstance(candidate, dict) else None
            target_size = target.get("size_bytes") if isinstance(target, dict) else None
            if isinstance(candidate_size, int) and isinstance(target_size, int):
                size_comparison[name] = "fits" if candidate_size <= target_size else "too_large"
            else:
                size_comparison[name] = "Unknown"
    partition_analysis["candidate_size_comparison"] = size_comparison
    if all(item["value"] is None for item in partition_analysis["evidence"].values()): missing.append("partition metadata")
    avb_keys = ("avb.metadata", "boot.header_version", "bootloader.lock_state", "verified_boot_state")
    avb_analysis: dict[str, Any] = {"evidence": {}, "conflict": False}
    for key in avb_keys:
        value, status, conflict = _value(records, key)
        avb_analysis["evidence"][key] = {"value": value, "status": status}
        avb_analysis["conflict"] |= conflict
    if all(item["value"] is None for item in avb_analysis["evidence"].values()): missing.append("AVB/boot metadata")

    recovery, recovery_status, recovery_conflict = _value(records, "recovery_readiness")
    recovery_hold = recovery in (None, "HOLD", "hold") or recovery_conflict
    if recovery is None: recovery = "HOLD"; recovery_status = "Unknown"
    blockers = ["Recovery readiness is HOLD"] if recovery_hold else []
    gsi_matrix: list[dict[str, Any]] = []
    for candidate in GSI_CANDIDATES:
        item = dict(candidate)
        if recovery_hold:
            item["compatibility"] = "Blocked"
            item["reason"] = "Recovery readiness HOLD"
        elif missing:
            item["compatibility"] = "Unknown"
            item["reason"] = "required evidence is missing"
        else:
            item["compatibility"] = "Unknown"
            item["reason"] = "analyzer does not perform installation or boot validation"
        gsi_matrix.append(item)

    status_counts = {status: sum(record.get("status") == status for record in document["evidence"]) for status in STATUSES}
    android_api_analysis = _android_api_analysis(records) if document.get("export_kind") == ANDROID_API_EXPORT_KIND else None
    return {
        "schema_version": SCHEMA_VERSION,
        "device": document.get("device", {}),
        "synthetic_input": bool(document.get("synthetic", False)),
        "evidence_summary": status_counts,
        "abi_analysis": abi_analysis,
        "treble_vndk_vintf_analysis": treble_analysis,
        "partition_analysis": partition_analysis,
        "avb_boot_analysis": avb_analysis,
        "gsi_matrix": gsi_matrix,
        "conflicting_evidence": sorted(set(conflicts)),
        "missing_evidence": sorted(set(missing)),
        "blocking_factors": blockers,
        "recovery_readiness": {"value": recovery, "status": recovery_status, "conflict": recovery_conflict},
        "installation_readiness": "Blocked" if recovery_hold else "Unknown",
        "android_api_analysis": android_api_analysis,
        "limitations": ["Offline metadata analysis only", "No libvintf validation", "No external command execution", "No image, disk, partition, or GSI artifact access", "Compatible is never emitted without complete device-specific evidence"],
    }


def text_report(result: dict[str, Any]) -> str:
    lines = ["PLF00WH offline compatibility report", f"Device: {result['device']}", f"Synthetic input: {result['synthetic_input']}", f"Installation readiness: {result['installation_readiness']}", f"Recovery readiness: {result['recovery_readiness']['value']} ({result['recovery_readiness']['status']})", "", "Evidence summary:"]
    lines.extend(f"  - {key}: {value}" for key, value in result["evidence_summary"].items())
    lines.append("Blocking factors:")
    lines.extend(f"  - {item}" for item in result["blocking_factors"]) or lines.append("  - none")
    lines.append("GSI matrix:")
    lines.extend(f"  - LineageOS {item['version']} / Android {item['android_release']}: {item['compatibility']} ({item['reason']})" for item in result["gsi_matrix"])
    lines.append("Missing evidence:")
    lines.extend(f"  - {item}" for item in result["missing_evidence"]) or lines.append("  - none")
    return "\n".join(lines) + "\n"
