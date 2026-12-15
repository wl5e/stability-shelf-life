"""Tests for the citation metadata file (CITATION.cff)."""

import re
from pathlib import Path

from stability_shelf_life import __version__

CITATION_PATH = Path(__file__).resolve().parents[1] / "CITATION.cff"


def _parse_with_yaml(text):
    """Return parsed CFF data via PyYAML, or None if PyYAML is unavailable."""
    try:
        import yaml  # type: ignore
    except ImportError:
        return None
    return yaml.safe_load(text)


def test_citation_cff_names_author_and_version():
    assert CITATION_PATH.is_file(), "CITATION.cff must exist at repo root"
    text = CITATION_PATH.read_text(encoding="utf-8")
    data = _parse_with_yaml(text)
    if data is None:
        # Stdlib-only fallback: validate the required scalar fields directly.
        assert re.search(
            r"^cff-version:\s*\"?1\.2\.0\"?\s*$", text, re.MULTILINE
        )
        assert re.search(
            r"^title:\s*\"?stability-shelf-life\"?\s*$", text, re.MULTILINE
        )
        assert re.search(
            rf"^version:\s*\"?{re.escape(__version__)}\"?\s*$",
            text,
            re.MULTILINE,
        )
        assert "family-names: Gorgerat" in text
        return
    assert data["cff-version"] == "1.2.0"
    assert data["title"].lower() == "stability-shelf-life"
    assert str(data["version"]) == __version__
