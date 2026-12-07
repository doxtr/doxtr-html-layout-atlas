"""Tests for Atlas search trigger, social dropdown, theme shortcut, and XLink hint."""

from __future__ import annotations

from pathlib import Path

from bs4 import BeautifulSoup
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
    soup = BeautifulSoup(html, "html.parser")

    search_btn = soup.select_one("[data-doxtr-open-search]")
    assert search_btn is not None
    assert search_btn["data-doxtr-search-shortcut"] == "/"

    theme_btn = soup.select_one("[data-doxtr-theme-toggle]")
    assert theme_btn is not None
    assert theme_btn["data-doxtr-theme-shortcut"] == "t"

    assert soup.select_one("a.doxtr-header-link") is None
    social_menu = soup.select_one("[data-doxtr-social-menu]")
    assert social_menu is not None
    labels = [
        el.get_text(strip=True)
        for el in social_menu.select(".doxtr-social-item-label")
    ]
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
