import json
from pathlib import Path

import pytest

from plf00wh_diag.compatibility import CompatibilityInputError, analyze, load_input


ROOT = Path(__file__).parents[1]
FIXTURES = ROOT / "fixtures" / "compatibility"


def result(name):
    return analyze(load_input(FIXTURES / name))


def test_public_api_arm64_and_process_bitness_are_separate():
    api = result("android_api_arm64.json")["android_api_analysis"]
    assert api["abi"]["supported_64_bit"]["value"] == ["arm64-v8a"]
    assert api["abi"]["process_is64_bit"]["value"] is True


def test_public_api_32bit_only_and_64bit_os_32bit_process():
    only32 = result("android_api_32bit_only.json")["android_api_analysis"]["abi"]
    mixed = result("android_api_64bit_os_32bit_process.json")["android_api_analysis"]["abi"]
    assert only32["supported_64_bit"]["value"] == []
    assert only32["process_is64_bit"]["value"] is False
    assert mixed["supported_64_bit"]["value"] == ["arm64-v8a"]
    assert mixed["process_is64_bit"]["value"] is False


def test_public_api_graphics_display_memory_and_features():
    graphics = result("android_api_graphics_display.json")["android_api_analysis"]
    assert graphics["graphics_display"]["android.display.width_px"]["value"] == 1080
    assert graphics["graphics_display"]["android.graphics.gl.renderer"]["value"] == "synthetic renderer"
    low_ram = result("android_api_low_ram_features.json")["android_api_analysis"]
    assert low_ram["memory_storage"]["low_ram_device"]["value"] is False
    assert low_ram["framework_features"]["wifi"]["declaration_only"] is True


def test_unknown_and_unsupported_api_remain_explicit():
    api = result("android_api_unknown.json")["android_api_analysis"]
    assert api["unsupported_api_fields"] == ["android.api.minimum_level"]
    assert api["abi"]["supported_abis"]["status"] == "Unknown"


def test_public_api_privacy_and_wrong_profile_are_rejected():
    with pytest.raises(CompatibilityInputError, match="privacy-sensitive"):
        load_input(FIXTURES / "android_api_privacy_sensitive.json")
    wrong = json.loads((FIXTURES / "plf02wh_rejected.json").read_text())
    wrong["export_kind"] = "android_public_api"
    with pytest.raises(CompatibilityInputError):
        analyze(wrong)
