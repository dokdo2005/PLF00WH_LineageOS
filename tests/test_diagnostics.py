import json
from pathlib import Path

import pytest

from plf00wh_diag.adapters import (
    adb_tool_metadata, diff_usb_devices, enumerate_macos_system_profiler, identify_firmware_profile, infer_mode, parse_adb_observation,
    parse_ioreg_usb, parse_macos_system_profiler, parse_sw_vers, parse_usb_fixture,
)
from plf00wh_diag.cli import build_report, main
from plf00wh_diag.model import ConnectionMode, FirmwareProfile, ModelStatus
from plf00wh_diag.runner import UnsafeCommand, validate_command


def test_usb_fixtures_and_modes():
    assert infer_mode([]) == ConnectionMode.NONE
    loader = parse_usb_fixture(["2207:330c|Rockchip|Loader|secret|usb"])
    assert infer_mode(loader) == ConnectionMode.USB
    assert parse_usb_fixture(["1234:5678|Generic|USB|x"])[0].vid == "1234"
    assert infer_mode(parse_usb_fixture(["2207:330c|Rockchip|MaskROM|x|rockusb"]), {"rkdeveloptool": "Mode=Maskrom"}) == ConnectionMode.ROCKCHIP_MASKROM
    assert infer_mode([], {"adb": "device"}) == ConnectionMode.ADB
    assert infer_mode([], {"fastboot": "serial fastboot"}) == ConnectionMode.FASTBOOT


def test_multiple_devices_are_not_selected_and_serial_is_masked(tmp_path: Path):
    fixture = tmp_path / "usb.txt"
    fixture.write_text("2207:330c|Rockchip|Loader|serial-a|usb\n1234:5678|Other|Keyboard|serial-b|hid\n")
    report = build_report(fixture)
    assert report.model_identification_status == ModelStatus.ROCKCHIP_DETECTED.value
    assert all(device["serial"] == "<redacted>" for device in report.usb_devices)


def test_allowlist_blocks_writes_and_shell_injection():
    assert validate_command(("rkdeveloptool", "ld"))
    for command in (("rkdeveloptool", "db", "loader.bin"), ("rkdeveloptool", "wl", "0", "x"), ("adb", "shell", "reboot"), ("adb", "devices;", "x")):
        with pytest.raises(UnsafeCommand):
            validate_command(command)
    assert validate_command(("system_profiler", "SPUSBDataType", "-json"))
    with pytest.raises(UnsafeCommand):
        validate_command(("system_profiler", "SPUSBDataType"))


def test_macos_json_tree_and_invalid_json():
    payload = Path("fixtures/macos/system_profiler_usb.json").read_text(encoding="utf-8")
    devices, errors = parse_macos_system_profiler(payload)
    assert not errors and devices[0].vid == "2207"
    assert devices[0].location == "0x00120000"
    assert devices[0].serial == "private-serial"
    assert parse_macos_system_profiler("not-json")[1]


def test_ioreg_fallback_and_usb_id_normalization():
    payload = Path("fixtures/macos/ioreg_toss_front.txt").read_text(encoding="utf-8")
    devices = parse_ioreg_usb(payload)
    assert len(devices) == 1
    assert devices[0].vid == "2207" and devices[0].pid == "0006"
    assert devices[0].manufacturer == "SUNMI"
    assert devices[0].product == "TOSS_Front"
    assert devices[0].link_speed_mbps == 480


def test_empty_system_profiler_uses_ioreg_fallback():
    class FakeResult:
        returncode = 0
        timed_out = False
        stderr = ""
        def __init__(self, stdout):
            self.stdout = stdout

    class FakeRunner:
        def run(self, argv):
            if argv[0] == "system_profiler":
                return FakeResult('{"SPUSBDataType": []}')
            if argv[0] == "ioreg":
                return FakeResult(Path("fixtures/macos/ioreg_toss_front.txt").read_text())
            if argv[0] == "sw_vers":
                return FakeResult("ProductName: macOS\nProductVersion: 27.2.1\nBuildVersion: 26B131\n")
            return FakeResult("arm64\n")

    devices, errors, metadata = enumerate_macos_system_profiler(FakeRunner())
    assert not errors and devices[0].product == "TOSS_Front"
    assert metadata["macos_product_version"] == "27.2.1"
    assert metadata["macos_build_version"] == "26B131"


