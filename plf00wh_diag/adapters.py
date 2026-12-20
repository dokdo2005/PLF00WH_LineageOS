from __future__ import annotations

import json
import re
import shutil
import platform
from pathlib import Path
from typing import Iterable

from .model import ConnectionMode, FirmwareProfile, USBDevice
from .runner import CommandRunner


ROCKCHIP_VID = "2207"


def identify_firmware_profile(kernel: str | None, firmware_number: str | int | None) -> FirmwareProfile:
    """Infer an AB profile only from explicit kernel and firmware-number evidence.

    USB VID/PID is intentionally not an input: 2207:0006 identifies a USB
    transport, not a PLF00WH firmware profile.
    """
    normalized_kernel = (kernel or "").strip().lower()
    normalized_number = str(firmware_number or "").strip().lower()
    if re.search(r"(?:^|[^0-9])4\.19\.193-ab767(?:[^0-9]|$)", normalized_kernel) and normalized_number == "767":
        return FirmwareProfile.AB767
    return FirmwareProfile.UNKNOWN


def parse_usb_fixture(lines: Iterable[str]) -> list[USBDevice]:
    devices: list[USBDevice] = []
    for line in lines:
        # fixture format: vid:pid|manufacturer|product|serial|interfaces
        parts = line.strip().split("|", 4)
        if len(parts) < 3 or not re.fullmatch(r"[0-9a-fA-F]{4}:[0-9a-fA-F]{4}", parts[0]):
            continue
        vid, pid = parts[0].lower().split(":")
        devices.append(USBDevice(vid, pid, parts[1] or None, parts[2] or None,
                                 parts[3] or None, (parts[4].split(",") if len(parts) == 5 and parts[4] else []), "fixture"))
    return devices


def _usb_id(value: object) -> str | None:
    if value is None:
        return None
    text = str(value).strip().lower()
    if text.startswith("0x"):
        try:
            return f"{int(text, 16) & 0xffff:04x}"
        except ValueError:
            return None
    if re.fullmatch(r"[0-9]+", text):
        try:
            return f"{int(text, 10) & 0xffff:04x}"
        except ValueError:
            return None
    match = re.search(r"([0-9a-f]{1,8})$", text)
    return match.group(1).zfill(4)[-4:] if match else None


def parse_ioreg_usb(payload: str) -> list[USBDevice]:
    """Parse IOUSBHostDevice blocks from ioreg -p IOUSB -l -w 0 output."""
    devices: list[USBDevice] = []
    blocks = re.split(r"(?m)^\s*\+-o\s+", payload)
    for block in blocks[1:]:
        def value(*keys: str) -> str | None:
            for key in keys:
                match = re.search(rf'"{re.escape(key)}"\s*=\s*"?([^"\n]+)"?', block)
                if match:
                    return match.group(1).strip()
            return None
        vid = value("idVendor", "USB Vendor ID", "vendor_id")
        pid = value("idProduct", "USB Product ID", "product_id")
        if vid is None and pid is None:
            continue
        devices.append(USBDevice(
            _usb_id(vid), _usb_id(pid), value("USB Vendor Name", "USB Vendor", "manufacturer"),
            value("USB Product Name", "USB Product", "product") or block.splitlines()[0].split("@", 1)[0].strip(),
            value("USB Serial Number", "serial_num", "serial"), [], "macos-ioreg",
            value("location_id", "location"), [],
            int(value("USB Link Speed", "link_speed") or 0) or None,
        ))
    return devices


def parse_sw_vers(payload: str) -> dict[str, str]:
    """Parse `sw_vers` output while keeping product and build versions distinct."""
    values: dict[str, str] = {}
    for line in payload.splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            continue
        key = key.strip().lower().replace(" ", "_")
        if key == "productversion":
            values["macos_product_version"] = value.strip()
        elif key == "buildversion":
            values["macos_build_version"] = value.strip()
        elif key == "productname":
            values["macos_product_name"] = value.strip()
    return values


def parse_adb_devices(payload: str) -> dict[str, object]:
    """Return transport and authentication state without exposing serials."""
    rows: list[dict[str, str]] = []
    for line in payload.splitlines():
        if not line.strip() or line.startswith("List of devices"):
            continue
        parts = line.split()
        if len(parts) >= 2:
            rows.append({"serial": "<redacted>", "state": parts[1]})
    states = [row["state"] for row in rows]
    state = states[0] if states else "none"
    return {
        "transport": "connected" if state in {"device", "unauthorized", "offline"} else "not_detected",
        "authentication": {"device": "authenticated", "unauthorized": "unauthorized", "offline": "offline"}.get(state, "unknown"),
        "state": state,
        "devices": rows,
    }


def parse_adb_service_error(payload: str) -> str:
    lowered = payload.lower()
    if "closed" in lowered:
        return "closed"
    if "connect failed" in lowered:
        return "connect_failed"
    return "unknown" if payload.strip() else "not_tested"


def parse_adb_observation(devices_output: str, shell_error: str = "", sync_error: str = "", features: str = "") -> dict[str, object]:
    result = parse_adb_devices(devices_output)
    result.update({
        "features": [line.strip() for line in features.splitlines() if line.strip()],
        "shell_service": "accessible" if not shell_error.strip() else parse_adb_service_error(shell_error),
        "sync_service": "accessible" if not sync_error.strip() else parse_adb_service_error(sync_error),
    })
    return result


