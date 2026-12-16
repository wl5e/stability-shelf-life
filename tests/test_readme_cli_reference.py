"""The README contains a complete CLI reference for both subcommands."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


Q1E_FLAGS = [
    "--input",
    "--limit",
    "--shelf-life",
    "--release-limit",
    "--json",
    "--plot",
    "--bootstrap",
    "--pool-batches",
    "--out",
    "--html",
    "--table",
]

ARRHENIUS_FLAGS = [
    "--input",
    "--storage-temp",
    "--limit",
    "--temperatures",
    "--initial-potency",
    "--json",
    "--out",
    "--html",
]


def test_readme_documents_every_q1e_flag():
    text = README.read_text(encoding="utf-8")
    for flag in Q1E_FLAGS:
        assert flag in text, f"README is missing q1e flag {flag}"


def test_readme_documents_every_arrhenius_flag():
    text = README.read_text(encoding="utf-8")
    for flag in ARRHENIUS_FLAGS:
        assert flag in text, f"README is missing arrhenius flag {flag}"


def test_readme_has_q1e_input_example():
    assert "q1e --input" in README.read_text(encoding="utf-8")
