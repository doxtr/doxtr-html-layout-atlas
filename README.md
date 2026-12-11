# doxtr-html-layout-atlas

Atlas Sphinx HTML layout (`doxtr_atlas` / `doxtr_html_layout_atlas` / `atlas`), inheriting `doxtr_core` with a neutral `doxtr-theme-core` palette by default:

- **Neutral Editorial Design**: Inherits `--dd-*` color and typography tokens from `doxtr-theme-core` (neutral Core palette by default) or any loaded color theme such as `doxtr-theme-aubergine` or `doxtr-theme-solarized`.
- **Editorial Reading & Navigation**: Sticky header with global navigation & instant search launcher, viewport-synced left section tree with configurable expansion (`current`, `current_subtree`, `all`), crisp readable prose measure, and right section scrollspy outline.
- **Responsive Diagrams & Zoomable Lightbox**: Wide images and SVG/PlantUML diagrams automatically scale down to fit the middle article column without overlapping sidebars, and clicking any diagram opens a full-screen fit-to-viewport lightbox with zoom in (`+`), zoom out (`-`), reset (`0`), and pan controls (opt out per image with `.no-lightbox` or `data-no-lightbox`).
- **Smart Full-Text Search**: Build-time positional inverted index (`_static/doxtr-search-index.json`) with German/diacritic & orthography folding (`konig` / `koenig` -> `könig`, `strasse` -> `Straße`, `cafe` -> `café`) and proximity/boolean query syntax (`NEAR/n`, `BEFORE/n`, `AFTER/n`, `AND`, `OR`, `NOT`, `-term`, `"exact phrase"`, `*`/`?` wildcards, `title:`/`heading:`/`section:` field prefixes, parentheses).

## Installation

```bash
pip install doxtr-html-layout-atlas
```

## Quick Start (Zero-Extension Auto-Loading)

No entry in `extensions` is needed for HTML builds — simply set `html_theme`:

```python
# conf.py
html_theme = "doxtr_atlas"  # aliases: "doxtr_html_layout_atlas", "atlas"
```

When you also want unified multi-format styling with a color theme for HTML, PDF, and EPUB together, use the brand theme in `extensions` instead:

```python
# conf.py
extensions = ["doxtr_theme_aubergine"]  # defaults HTML, PDF, and EPUB to the Atlas layout
```

## Left Sidebar Sync & Tree Expansion Options

The left navigation sidebar stays synchronized with the middle viewport when scrolling through subsections or navigating via the footer `Previous` / `Next` links, automatically highlighting the active entry and scrolling it into view inside the sidebar. You can control how much of the part/chapter tree stays expanded using `html_theme_options["navigation_expand"]` (or top-level `doxtr_navigation_expand`):

- `"current"` *(default)*: Compacts other parts and sibling chapters, expanding only the active ancestor path and current chapter/section branch as you read or scroll.
- `"current_subtree"`: Compacts other parts and sibling chapters, while expanding everything beneath the currently selected part/chapter (`alias: "subtree"`).
- `"all"`: Keeps the full part/chapter tree expanded up to `navigation_depth` (`aliases: "full"`, `"expanded"`).

```python
# conf.py
html_theme = "doxtr_atlas"
html_theme_options = {
    "navigation_expand": "current_subtree",  # "current" (default) | "current_subtree" | "all"
    "navigation_layout": "split",            # "tree" (default) | "split" (chapters left, sections right)
}
# Or as top-level conf.py flags:
# doxtr_navigation_expand = "all"
# doxtr_navigation_layout = "split"
```

When `"navigation_layout": "split"` (or `doxtr_navigation_layout = "split"`) is configured, the left sidebar shows only top-level chapters/parts while the right sidebar renders the grouped child pages and sections of the active chapter/part.

## Mixing & Matching Layouts per Format

You can pair Atlas HTML with any PDF or EPUB layout — for instance `doxtr-pdf-layout-core` for minimalist PDFs while keeping Atlas for HTML:

```python
extensions = ["doxtr_pdf_layout_core"]
html_theme = "doxtr_atlas"
```

Or use a third-party HTML theme (`pydata_sphinx_theme`) together with Atlas PDF:

```python
extensions = ["doxtr_pdf_layout_atlas"]
html_theme = "pydata_sphinx_theme"
```

## Sharing One Color Theme Across Different Layouts

To render different layouts across HTML and PDF while sharing a single color palette, set `doxtr_semantic_palette` (or load a shared brand extension such as `doxtr_theme_aubergine`):

```python
# Shared Aubergine colors: Core HTML layout + Atlas PDF layout
extensions = ["doxtr_theme_aubergine"]
html_theme = "doxtr_core"
```

Or drive Atlas HTML (`doxtr_atlas`) and Core PDF (`doxtr_pdf_layout_core`) from one custom `doxtr_semantic_palette`:

```python
extensions = ["doxtr_pdf_layout_core"]
html_theme = "doxtr_atlas"
doxtr_semantic_palette = {
    "primary": "#1E3A8A",
    "secondary": "#0F766E",
    "accent": "#EA580C",
    "dark": {"primary": "#93C5FD", "page": "#0F172A"},
}
```

## Preview

Rendered from [doxamples](https://github.com/doxtr/doxamples) using the default `doxtr-theme-core` palette.

| Light Mode | Dark Mode |
| --- | --- |
| ![Atlas HTML Light](previews/doxamples-html-atlas-light.png) | ![Atlas HTML Dark](previews/doxamples-html-atlas-dark.png) |