def parse_macos_system_profiler(payload: str | dict) -> tuple[list[USBDevice], list[str]]:
    """Parse system_profiler JSON without assuming a fixed USB tree depth."""
    errors: list[str] = []
    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except json.JSONDecodeError as exc:
            return [], [f"invalid system_profiler JSON: {exc.msg}"]
    devices: list[USBDevice] = []

    def visit(node: object, parents: list[str]) -> None:
        if isinstance(node, list):
            for item in node:
                visit(item, parents)
            return
        if not isinstance(node, dict):
            return
        vendor = node.get("USB Vendor ID") or node.get("vendor_id") or node.get("Vendor ID")
        product = node.get("USB Product ID") or node.get("product_id") or node.get("Product ID")
        product_name = node.get("USB Product Name") or node.get("_name") or node.get("name")
        vendor_name = node.get("USB Vendor Name") or node.get("manufacturer") or node.get("Manufacturer")
        if vendor is not None or product is not None:
            devices.append(USBDevice(
                _usb_id(vendor), _usb_id(product), str(vendor_name) if vendor_name else None,
                str(product_name) if product_name else None,
                str(node.get("USB Serial Number") or node.get("serial_num") or "") or None,
                [], "macos-system_profiler",
                str(node.get("location_id") or node.get("location") or "") or None,
                parents[:],
            ))
        label = str(product_name or vendor_name or node.get("_name") or "")
        next_parents = parents + [label] if label else parents
        for child in node.values():
            visit(child, next_parents)

    visit(payload.get("SPUSBDataType", payload), [])
    return devices, errors


def diff_usb_devices(before: list[USBDevice], after: list[USBDevice]) -> dict[str, list[dict]]:
    def key(device: USBDevice) -> tuple:
        return (device.vid, device.pid, device.product, device.manufacturer, device.location)
    old = {key(device): device.masked() for device in before}
    new = {key(device): device.masked() for device in after}
    return {"added": [new[k] for k in new.keys() - old.keys()], "removed": [old[k] for k in old.keys() - new.keys()]}


def enumerate_macos_system_profiler(runner: CommandRunner) -> tuple[list[USBDevice], list[str], dict[str, str]]:
    result = runner.run(("system_profiler", "SPUSBDataType", "-json"))
    if result.timed_out:
        return [], ["system_profiler timed out"], {}
    if result.returncode != 0:
        return [], [result.stderr or "system_profiler failed"], {}
    devices, errors = parse_macos_system_profiler(result.stdout)
    if not devices:
        ioreg = runner.run(("ioreg", "-p", "IOUSB", "-l", "-w", "0"))
        if ioreg.returncode == 0 and not ioreg.timed_out:
            devices = parse_ioreg_usb(ioreg.stdout)
        else:
            errors.append("ioreg fallback unavailable or failed")
    metadata: dict[str, str] = {}
    for command, args, field in (
        ("sw_vers", ("-productName", "-productVersion", "-buildVersion"), "macos_version"),
        ("uname", ("-m",), "architecture"),
    ):
        info = runner.run((command, *args))
        if info.returncode == 0 and not info.timed_out:
            if command == "sw_vers":
                metadata.update(parse_sw_vers(info.stdout))
            else:
                metadata[field] = info.stdout.strip()
        else:
            errors.append(f"{command} unavailable or failed")
    return devices, errors, metadata


def enumerate_linux_sysfs(root: str = "/sys/bus/usb/devices") -> list[USBDevice]:
    base = Path(root)
    if not base.is_dir():
        return []
    result = []
    for entry in base.iterdir():
        try:
            vid = (entry / "idVendor").read_text().strip()
            pid = (entry / "idProduct").read_text().strip()
        except OSError:
            continue
        if not re.fullmatch(r"[0-9a-fA-F]{4}", vid) or not re.fullmatch(r"[0-9a-fA-F]{4}", pid):
            continue
        def read(name: str) -> str | None:
            try: return (entry / name).read_text().strip() or None
            except OSError: return None
        result.append(USBDevice(vid.lower(), pid.lower(), read("manufacturer"), read("product"), read("serial"), [], "linux-sysfs"))
    return result


def available_tools() -> dict[str, bool]:
    return {name: shutil.which(name) is not None for name in (
        "adb", "fastboot", "rkdeveloptool", "powershell", "system_profiler", "ioreg", "sw_vers", "uname"
    )}


def adb_tool_metadata(runner: CommandRunner) -> dict[str, str | None]:
    """Describe the host adb binary; this never opens an Android service."""
    path = shutil.which("adb")
    result: dict[str, str | None] = {
        "path": path,
        "version": None,
        "architecture": platform.machine(),
    }
    if path:
        version = runner.run(("adb", "version"))
        if version.returncode == 0 and not version.timed_out:
            first = next((line.strip() for line in version.stdout.splitlines() if line.strip()), "")
            result["version"] = first or None
    return result


def infer_mode(devices: list[USBDevice], command_outputs: dict[str, str] | None = None) -> ConnectionMode:
    outputs = command_outputs or {}
    if outputs.get("rkdeveloptool", "").lower().find("maskrom") >= 0:
        return ConnectionMode.ROCKCHIP_MASKROM
    if outputs.get("rkdeveloptool", "").lower().find("loader") >= 0:
        return ConnectionMode.ROCKCHIP_LOADER
    if outputs.get("fastboot"):
        return ConnectionMode.FASTBOOT
    if outputs.get("adb"):
        return ConnectionMode.ADB
    if any(device.vid == ROCKCHIP_VID for device in devices):
        return ConnectionMode.USB
    return ConnectionMode.NONE if not devices else ConnectionMode.UNKNOWN

