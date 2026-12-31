#!/usr/bin/env python3
"""Generate the standalone dataset detail pages from the Markdown sources.

Every Markdown file under "Dataset Sources/" is rendered into a self-contained HTML page under "Site/Datasets/" that shares the catalog's design system, theme registry, and accessibility bootstrap. The page bodies are produced by a focused Markdown renderer (headings, tables, lists, bold, links, code fences, bare-URL linkification); the page actions and the structured data come from the extracted catalog JSON so the generator, the catalog, and the dataset never disagree.

Usage:

    python scripts/BuildDatasetPages.py --source-root "Dataset Sources" --catalog "Site/Assets/Data/datasets.json" --output "Site/Datasets" --site-origin "https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence"

Exit codes: 0 pages written, 1 input failure, 2 output verification failure.
"""

import argparse
import base64
import hashlib
import os
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote


# The canonical site origin every generated link and metadata field uses.
DEFAULT_SITE_ORIGIN = "https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence"


class InlineScriptParser(HTMLParser):
  """Collect the exact text bodies of the plain attribute-less script blocks an HTML document carries."""

  def __init__(self):
    # Initialize the base parser without entity conversion so script bodies keep their exact bytes.
    super().__init__(convert_charrefs=False)
    # Prepare the collector for the script bodies.
    self.scriptBodies = []
    # Track the currently open plain script block and its text buffer.
    self.insidePlainScript = False
    self.currentBody = []

  def handle_starttag(self, tagName, attributes):
    # Open a plain script block only when the script tag carries no attributes.
    if (tagName == "script" and not attributes):
      self.insidePlainScript = True
      self.currentBody = []

  def handle_endtag(self, tagName):
    # Close the open plain script block and keep its exact body.
    if (tagName == "script" and self.insidePlainScript):
      self.scriptBodies.append("".join(self.currentBody))
      self.insidePlainScript = False
      self.currentBody = []

  def handle_data(self, data):
    # Buffer the raw text inside the open plain script block.
    if (self.insidePlainScript):
      self.currentBody.append(data)


def FindInlineScriptBodies(htmlText):
  """Return the exact text bodies of every plain inline script block an HTML document carries."""
  # Run the parser over the document once.
  parser = InlineScriptParser()
  parser.feed(htmlText)
  parser.close()
  # Return the collected bodies in document order.
  return parser.scriptBodies


def FormatAvailabilityDetail(note):
  # The record's note leads with the redundant "No longer available -" phrase,
  # which the banner's strong line replaces, so it is stripped here.
  import re as _re
  stripped = _re.sub(r"^no longer available\s*[\u2014-]\s*", "", str(note), flags=_re.IGNORECASE)
  remainder = (stripped or note).strip()
  return remainder[:1].upper() + remainder[1:]


def EscapeHtml(value):
  """Escape a raw string for safe HTML interpolation."""
  # Replace every HTML-significant character with its entity.
  return str(value if value is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;").replace("'", "&#39;")


def RenderInline(text):
  """Render the inline Markdown decorations (bold, links, code) inside one text run."""
  # Escape the raw text first so no source markup can inject HTML.
  escaped = EscapeHtml(text)
  # Render the inline code spans before the other decorations.
  escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
  # Render the bold spans, then the italic spans (single asterisks).
  escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
  escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
  # Render the Markdown links.
  escaped = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>', escaped)
  # Linkify the bare http(s) URLs that are not already inside an attribute.
  escaped = re.sub(r'(?<!href=")(?<!">)(https?://[^\s<]+)', r'<a href="\1" target="_blank" rel="noopener noreferrer">\1</a>', escaped)
  # Return the decorated run.
  return escaped


def ParseTableRows(lines, startIndex):
  """Parse a Markdown table starting at the given line, returning its rows and the next index."""
  # Prepare the row collector.
  rows = []
  index = startIndex
  # Consume the table while the lines carry the pipe structure.
  while (index < len(lines) and lines[index].lstrip().startswith("|")):
    # The separator row between the header and the body carries only dashes.
    if (re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[index])):
      index += 1
      continue
    # Split the row cells and strip their decorations.
    cells = [cell.strip() for cell in lines[index].strip().strip("|").split("|")]
    rows.append(cells)
    index += 1
  # Return the parsed rows and the index of the first line after the table.
  return rows, index


