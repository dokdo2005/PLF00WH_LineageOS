from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .adapters import available_tools, enumerate_linux_sysfs, infer_mode, parse_usb_fixture
from .model import ConnectionMode, DiagnosticReport, ModelStatus, USBDevice
from .runner import CommandRunner, UnsafeCommand


def build_report(fixture: Path | None = None) -> DiagnosticReport:
    report = DiagnosticReport(tool_version=__version__)
    devices = parse_usb_fixture(fixture.read_text().splitlines()) if fixture else enumerate_linux_sysfs()
    report.usb_devices = [device.masked() for device in devices]
    report.connection_mode = infer_mode(devices).value
    if any(device.vid == "2207" for device in devices):
        report.model_identification_status = ModelStatus.ROCKCHIP_DETECTED.value
        report.warnings.append("Rockchip VID/PID does not verify PLF00WH.")
    if not devices:
        report.connection_mode = ConnectionMode.NONE.value
    report.external_tool_versions = {name: ("available" if present else "missing") for name, present in available_tools().items()}
    report.evidence.append({"status": "Unknown", "fact": "No PLF00WH model verification was attempted."})
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="plf00wh-diag")
    parser.add_argument("command", choices=("doctor", "scan", "identify", "inspect", "report"))
    parser.add_argument("--fixture", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    report = build_report(args.fixture)
    if args.command == "doctor":
        print(json.dumps({"tool_version": __version__, "external_tools": available_tools()}, indent=2))
        return 0
    if args.command in {"scan", "identify", "inspect"}:
        print(report.to_json())
        return 0
    if args.command == "report":
        out = args.out or Path("diagnostics")
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{report.diagnostic_id}.json").write_text(report.to_json())
        (out / f"{report.diagnostic_id}.txt").write_text(report.to_text())
        print(out / report.diagnostic_id)
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