def test_adb_states_and_closed_services_are_separate():
    unauthorized = parse_adb_observation("List of devices attached\nSERIAL\tunauthorized\n")
    assert unauthorized["transport"] == "connected"
    assert unauthorized["authentication"] == "unauthorized"
    assert unauthorized["devices"][0]["serial"] == "<redacted>"
    observed = parse_adb_observation(
        "List of devices attached\nSERIAL\tdevice\n",
        "error: closed", "connect failed: closed", "abb, fixed_shell"
    )
    assert observed["authentication"] == "authenticated"
    assert observed["shell_service"] == "closed"
    assert observed["sync_service"] == "closed"
    assert observed["features"] == ["abb, fixed_shell"]


def test_sw_vers_keeps_product_and_build_versions_distinct():
    assert parse_sw_vers("ProductName: macOS\nProductVersion: 27.2.1\nBuildVersion: 26B131\n") == {
        "macos_product_name": "macOS", "macos_product_version": "27.2.1", "macos_build_version": "26B131"
    }


def test_adb_metadata_records_host_binary_without_device_access(monkeypatch):
    from plf00wh_diag.runner import CommandResult
    monkeypatch.setattr("shutil.which", lambda name: "/opt/adb" if name == "adb" else None)
    class FakeRunner:
        def run(self, argv):
            assert argv == ("adb", "version")
            return CommandResult(argv, 0, "Android Debug Bridge version 36.0.0\n", "")
    metadata = adb_tool_metadata(FakeRunner())
    assert metadata["path"] == "/opt/adb"
    assert metadata["version"] == "Android Debug Bridge version 36.0.0"


def test_ab767_requires_kernel_and_firmware_number_not_usb_identity():
    assert identify_firmware_profile("4.19.193-ab767", 767) == FirmwareProfile.AB767
    assert identify_firmware_profile("4.19.193-ab767", 673) == FirmwareProfile.UNKNOWN
    assert identify_firmware_profile(None, 767) == FirmwareProfile.UNKNOWN


def test_cli_report_can_record_synthetic_ab767_inference(tmp_path: Path):
    fixture = tmp_path / "usb.txt"
    fixture.write_text("")
    report = build_report(fixture, "4.19.193-ab767", "767")
    assert report.firmware_profile == FirmwareProfile.AB767.value
    assert any(item.get("status") == "Inferred" for item in report.evidence)


def test_usb_baseline_diff_ignores_serial_identity():
    before = parse_usb_fixture(["2207:330c|Rockchip|Loader|old|usb"])
    after = parse_usb_fixture(["2207:330c|Rockchip|Loader|new|usb", "1234:5678|Other|Keyboard|x|hid"])
    diff = diff_usb_devices(before, after)
    assert len(diff["added"]) == 1 and not diff["removed"]


def test_reports_share_diagnostic_id(tmp_path: Path, capsys):
    fixture = tmp_path / "usb.txt"
    fixture.write_text("")
    assert main(["report", "--fixture", str(fixture), "--out", str(tmp_path / "out")]) == 0
    printed = capsys.readouterr().out.strip()
    stem = Path(printed).name
    data = json.loads((tmp_path / "out" / f"{stem}.json").read_text())
    text = (tmp_path / "out" / f"{stem}.txt").read_text()
    assert data["diagnostic_id"] == stem
    assert stem in text


def test_timeout_result_is_safe(monkeypatch):
    from plf00wh_diag.runner import CommandRunner
    monkeypatch.setattr("subprocess.run", lambda *a, **k: (_ for _ in ()).throw(__import__("subprocess").TimeoutExpired(a[0], 1)))
    result = CommandRunner().run(("adb", "devices"))
    assert result.timed_out is True

