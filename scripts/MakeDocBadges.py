#!/usr/bin/env python3
"""Generate the documentation's badge suite as local SVG files.

The README shows shields.io badges (standard on GitHub); the documentation
cannot depend on a third-party badge service — every value must be counted
from the repository's own data so the docs build stays offline-safe and
tracker-free. This script counts the catalog from datasets.json, reads the
catalog date from CITATION.cff, and writes one self-contained SVG per badge into
docs/_static/badges/. CI regenerates the suite and fails on any drift, so
the badges can never contradict the data.

Every number printed on a badge is computed here — never typed by hand.
"""

import argparse
import json
from pathlib import Path

# The repository root (the script lives in scripts/).
REPO_ROOT = Path(__file__).resolve().parent.parent

# The badge geometry and type scale.
BADGE_HEIGHT = 26
BADGE_RADIUS = 5
FONT_SIZE = 11
FONT_STACK = "Verdana, Geneva, 'DejaVu Sans', sans-serif"
LABEL_BG = "#334155"

# The character width table for the 11px Verdana stack (shields.io's approach):
# every glyph class maps to a pixel width, which is exact enough to center the
# text without measuring it in a browser.
GLYPH_WIDTHS = {
  "narrow"   : 3.4,  # i, j, l, t, f, r, ., ,, :, ;, ', !, |, (, ), [, ], /
  "digits"   : 6.9,
  "space"    : 3.5,
  "uppercase": 7.9,
  "wide"     : 10.2,  # m, w, M, W, @
  "default"  : 6.3,
}
NARROW_CHARS = set("ijltrf.,:;'!|()[]/")
WIDE_CHARS = set("mwMW@")


def measureText(text):
  """Estimate the rendered width of a badge label in pixels."""
  width = 0.0
  for (char) in (text):
    if (char == " "):
      width += GLYPH_WIDTHS["space"]
    elif (char.isdigit()):
      width += GLYPH_WIDTHS["digits"]
    elif (char in WIDE_CHARS):
      width += GLYPH_WIDTHS["wide"]
    elif (char in NARROW_CHARS):
      width += GLYPH_WIDTHS["narrow"]
    elif (char.isupper()):
      width += GLYPH_WIDTHS["uppercase"]
    else:
      width += GLYPH_WIDTHS["default"]
  return width


def makeBadge(label, value, color, outputDir, fileName):
  """Write one two-tone rounded SVG badge."""
  labelWidth = measureText(label) + 14
  valueWidth = measureText(value) + 14
  totalWidth = round(labelWidth + valueWidth)
  # The clipPath rounds the composite: the value color fills the badge and
  # the label block overlays its left side, both clipped to one radius.
  svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s: %s">'
    % (totalWidth, BADGE_HEIGHT, totalWidth, BADGE_HEIGHT, label, value) +
    '<title>%s: %s</title>' % (label, value) +
    '<defs><clipPath id="badge-corners"><rect width="%d" height="%d" rx="%d"/></clipPath></defs>'
    % (totalWidth, BADGE_HEIGHT, BADGE_RADIUS) +
    '<g clip-path="url(#badge-corners)">' +
    '<rect width="%d" height="%d" fill="%s"/>' % (totalWidth, BADGE_HEIGHT, color) +
    '<rect width="%.1f" height="%d" fill="%s"/>' % (labelWidth, BADGE_HEIGHT, LABEL_BG) +
    '</g>' +
    '<g fill="#ffffff" text-rendering="geometricPrecision" font-family="%s" font-size="%d">' % (FONT_STACK, FONT_SIZE) +
    '<text x="%.1f" y="17.5" text-anchor="middle">%s</text>' % (labelWidth / 2, label) +
    '<text x="%.1f" y="17.5" text-anchor="middle" font-weight="bold">%s</text>' % (labelWidth + valueWidth / 2, value) +
    '</g></svg>'
  )
  (outputDir / fileName).write_text(svg + "\n", encoding="utf-8")
  return fileName


def main():
  """Count the catalog and write the badge suite."""
  # The output directory (the gates regenerate into a scratch tree).
  parser = argparse.ArgumentParser(description="Generate the documentation badge suite from the catalog data.")
  parser.add_argument("--output-dir", dest="outputDir", default="docs/_static/badges",
                      help="the directory the SVG badges are written to")
  args = parser.parse_args()
  # The catalog data is the single source for every count.
  catalogPath = REPO_ROOT / "Site" / "Assets" / "Data" / "datasets.json"
  catalog = json.loads(catalogPath.read_text(encoding="utf-8"))
  records = catalog["Datasets"]
  # The catalog date comes from the citation file (the badge stays dated, never numbered).
  citationText = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
  dateLine = [line for line in citationText.split("\n") if line.startswith("date-released:")][0]
  catalogDate = dateLine.split(":", 1)[1].strip().strip('"')

  # Count the facet values from the records themselves.
  modalities = sorted(set((record["Modality"]["Label"]) for (record) in (records)))
  anatomies = sorted(set((record["Anatomy"]["Label"]) for (record) in (records)))
  tasks = sorted(set((value) for (record) in (records) for (value) in (record["Tasks"])))
  hosts = sorted(set((record["SourceHost"]) for record in records))
  citations = [record for record in records if record.get("Bibtex")]

  # The badge suite with the medical palette.
  outputDir = Path(args.outputDir)
  if (not outputDir.is_absolute()):
    outputDir = REPO_ROOT / outputDir
  outputDir.mkdir(parents=True, exist_ok=True)
  badges = [
    makeBadge("datasets", str(len(records)), "#0e7490", outputDir, "datasets.svg"),
    makeBadge("modalities", str(len(modalities)), "#0891b2", outputDir, "modalities.svg"),
    makeBadge("anatomies", str(len(anatomies)), "#2563eb", outputDir, "anatomies.svg"),
    makeBadge("task types", str(len(tasks)), "#14b8a6", outputDir, "task-types.svg"),
    makeBadge("source hosts", str(len(hosts)), "#6366f1", outputDir, "source-hosts.svg"),
    makeBadge("BibTeX citations", str(len(citations)), "#db2777", outputDir, "citations.svg"),
    makeBadge("dataset pages", str(len(records)), "#10b981", outputDir, "dataset-pages.svg"),
    makeBadge("catalog updated", catalogDate, "#475569", outputDir, "updated.svg"),
    makeBadge("license", "CC BY-NC 4.0", "#d97706", outputDir, "license.svg"),
    makeBadge("docs", "Sphinx + Furo", "#0284c7", outputDir, "docs.svg"),
  ]

  print("Counted %d datasets, %d modalities, %d anatomies, %d tasks, %d hosts, %d citations." % (len(records),
                                                                                                 len(modalities),
                                                                                                 len(anatomies),
                                                                                                 len(tasks), len(hosts),
                                                                                                 len(citations)))
  print("Catalog updated: %s" % (catalogDate))
  print("Badges written to %s:" % (outputDir))
  for (badge) in (badges):
    print("  - %s" % (badge))


if (__name__ == "__main__"):
  main()
