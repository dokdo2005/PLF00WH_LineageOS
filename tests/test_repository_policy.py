from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_required_phase_documents_exist():
    required = [
        "README.md", "AGENTS.md", "ROADMAP.md", ".gitignore",
        "docs/research/01-reference-analysis.md",
        "docs/hardware/01-plf00wh-overview.md",
        "docs/hardware/02-usb-and-boot-modes.md",
        "docs/firmware/01-stock-firmware-analysis.md",
        "docs/firmware/02-backup-recovery-strategy.md",
        "docs/research/02-lineageos-feasibility.md",
        "docs/research/03-risk-assessment.md",
        "docs/research/04-phase1-report.md",
    ]
    assert all((ROOT / path).is_file() for path in required)


def test_documents_use_evidence_labels():
    documents = list((ROOT / "docs").rglob("*.md"))
    content = "\n".join(path.read_text(encoding="utf-8") for path in documents)
    for label in ("Confirmed", "Reported", "Inferred", "Unknown"):
        assert label in content

