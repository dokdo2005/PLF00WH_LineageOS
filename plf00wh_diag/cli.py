from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path

from . import __version__
from .adapters import adb_tool_metadata, available_tools, diff_usb_devices, enumerate_linux_sysfs, enumerate_macos_system_profiler, identify_firmware_profile, infer_mode, parse_usb_fixture
from .compatibility import CompatibilityInputError, analyze as analyze_compatibility, load_input, text_report
from .model import ConnectionMode, DiagnosticReport, FirmwareProfile, ModelStatus, USBDevice
from .runner import CommandRunner


def build_report(fixture: Path | None = None, kernel: str | None = None, firmware_number: str | None = None) -> DiagnosticReport:
    report = DiagnosticReport(tool_version=__version__)
    errors: list[str] = []
    runner = CommandRunner()
    if fixture:
        devices = parse_usb_fixture(fixture.read_text(encoding="utf-8").splitlines())
    elif platform.system() == "Darwin":
        devices, errors, metadata = enumerate_macos_system_profiler(runner)
        report.hardware_information.update(metadata)
    else:
        devices = enumerate_linux_sysfs()
    report.usb_devices = [device.masked() for device in devices]
    report.errors.extend(errors)
    report.connection_mode = infer_mode(devices).value
    if any(device.vid == "2207" for device in devices):
        report.model_identification_status = ModelStatus.ROCKCHIP_DETECTED.value
        report.warnings.append("Rockchip VID/PID does not verify PLF00WH.")
    if not devices:
        report.connection_mode = ConnectionMode.NONE.value
    report.external_tool_versions = {name: ("available" if present else "missing") for name, present in available_tools().items()}
    report.external_tool_versions["adb_metadata"] = adb_tool_metadata(runner)
    report.executed_commands = [result.summary() for result in runner.history]
    if kernel is not None or firmware_number is not None:
        profile = identify_firmware_profile(kernel, firmware_number)
        report.firmware_profile = profile.value
        report.evidence.append({
            "status": "Inferred" if profile != FirmwareProfile.UNKNOWN else "Unknown",
            "source": "automatic kernel + firmware number rule",
            "kernel": kernel,
            "firmware_number": firmware_number,
            "firmware_profile": profile.value,
        })
    report.evidence.append({"status": "Unknown", "fact": "No PLF00WH model verification was attempted."})
    return report


def main(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    if raw_argv and raw_argv[0] == "compatibility":
        return compatibility_main(raw_argv[1:])
    parser = argparse.ArgumentParser(prog="plf00wh-diag")
    parser.add_argument("command", choices=("doctor", "scan", "identify", "inspect", "report"))
    parser.add_argument("--fixture", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--save-baseline", type=Path)
    parser.add_argument("--kernel")
    parser.add_argument("--firmware-number")
    args = parser.parse_args(argv)
    report = build_report(args.fixture, args.kernel, args.firmware_number)
    if args.baseline and args.baseline.is_file():
        baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
        before = [USBDevice(**device) for device in baseline.get("usb_devices", [])]
        after = [USBDevice(**device) for device in report.usb_devices]
        report.evidence.append({"status": "Confirmed", "usb_diff": diff_usb_devices(before, after)})
    if args.save_baseline:
        args.save_baseline.write_text(report.to_json(), encoding="utf-8")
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


def compatibility_main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="plf00wh-diag compatibility")
    parser.add_argument("command", choices=("validate", "analyze", "matrix", "report"))
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--kind", choices=("json", "properties", "kernel-config", "vintf-manifest", "vintf-matrix"))
    parser.add_argument("--model", default="PLF00WH")
    parser.add_argument("--profile", default="PLF00WH_AB767")
    parser.add_argument("--format", choices=("json", "text"), default="json")
    args = parser.parse_args(argv)
    try:
        document = load_input(args.input, args.kind, args.model, args.profile)
        result = analyze_compatibility(document)
    except (CompatibilityInputError, OSError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    if args.command == "validate":
        print(json.dumps({"valid": True, "schema_version": document["schema_version"], "synthetic": document.get("synthetic", False)}, ensure_ascii=False, sort_keys=True))
    elif args.command == "matrix":
        print(json.dumps(result["gsi_matrix"], ensure_ascii=False, indent=2, sort_keys=True))
    elif args.command == "report" and args.format == "text":
        print(text_report(result), end="")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

