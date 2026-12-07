"""Tests for Atlas search trigger, social dropdown, theme shortcut, and XLink hint."""

from __future__ import annotations

from pathlib import Path
import re

import pytest
from sphinx.application import Sphinx


def test_atlas_renders_search_shortcut_social_dropdown_and_theme_shortcut(
    tmp_path: Path,
) -> None:
    pytest.importorskip("doxtr_html_layout_core.social")

    src = tmp_path / "src"
    out = tmp_path / "out"
    dt = tmp_path / "dt"
    src.mkdir()
    (src / "conf.py").write_text(
        "\n".join(
            [
                'project = "AtlasUXDemo"',
                'extensions = ["doxtr_html_layout_atlas"]',
                'html_theme = "doxtr_atlas"',
                "html_theme_options = {",
                '    "repo_url": "https://github.com/doxtr/dox",',
                "}",
            ]
        ),
        encoding="utf-8",
    )
    (src / "index.rst").write_text("Demo\n====\n\nContent.\n", encoding="utf-8")

    Sphinx(str(src), str(src), str(out), str(dt), buildername="html").build()
    html = (out / "index.html").read_text(encoding="utf-8")

    assert "data-doxtr-open-search" in html
    assert 'data-doxtr-search-shortcut="/"' in html

    assert "data-doxtr-theme-toggle" in html
    assert 'data-doxtr-theme-shortcut="t"' in html

    assert 'class="doxtr-header-link"' not in html
    assert "data-doxtr-social-menu" in html
    labels = re.findall(r'<span class="doxtr-social-item-label">([^<]+)</span>', html)
    assert labels == ["GitHub"]


def test_atlas_search_modal_shows_xlink_hint_when_enabled(tmp_path: Path) -> None:
    src = tmp_path / "src"
    out = tmp_path / "out"
    dt = tmp_path / "dt"
    src.mkdir()
    (src / "conf.py").write_text(
        "\n".join(
            [
                'project = "AtlasXlinkHint"',
                'extensions = ["doxtr_html_layout_atlas"]',
                'html_theme = "doxtr_atlas"',
                'html_context = {"doxtr_xlink_global_search": True}',
            ]
        ),
        encoding="utf-8",
    )
    (src / "index.rst").write_text("Demo\n====\n\nContent.\n", encoding="utf-8")

    Sphinx(str(src), str(src), str(out), str(dt), buildername="html").build()
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "data-doxtr-open-xlink-search" in html
    assert "XLink bookmarks" in html


def test_atlas_contains_no_devonthink_references() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    for rel in ("README.md", "tests/test_search.mjs", "doxtr_html_layout_atlas/static/doxtr-search.js"):
        txt = (repo_root / rel).read_text(encoding="utf-8").lower()
        assert "devonthink" not in txt, f"Found 'devonthink' in {rel}"