def RenderTableCell(cell):
  """Render one table cell, allowing the literal <br> separators to break."""
  return RenderInline(cell).replace("&lt;br&gt;", "<br>")


def RenderTable(rows):
  """Render parsed table rows as an HTML table with its bold first column as row headers."""
  # Guard against an empty table.
  if (not rows):
    return ""
  # The first row is the header row.
  headerCells = rows[0]
  # Compose the header.
  html = '<table class="meta-table"><thead><tr>' + "".join("<th scope=\"col\">" + RenderInline(cell) + "</th>" for cell in headerCells) + "</tr></thead><tbody>"
  # Compose the body rows with a bold label column rendered as row headers.
  for row in (rows[1:]):
    # The availability row renders as the page's warning banner instead of a table row.
    if (row and re.sub(r"[^\w/&\s-]", "", row[0]).strip() == "Availability"):
      continue
    # Pad short rows so the columns stay aligned.
    row = row + [""] * (len(headerCells) - len(row))
    html += "<tr>"
    for (cellIndex, cell) in enumerate(row):
      # The first column of the metadata tables carries the bold label.
      if (cellIndex == 0 and cell.startswith("**")):
        html += '<th scope="row">' + RenderTableCell(cell) + "</th>"
      else:
        html += "<td>" + RenderTableCell(cell) + "</td>"
    html += "</tr>"
  # Close the table.
  html += "</tbody></table>"
  # Return the rendered table inside the shared scroll wrapper, so a long source URL scrolls inside its row instead of stretching the page on a phone.
  return '<div class="table-scroll-wrap">' + html + "</div>"


def RenderMarkdownBody(pageText):
  """Render the full Markdown body of a dataset page into HTML sections."""
  # Split the page into its lines once.
  lines = pageText.split("\n")
  # Prepare the section collector and the current section buffer.
  sections = []
  currentTitle = None
  buffer = []
  # The study line and the title render above the sections.
  pageTitle = ""
  studyLine = ""

  def FlushSection():
    """Render the buffered block lines and close the current section."""
    # Reference the shared collectors through the closure.
    nonlocal currentTitle, buffer
    # Skip empty sections.
    if (currentTitle is None and not buffer):
      return
    # Render the buffered lines.
    bodyHtml = RenderBlocks(buffer)
    if (bodyHtml):
      sections.append((currentTitle, bodyHtml))
    # Reset the collectors.
    currentTitle = None
    buffer = []

  # Walk the lines and route each one to its renderer.
  index = 0
  while (index < len(lines)):
    line = lines[index]
    stripped = line.strip()
    # The page heading becomes the page title.
    if (stripped.startswith("### ")):
      FlushSection()
      pageTitle = stripped[4:].strip()
      index += 1
      continue
    # The study line renders as the lead paragraph.
    if (stripped.startswith("**Study**")):
      FlushSection()
      studyLine = RenderInline(stripped.replace("**Study**:", "").strip())
      index += 1
      continue
    # The legacy back-to-summary link is dropped: the generated header carries the link.
    if (stripped.startswith("[🔝 Back to Summary]")):
      index += 1
      continue
    # The section headings open a new section.
    if (stripped.startswith("#### ")):
      FlushSection()
      currentTitle = stripped[5:].strip()
      index += 1
      continue
    # Everything else buffers into the current section.
    buffer.append(line)
    index += 1
  # Flush the trailing section.
  FlushSection()
  # Return the page title, the study line, and the rendered sections.
  return pageTitle, studyLine, sections


def IsBlockStart(line):
  """Tell whether a line opens a new block, or merely continues the previous one."""
  stripped = line.strip()
  if (not stripped):
    return True
  if (stripped.startswith(("```", "|", "#", ">", "![", "[", "**"))):
    return True
  if (re.match(r"^[-*]\s+", stripped) or re.match(r"^\d+\.\s+", stripped) or re.match(r"^-{3,}$", stripped)):
    return True
  return False


