from __future__ import annotations

import os
import re
import shutil
from pathlib import Path
from typing import Iterable

from .model import ConnectionMode, USBDevice
from .runner import CommandRunner


ROCKCHIP_VID = "2207"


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
    return {name: shutil.which(name) is not None for name in ("adb", "fastboot", "rkdeveloptool", "powershell")}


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

