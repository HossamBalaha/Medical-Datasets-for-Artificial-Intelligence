"""Sphinx configuration for the Medical AI Datasets documentation.

The pages are plain Markdown parsed by MyST and rendered with the Furo theme. See docs/requirements.txt for the pinned toolchain and .readthedocs.yaml for how ReadTheDocs invokes this build.
"""

# -- Project information -----------------------------------------------------

project = "Medical AI Datasets"
author = "Hossam Magdy Balaha"
copyright = "© Hossam Magdy Balaha — CC-BY-NC-4.0"

# The version is NOT typed by hand — it is read from the repository's single
# source of truth (CITATION.cff, the same file the release tag gate verifies
# against). ReadTheDocs builds the docs from the pushed branch/tag, so a
# release build automatically shows that release's version here; a stale
# hand-typed number can never drift from the shipped release again.
import re
from pathlib import Path

try:
    citationText = (Path(__file__).resolve().parent.parent / "CITATION.cff").read_text(encoding="utf-8")
    versionMatch = re.search(r"^version:\s*\"?([0-9]+\.[0-9]+\.[0-9]+)\"?", citationText, re.MULTILINE)
    packageVersion = versionMatch.group(1) if versionMatch else ""
except Exception:
    packageVersion = ""

# The short X.Y version and the full version, including alpha/beta/rc tags.
version = packageVersion or "1.0.0"
release = packageVersion or "1.0.0"

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_parser",
    # Render ```mermaid fenced blocks as DIAGRAMS instead of static code.
    # MyST maps a fence whose info string names a directive to that
    # directive; sphinxcontrib-mermaid provides the {mermaid} directive.
    # Without this extension (and its pin in requirements.txt) a docs page
    # full of fenced diagrams renders as gray code blocks — the fences
    # stay, the diagrams vanish, and nothing fails the build.
    "sphinxcontrib.mermaid",
]

# The MyST fence mapping that turns ```mermaid blocks into rendered
# diagrams — pair it with the extension above and the requirements pin.
myst_fence_as_directive = ["mermaid"]

# -- MyST (Markdown) options -------------------------------------------------

# Anchor links for the first three heading levels.
myst_heading_anchors = 3

# The substitution extension lets every page reference the version read
# from CITATION.cff above as {{ catalogVersion }}.
myst_enable_extensions = ["substitution"]

# The version surfaced to every page as {{ catalogVersion }}.
# Single source of truth: CITATION.cff — the same file `release` above reads.
myst_substitutions = {
    "catalogVersion": packageVersion or "1.0.0",
}

# -- Options for HTML output -------------------------------------------------

html_theme = "furo"
html_title = "Medical AI Datasets"

# Canonical URL of the published docs (ReadTheDocs).
html_baseurl = "https://medical-datasets-for-artificial-intelligence.readthedocs.io/"

# The catalog's own icon assets: the browser tab favicon and the sidebar logo
# from the same generated suite the site ships.
html_favicon = "_static/favicon-32x32.png"
html_logo = "_static/logo-192.png"

# Custom static files (the product-palette stylesheet lives in docs/_static).
html_static_path = ["_static"]
html_css_files = ["extra.css"]

# Furo's view/edit-on-GitHub buttons for every page.
html_theme_options = {
    "source_repository": "https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence",
    "source_branch": "main",
    "source_directory": "docs/",
    "top_of_page_buttons": ["view", "edit"],
}