def RenderBlocks(blockLines):
  """Render a run of block-level Markdown lines into HTML."""
  # Prepare the output collector.
  html = []
  # Track the open list state.
  listType = None
  index = 0
  while (index < len(blockLines)):
    line = blockLines[index]
    stripped = line.strip()
    # Skip the blank separators.
    if (not stripped):
      # Close any open list.
      if (listType):
        html.append("</" + listType + ">")
        listType = None
      index += 1
      continue
    # Render the fenced code blocks.
    if (stripped.startswith("```")):
      # Close any open list before the fence.
      if (listType):
        html.append("</" + listType + ">")
        listType = None
      # Collect the fence's language and body.
      language = stripped[3:].strip()
      codeLines = []
      index += 1
      while (index < len(blockLines) and not blockLines[index].strip().startswith("```")):
        codeLines.append(blockLines[index])
        index += 1
      index += 1
      # Render the code block with its copy-friendly pre wrapper.
      html.append('<pre class="citation-block" data-citation-block><code>' + EscapeHtml("\n".join(codeLines)) + "</code></pre>")
      continue
    # Render the tables.
    if (stripped.startswith("|")):
      # Close any open list before the table.
      if (listType):
        html.append("</" + listType + ">")
        listType = None
      # Parse the table and advance past it.
      rows, index = ParseTableRows(blockLines, index)
      html.append(RenderTable(rows))
      continue
    # Render the ordered list items, folding their continuation lines in.
    orderedMatch = re.match(r"^(\d+)\.\s+(.*)$", stripped)
    if (orderedMatch):
      if (listType != "ol"):
        if (listType):
          html.append("</" + listType + ">")
        html.append("<ol>")
        listType = "ol"
      itemText = orderedMatch.group(2)
      index += 1
      while (index < len(blockLines) and not IsBlockStart(blockLines[index])):
        itemText += " " + blockLines[index].strip()
        index += 1
      html.append("<li>" + RenderInline(itemText) + "</li>")
      continue
    # Render the unordered list items, folding their continuation lines in.
    bulletMatch = re.match(r"^[-*]\s+(.*)$", stripped)
    if (bulletMatch):
      if (listType != "ul"):
        if (listType):
          html.append("</" + listType + ">")
        html.append("<ul>")
        listType = "ul"
      itemText = bulletMatch.group(1)
      index += 1
      while (index < len(blockLines) and not IsBlockStart(blockLines[index])):
        itemText += " " + blockLines[index].strip()
        index += 1
      html.append("<li>" + RenderInline(itemText) + "</li>")
      continue
    # Render the thematic breaks (the markdown --- dividers).
    if (re.match(r"^-{3,}$", stripped)):
      if (listType):
        html.append("</" + listType + ">")
        listType = None
      html.append("<hr>")
      index += 1
      continue
    # Close any open list before a paragraph.
    if (listType):
      html.append("</" + listType + ">")
      listType = None
    # Render the paragraph, soft-wrapping its continuation lines into one <p>.
    paragraphLines = [stripped]
    index += 1
    while (index < len(blockLines) and not IsBlockStart(blockLines[index])):
      paragraphLines.append(blockLines[index].strip())
      index += 1
    html.append("<p>" + RenderInline(" ".join(paragraphLines)) + "</p>")
  # Close any trailing list.
  if (listType):
    html.append("</" + listType + ">")
  # Return the joined blocks.
  return "".join(html)


