import json
from pathlib import Path

import pytest

from plf00wh_diag.adapters import diff_usb_devices, infer_mode, parse_macos_system_profiler, parse_usb_fixture
from plf00wh_diag.cli import build_report, main
from plf00wh_diag.model import ConnectionMode, ModelStatus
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

