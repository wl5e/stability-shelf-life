"""Tests that the README documents end-to-end CLI examples with real output."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_OUTPUT_MARKERS = (
    "ICH Q1E stability analysis",
    "Arrhenius stability extrapolation",
)


def _command_output_pairs():
    """Return (command_line, output_block) pairs documented in the README."""
    lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    pairs = []
    for index, line in enumerate(lines):
        if not line.startswith("python main.py"):
            continue
        cursor = index + 1
        while cursor < len(lines) and not lines[cursor].strip().startswith("```"):
            cursor += 1
        if cursor >= len(lines):
            continue
        cursor += 1
        while cursor < len(lines) and lines[cursor].strip() == "":
            cursor += 1
        if cursor >= len(lines) or not lines[cursor].strip().startswith("```"):
            continue
        cursor += 1
        block = []
        while cursor < len(lines) and not lines[cursor].strip().startswith("```"):
            block.append(lines[cursor])
            cursor += 1
        body = "\n".join(block)
        if any(marker in body for marker in _OUTPUT_MARKERS):
            pairs.append((line, body))
    return pairs


def test_readme_has_at_least_3_commands():
    lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    commands = [line for line in lines if line.startswith("python main.py")]
    assert len(commands) >= 3


def test_readme_has_at_least_3_commands_with_output():
    assert len(_command_output_pairs()) >= 3
