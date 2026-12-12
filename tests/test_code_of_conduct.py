"""Tests for the project CODE_OF_CONDUCT.md."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONDUCT = ROOT / "CODE_OF_CONDUCT.md"


def test_code_of_conduct_exists():
    assert CONDUCT.is_file()


def test_code_of_conduct_names_reporting_contact():
    content = CONDUCT.read_text(encoding="utf-8")
    assert "Reporting" in content
    assert "conduct@stability-shelf-life.example" in content
    assert "Collins Amatu Gorgerat" in content
