"""Sphinx configuration for the Medical AI Datasets documentation.

The pages are plain Markdown parsed by MyST and rendered with the Furo theme. See docs/requirements.txt for the pinned toolchain and .readthedocs.yaml for how ReadTheDocs invokes this build.
"""

# -- Project information -----------------------------------------------------

project = "Medical AI Datasets"
author = "Hossam Magdy Balaha"
copyright = "© Hossam Magdy Balaha — CC-BY-NC-4.0"

# The documentation prints no version number anywhere: the project publishes one
# continuously maintained catalog, so the docs build carries neither a hand-typed
# nor a derived version string, and no page substitution exposes one.
version = ""
release = ""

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