def ComposePageHtml(record, bodySections, pageTitle, studyLine, siteOrigin, catalogCount):
  """Compose the complete standalone HTML page for one dataset record."""
  # The page's canonical URL on the deployment origin.
  pageUrl = siteOrigin.rstrip("/") + "/Datasets/" + quote(record["Slug"]) + ".html"
  # The page description from the study line or the record's facet fields.
  description = (studyLine or ("%s — a %s dataset of the %s for %s." % (record.get("CatalogName", ""), record.get("Modality", {}).get("Label", ""), record.get("Anatomy", {}).get("Label", ""), ", ".join(record.get("Tasks", [])))))
  # Strip the Markdown decorations from the plain-text description.
  descriptionPlain = re.sub(r"\*\*([^*]+)\*\*", r"\1", re.sub(r"<[^>]+>", "", description))[:300]
  # The datasets link opens the catalog's modal for this record.
  catalogLink = "../index.html#d=" + quote(record["Slug"])
  # Compose the body sections HTML.
  sectionsHtml = "".join('<section class="page-section"><h2 id="section-%d">%s</h2>%s</section>' % (sectionIndex, EscapeHtml(sectionTitle or "Details"), sectionBody) for (sectionIndex, (sectionTitle, sectionBody)) in enumerate(bodySections))
  # The study paragraph renders above the sections when present.
  studyHtml = ('<p class="page-study">' + studyLine + "</p>") if (studyLine) else ""
  # The availability banner renders under the title when the record carries a source-status note.
  availabilityHtml = ""
  if (record.get("AvailabilityNote")):
    availabilityDetail = FormatAvailabilityDetail(record["AvailabilityNote"])
    availabilityHtml = ('<div class="page-notice page-notice-warning" role="note"><span class="page-notice-icon" aria-hidden="true">⚠️</span><div class="page-notice-body"><strong class="page-notice-title">Source no longer available</strong><span class="page-notice-detail">' + EscapeHtml(availabilityDetail) + ("." if (availabilityDetail and availabilityDetail[-1] not in ".!?") else "") + " The entry is kept for reference and research provenance.</span></div></div>")
  # The page actions row.
  actionsHtml = (
    '<div class="page-actions">'
    '<a class="btn btn-primary" href="' + EscapeHtml(record.get("SourceUrl", "#")) + '" target="_blank" rel="noopener noreferrer">🔗 Open the source dataset</a>'
    '<a class="btn" href="' + catalogLink + '">🗂️ Open in the catalog</a>'
    '<button type="button" class="btn" data-copy-bibtex title="Copy the BibTeX citation">📚 Copy citation</button>'
    '<button type="button" class="btn" data-copy-source="' + EscapeHtml(record.get("SourceUrl", "")) + '" title="Copy the source link">📋 Copy source link</button>'
    '<button type="button" class="btn" data-print-page title="Print this page">🖨️ Print</button>'
    "</div>"
  )
  # The structured data: the breadcrumb trail and the dataset record.
  breadcrumbLd = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Catalog", "item": siteOrigin.rstrip("/") + "/" },
      { "@type": "ListItem", "position": 2, "name": record.get("CatalogName", record["Slug"]), "item": pageUrl }
    ]
  }
  datasetLd = {
    "@context": "https://schema.org",
    "@type": "Dataset",
    "name": record.get("CatalogName", record["Slug"]),
    "description": descriptionPlain,
    "url": record.get("SourceUrl", ""),
    "isAccessibleForFree": True,
    "keywords": ", ".join(record.get("Tasks", []) + [record.get("Modality", {}).get("Label", ""), record.get("Anatomy", {}).get("Label", "")]),
    "creator": { "@type": "Person", "name": "Hossam Magdy Balaha", "url": "https://hossambalaha.github.io/" }
  }
  # Compose the full page.
  html = """<!DOCTYPE html>
<html lang="en" data-theme="modern-light">
<head>
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' 'sha256-__STUB_HASH__' https://www.googletagmanager.com https://www.google-analytics.com; style-src 'self'; img-src 'self' data: https://www.googletagmanager.com https://www.google-analytics.com; font-src 'self'; connect-src 'self' https://www.googletagmanager.com https://www.google-analytics.com https://analytics.google.com; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
  <!-- The Google tag for the GTM-TGT3ZSX2 container — the site's only third-party script (visit analytics for the owner). -->
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TGT3ZSX2"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
  </script>
  <meta charset="utf-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>__PAGE_TITLE__ — Medical AI Datasets</title>
  <meta name="description" content="__DESCRIPTION__">
  <meta name="author" content="Hossam Magdy Balaha">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="__PAGE_URL__">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#667eea">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#14162a">
  <link rel="icon" href="../Assets/Icons/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="../Assets/logo.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="../Assets/Icons/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="96x96" href="../Assets/Icons/favicon-96x96.png">
  <link rel="apple-touch-icon" sizes="180x180" href="../Assets/Icons/apple-touch-icon.png">
  <link rel="manifest" href="../site.webmanifest">
  <meta name="msapplication-config" content="../browserconfig.xml">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Medical AI Datasets">
  <meta property="og:title" content="__PAGE_TITLE__ — Medical AI Datasets">
  <meta property="og:description" content="__DESCRIPTION__">
  <meta property="og:url" content="__PAGE_URL__">
  <meta property="og:image" content="__OG_IMAGE__">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="__PAGE_TITLE__ — Medical AI Datasets">
  <meta name="twitter:description" content="__DESCRIPTION__">
  <meta name="twitter:image" content="__OG_IMAGE__">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta http-equiv="Permissions-Policy" content="camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()">
  <script type="application/ld+json">__BREADCRUMB_LD__</script>
  <script type="application/ld+json">__DATASET_LD__</script>
  <script src="../Assets/Js/FrameBuster.js"></script>
  <script src="../Assets/Js/Theme.js"></script>
  <link rel="stylesheet" href="../Assets/Css/App.css">
  <script src="../Assets/Js/Shared.js" defer></script>
  <script src="../Assets/Js/Page.js" defer></script>
  <script src="../Assets/Js/PageReveal.js" defer></script>
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="../index.html" aria-label="Back to the Medical AI Datasets catalog">
        <img class="brand-logo" src="../Assets/Icons/logo-512.png" alt="" width="34" height="34">
        <span class="brand-word">Medical AI Datasets<small>Curated catalog for research</small></span>
      </a>
      <div class="header-actions header-actions-push">
        <div class="popover-anchor">
          <button type="button" class="icon-btn" id="ThemeMenuButton" aria-label="Choose the interface theme" title="Choose the interface theme" aria-haspopup="true" aria-expanded="false">🎨</button>
          <div class="modal-card header-popover header-popover-right" id="ThemeMenu" role="dialog" aria-label="Interface themes" hidden></div>
        </div>
        <a class="btn" href="../index.html" title="Back to the catalog">🗂️ Catalog</a>
      </div>
    </div>
  </header>
  <main id="MainContent">
    <nav class="page-breadcrumb" aria-label="Breadcrumb">
      <a href="../index.html">Catalog</a> <span aria-hidden="true">›</span> <span>Datasets</span> <span aria-hidden="true">›</span> <strong>__BREADCRUMB_NAME__</strong>
    </nav>
    <div class="page-content">
      <div class="page-title-block">
        <h1 id="DatasetTitle">__PAGE_TITLE__</h1>
        __STUDY__
        __AVAILABILITY__
        __ACTIONS__
      </div>
      __SECTIONS__
      <div class="page-actions">
        <a class="btn btn-primary" href="../index.html">🗂️ Back to the catalog</a>
        <a class="btn" href="https://github.com/HossamBalaha/Medical-Datasets-for-Artificial-Intelligence/issues" target="_blank" rel="noopener noreferrer">🐛 Report an issue with this entry</a>
      </div>
    </div>
  </main>
  <footer class="site-footer">
    <div class="footer-bottom">
      <span class="footer-version">Medical AI Datasets · __CATALOG_COUNT__ datasets</span>
      <span>·</span>
      <a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC 4.0</a>
      <span>·</span>
      <span>© 2026 Hossam Magdy Balaha</span>
      <span class="flex-spacer"></span>
      <a class="support-chip" href="https://www.buymeacoffee.com/hossammbalaha" target="_blank" rel="noopener noreferrer" title="Support the project on Buy Me A Coffee">☕ Support the project</a>
    </div>
  </footer>
  <div class="toast-container" id="ToastContainer" aria-live="polite"></div>
  <button type="button" class="back-to-top" id="BackToTop" aria-label="Scroll back to the top" title="Back to top">⬆️</button>
  <script type="application/json" id="DatasetBibtex">__BIBTEX__</script>
</body>
</html>
"""
  # Extract the inline stub's exact text from the template itself (the first plain script block carrying the dataLayer bootstrap).
  stubContent = None
  for (scriptBody) in (FindInlineScriptBodies(html)):
    if ("window.dataLayer" in scriptBody):
      stubContent = scriptBody
      break
  # Guard against a template that lost its stub.
  if (stubContent is None):
    raise ValueError("the page template carries no Google-tag stub to hash")
  # Compute the enforcement hash over the stub's exact bytes (whitespace included) — the same content browsers hash.
  stubHash = base64.b64encode(hashlib.sha256(stubContent.encode("utf-8")).digest()).decode("ascii")
  # Pin the computed hash into the page's CSP so the policy admits exactly the stub this template emits.
  html = html.replace("__STUB_HASH__", stubHash)
  # Substitute every placeholder with its escaped value.
  html = html.replace("__PAGE_TITLE__", EscapeHtml(pageTitle or record.get("CatalogName", record["Slug"])))
  html = html.replace("__DESCRIPTION__", EscapeHtml(descriptionPlain))
  html = html.replace("__PAGE_URL__", EscapeHtml(pageUrl))
  html = html.replace("__OG_IMAGE__", EscapeHtml(siteOrigin.rstrip("/") + "/Assets/Icons/og-image.png"))
  html = html.replace("__BREADCRUMB_NAME__", EscapeHtml(record.get("CatalogName", record["Slug"])))
  html = html.replace("__STUDY__", studyHtml)
  html = html.replace("__AVAILABILITY__", availabilityHtml)
  html = html.replace("__ACTIONS__", actionsHtml)
  html = html.replace("__SECTIONS__", sectionsHtml)
  html = html.replace("__CATALOG_COUNT__", str(catalogCount))
  html = html.replace("__BREADCRUMB_LD__", json.dumps(breadcrumbLd, ensure_ascii=False))
  html = html.replace("__DATASET_LD__", json.dumps(datasetLd, ensure_ascii=False))
  # Embed the citation as a JSON script block for the copy button.
  html = html.replace("__BIBTEX__", json.dumps(record.get("Bibtex", ""), ensure_ascii=False))
  # Return the composed page.
  return html


