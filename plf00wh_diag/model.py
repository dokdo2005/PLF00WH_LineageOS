from __future__ import annotations

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any
import hashlib
import json
import platform
import uuid
from datetime import datetime, timezone


class ModelStatus(str, Enum):
    UNKNOWN = "UNKNOWN"
    ROCKCHIP_DETECTED = "ROCKCHIP_DETECTED"
    PLF00WH_CANDIDATE = "PLF00WH_CANDIDATE"
    PLF00WH_VERIFIED = "PLF00WH_VERIFIED"


class ConnectionMode(str, Enum):
    NONE = "NONE"
    USB = "USB"
    ADB = "ADB"
    FASTBOOT = "FASTBOOT"
    ROCKCHIP_LOADER = "ROCKCHIP_LOADER"
    ROCKCHIP_MASKROM = "ROCKCHIP_MASKROM"
    UNKNOWN = "UNKNOWN"


class FirmwareProfile(str, Enum):
    UNKNOWN = "PLF00WH_UNKNOWN"
    AB326 = "PLF00WH_AB326"
    AB673 = "PLF00WH_AB673"
    AB767 = "PLF00WH_AB767"


@dataclass
class USBDevice:
    vid: str | None = None
    pid: str | None = None
    manufacturer: str | None = None
    product: str | None = None
    serial: str | None = None
    interfaces: list[str] = field(default_factory=list)
    source: str = "synthetic"
    location: str | None = None
    hierarchy: list[str] = field(default_factory=list)
    link_speed_mbps: int | None = None

    def masked(self) -> dict[str, Any]:
        value = asdict(self)
        if value["serial"]:
            value["serial"] = "<redacted>"
        return value


@dataclass
class DiagnosticReport:
    schema_version: str = "1.0"
    diagnostic_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    host_os: str = field(default_factory=platform.platform)
    tool_version: str = "0.1.0-alpha.0"
    external_tool_versions: dict[str, Any] = field(default_factory=dict)
    usb_devices: list[dict[str, Any]] = field(default_factory=list)
    connection_mode: str = ConnectionMode.NONE.value
    model_identification_status: str = ModelStatus.UNKNOWN.value
    firmware_profile: str = FirmwareProfile.UNKNOWN.value
    hardware_information: dict[str, Any] = field(default_factory=dict)
    adb_information: dict[str, Any] = field(default_factory=dict)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    executed_commands: list[dict[str, Any]] = field(default_factory=list)
    recommended_next_action: str = "No device selected; keep the result as UNKNOWN."

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False, sort_keys=True) + "\n"

    def to_text(self) -> str:
        lines = [
            "PLF00WH diagnostic report",
            f"Diagnostic ID: {self.diagnostic_id}",
            f"Timestamp: {self.timestamp}",
            f"Host OS: {self.host_os}",
            f"Connection mode: {self.connection_mode}",
            f"Model status: {self.model_identification_status}",
            f"Firmware profile: {self.firmware_profile}",
            "USB devices:",
        ]
        lines += [f"  - {json.dumps(device, ensure_ascii=False, sort_keys=True)}" for device in self.usb_devices]
        for title, values in (("Warnings", self.warnings), ("Errors", self.errors)):
            lines.append(f"{title}:")
            lines += [f"  - {value}" for value in values] or ["  - none"]
        lines.append(f"Recommended next action: {self.recommended_next_action}")
        return "\n".join(lines) + "\n"


def redact_text(text: str, serials: list[str] | None = None) -> str:
    for serial in serials or []:
        if serial:
            text = text.replace(serial, "<redacted>")
    return text


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()

