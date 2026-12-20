import json
from pathlib import Path

import pytest

from plf00wh_diag.compatibility import (
    CompatibilityInputError, analyze, load_input, parse_properties, parse_vintf_xml,
    validate_document,
)
from plf00wh_diag.cli import main


ROOT = Path(__file__).parents[1]
FIXTURES = ROOT / "fixtures" / "compatibility"


def test_ab767_missing_metadata_stays_unknown_and_recovery_blocks():
    result = analyze(load_input(FIXTURES / "ab767_evidence.json"))
    assert result["synthetic_input"] is True
    assert result["installation_readiness"] == "Blocked"
    assert all(item["compatibility"] == "Blocked" for item in result["gsi_matrix"])
    assert result["abi_analysis"]["userspace_abi"]["value"] is None


def test_properties_abi_distinguishes_32_and_64_bit_userspace():
    result = analyze(parse_properties((FIXTURES / "android_properties.prop").read_text()))
    assert result["abi_analysis"]["supports_32_bit_userspace"] is True
    assert result["abi_analysis"]["supports_64_bit_userspace"] is True
    assert result["treble_vndk_vintf_analysis"]["treble_enabled"]["value"] is True


def test_vintf_valid_and_unsafe_xml():
    result = analyze(parse_vintf_xml((FIXTURES / "vintf_valid.xml").read_text()))
    assert result["treble_vndk_vintf_analysis"]["vintf_version"]["value"] == "1.0"
    with pytest.raises(CompatibilityInputError):
        parse_vintf_xml((FIXTURES / "vintf_unsafe.xml").read_text())


def test_metadata_json_partition_and_avb_are_offline_only():
    from plf00wh_diag.compatibility import parse_metadata_json
    result = analyze(parse_metadata_json((FIXTURES / "partitions.json").read_text(), "partition"))
    assert result["partition_analysis"]["evidence"]["partition.system"]["value"]["size_bytes"] == 1073741824
    assert result["partition_analysis"]["candidate_size_comparison"] == {"system": "fits", "vendor": "too_large"}
    avb = analyze(parse_metadata_json((FIXTURES / "avb.json").read_text(), "avb"))
    assert avb["avb_boot_analysis"]["evidence"]["avb.metadata"]["value"] is True


def test_schema_model_profile_size_and_privacy_rejection(tmp_path: Path):
    wrong = json.loads((FIXTURES / "plf02wh_rejected.json").read_text())
    assert any("not PLF00WH" in error for error in validate_document(wrong))
    with pytest.raises(CompatibilityInputError):
        load_input(FIXTURES / "invalid_schema.json")
    private = parse_properties("serial=secret\nmac_address=aa:bb:cc:dd:ee:ff\n")
    assert private["evidence"][0]["value"] == "<redacted>"
    assert private["evidence"][1]["value"] == "<redacted>"
    oversized = tmp_path / "big.json"
    oversized.write_text("x" * (1024 * 1024 + 1))
    with pytest.raises(CompatibilityInputError):
        load_input(oversized)


def test_cli_compatibility_does_not_run_external_commands(capsys):
    assert main(["compatibility", "report", "--input", str(FIXTURES / "ab767_evidence.json"), "--format", "text"]) == 0
    output = capsys.readouterr().out
    assert "Installation readiness: Blocked" in output
    assert "external" not in output.lower()