def main():
  """Generate every dataset page from its Markdown source and the catalog data."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Generate the standalone dataset detail pages from the Markdown sources.")
  # The directory holding the dataset Markdown sources.
  parser.add_argument("--source-root", dest="sourceRoot", default=os.environ.get("DATASET_SOURCES", "Dataset Sources"), help="directory holding the dataset Markdown sources (env: DATASET_SOURCES)")
  # The extracted catalog data file.
  parser.add_argument("--catalog", dest="catalog", default="Site/Assets/Data/datasets.json", help="the extracted datasets.json file")
  # The output directory for the generated pages.
  parser.add_argument("--output", dest="output", default="Site/Datasets", help="output directory for the generated pages")
  # The deployment origin for the canonical URLs.
  parser.add_argument("--site-origin", dest="siteOrigin", default=os.environ.get("SITE_ORIGIN", DEFAULT_SITE_ORIGIN), help="the deployment origin of the site (env: SITE_ORIGIN)")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Resolve the source root.
  sourceRoot = Path(args.sourceRoot)
  if (not sourceRoot.is_dir()):
    print("[FAIL] source root `%s` is not a directory" % (sourceRoot))
    return 1
  # Load the extracted catalog data.
  catalogPath = Path(args.catalog)
  if (not catalogPath.is_file()):
    print("[FAIL] catalog data `%s` not found — run ExtractDatasetCatalog.py first" % (catalogPath))
    return 1
  catalog = json.loads(catalogPath.read_text(encoding="utf-8"))
  # Index the records by their slug.
  recordsBySlug = {record["Slug"]: record for record in catalog["Datasets"]}
  # Ensure the output directory exists.
  outputDir = Path(args.output)
  outputDir.mkdir(parents=True, exist_ok=True)
  # Generate one page per Markdown source.
  written = []
  missingInCatalog = []
  for (pagePath) in (sorted(sourceRoot.glob("*.md"))):
    # Compute the slug the same way the extractor does.
    from ExtractDatasetCatalog import NormalizeSlug
    slug = NormalizeSlug(pagePath.stem)
    # Guard against a source page the catalog does not know.
    if (slug not in recordsBySlug):
      missingInCatalog.append(pagePath.name)
      continue
    # Render the Markdown body.
    pageTitle, studyLine, bodySections = RenderMarkdownBody(pagePath.read_text(encoding="utf-8"))
    # Compose the page.
    html = ComposePageHtml(recordsBySlug[slug], bodySections, pageTitle, studyLine, args.siteOrigin, len(catalog["Datasets"]))
    # Write the page into the output tree.
    targetPath = outputDir / (slug + ".html")
    targetPath.write_text(html, encoding="utf-8")
    written.append(targetPath)
  # Report the outcome.
  if (missingInCatalog):
    print("[WARN] sources without a catalog record: %s" % (", ".join(missingInCatalog)))
  # Verify every generated page carries its closing tag and its bibtex block.
  failed = [path.name for path in written if ("</html>" not in path.read_text(encoding="utf-8") or "id=\"DatasetBibtex\"" not in path.read_text(encoding="utf-8"))]
  if (failed):
    print("[FAIL] pages failed their closing-tag verification: %s" % (", ".join(failed)))
    return 2
  # Report the summary.
  print("Sources read:  %d" % (len(list(sourceRoot.glob('*.md')))))
  print("Pages written: %d into %s" % (len(written), outputDir))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
