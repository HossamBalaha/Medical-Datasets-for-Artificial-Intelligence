#!/usr/bin/env python3
"""Audit the coverage figure's layout programmatically — the self-review.

The figure is consumed inside the docs column at roughly half scale, so a
layout defect that reads as a smudge at full size reads as a broken chart
in the docs. This script imports MakeCoverageFigure.buildFigure, renders
the figure, and measures every artist's pixel bounding box against the
layout contract documented in that script's header:

  1. CONTAINMENT — no visible artist extends beyond the canvas.
  2. HEADER STRIP — both header lines stay inside the reserved top strip
     (above the layout rect) and overlap no panel, title, or legend.
  3. HEADER ALIGNMENT — the title's and the provenance line's left edges
     match the modality panel's leftmost category label (±8 px).
  4. LEGEND SLOT — the class legend stays inside its own gridspec cell and
     touches neither the donut nor the task panel.
  5. PANEL SEPARATION — the two bar panels' value labels stay inside their
     own panel's x span (no bleed into the neighboring column).
  6. FONT FLOOR — every text artist is at least the 8.8pt floor.
  7. MARGINS — the axes block's free space is balanced on every side and
     within sane bounds (0.25–1.4 in).
  8. RENDER — the saved PNG is non-blank (non-white ratio > 0.02) and
     matches the requested canvas size.

Usage:

    python scripts/AuditCoverageFigure.py [--output /tmp/audit-coverage.png]

Exit codes: 0 all checks pass, 1 at least one check fails.
"""

import argparse
import json
import sys
from pathlib import Path

# Load MakeCoverageFigure from the same directory, whatever the cwd is.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import MakeCoverageFigure as Generator

# The audit tolerances, in pixels at the generator's dpi.
CANVAS_DPI = 100.0
ALIGNMENT_TOLERANCE_PX = 8.0
MARGIN_MIN_IN = 0.25
MARGIN_MAX_IN = 1.4


def overlaps(bboxA, bboxB):
  """Whether two pixel bounding boxes intersect."""
  return (bboxA.x0 < bboxB.x1 and bboxB.x0 < bboxA.x1 and bboxA.y0 < bboxB.y1 and bboxB.y0 < bboxA.y1)


def main():
  """Run the audit and report each check's verdict."""
  parser = argparse.ArgumentParser(description="Audit the coverage figure's layout.")
  parser.add_argument("--output", dest="output", default="/tmp/audit-coverage.png",
                      help="where to render the audited figure")
  args = parser.parse_args()
  records = \
  json.loads((Path(__file__).resolve().parent.parent / "Site/Assets/Data/datasets.json").read_text(encoding="utf-8"))[
    "Datasets"]
  (figure, axes, info) = Generator.buildFigure(records)
  # Draw with the Agg renderer at the audit dpi and collect pixel boxes.
  figure.canvas.draw()
  renderer = figure.canvas.get_renderer()
  canvas = figure.bbox
  failures = []
  report = []

  # --- Check 1: containment — every visible artist stays inside the canvas.
  leaked = []
  for (artist) in (figure.findobj() + [axes[name] for name in axes]):
    try:
      if (not artist.get_visible()):
        continue
      box = artist.get_window_extent(renderer)
    except Exception:
      continue
    if (box.width <= 0 or box.height <= 0):
      continue
    if (box.x0 < -0.5 or box.y0 < -0.5 or box.x1 > canvas.width + 0.5 or box.y1 > canvas.height + 0.5):
      leaked.append("%s(%.0f,%.0f..%.0f,%.0f)" % (type(artist).__name__, box.x0, box.y0, box.x1, box.y1))
  report.append("containment: %s" % (
    "PASS — every artist inside the canvas" if (not leaked) else "FAIL — %d leaked: %s" % (len(leaked),
                                                                                           "; ".join(leaked[:4]))))
  if (leaked):
    failures.append("containment")

  # --- Check 2: the header strip — both header lines live in the reserved
  # strip above the layout rect and touch no panel, title, or legend.
  headerTexts = [text for text in figure.texts]
  headerTop = headerTexts[0]
  headerSub = headerTexts[1]
  stripBottom = canvas.height * Generator.HEADER_RECT[3]
  panelArtists = []
  for (name) in axes:
    axis = axes[name]
    panelArtists.append(axis.get_window_extent(renderer))
    for (child) in (axis.get_children() + [axis.title]):
      try:
        if (child.get_visible()):
          panelArtists.append(child.get_window_extent(renderer))
      except Exception:
        pass
  headerIssues = []
  for (label, header) in (("title", headerTop), ("provenance", headerSub)):
    box = header.get_window_extent(renderer)
    if (box.y0 < stripBottom - 1.0):
      headerIssues.append("%s dips below the reserved strip" % (label))
    for (panelBox) in (panelArtists):
      if (overlaps(box, panelBox)):
        headerIssues.append("%s overlaps a panel artist" % (label))
        break
  report.append("header strip: %s" % (
    "PASS — both lines reserved and clear of the panels" if (not headerIssues) else "FAIL — %s" % (
      "; ".join(headerIssues))))
  if (headerIssues):
    failures.append("header strip")

  # --- Check 3: header alignment — the header's left edge matches the
  # leftmost category label of the modality panel.
  labelBoxes = [label.get_window_extent(renderer) for label in axes["modality"].get_yticklabels()]
  labelLeft = min(box.x0 for box in labelBoxes)
  titleLeft = headerTop.get_window_extent(renderer).x0
  subLeft = headerSub.get_window_extent(renderer).x0
  delta = max(abs(titleLeft - labelLeft), abs(subLeft - labelLeft))
  if (delta > ALIGNMENT_TOLERANCE_PX):
    report.append(
      "header alignment: FAIL — header is %.1f px off the label column (title %.1f, provenance %.1f, labels %.1f)" % (
        delta, titleLeft, subLeft, labelLeft))
    failures.append("header alignment")
  else:
    report.append("header alignment: PASS — header flush with the label column (%.1f px delta)" % (delta))

  # --- Check 4: the legend slot — the class legend stays inside its own
  # cell, clear of the donut and the task panel.
  legend = axes["legend"].get_legend()
  legendBox = legend.get_window_extent(renderer)
  legendCell = axes["legend"].get_window_extent(renderer)
  classBox = axes["class"].get_window_extent(renderer)
  taskBox = axes["task"].get_window_extent(renderer)
  legendIssues = []
  if (
    legendBox.x0 < legendCell.x0 - 1.0 or legendBox.x1 > legendCell.x1 + 1.0 or legendBox.y0 < legendCell.y0 - 1.0 or legendBox.y1 > legendCell.y1 + 1.0):
    legendIssues.append("legend spills outside its cell")
  if (overlaps(legendBox, classBox)):
    legendIssues.append("legend overlaps the donut panel")
  if (overlaps(legendBox, taskBox)):
    legendIssues.append("legend overlaps the task panel")
  report.append("legend slot: %s" % (
    "PASS — legend inside its own row, clear of both neighbors" if (not legendIssues) else "FAIL — %s" % (
      "; ".join(legendIssues))))
  if (legendIssues):
    failures.append("legend slot")

  # --- Check 5: panel separation — each bar panel's value labels stay
  # within the panel's own x span (plus a hair), so no label bleeds into
  # the neighboring column.
  bleedIssues = []
  for (name) in ("modality", "task"):
    axis = axes[name]
    axisBox = axis.get_window_extent(renderer)
    for (child) in (axis.get_children()):
      if (type(child).__name__ == "Text" and child.get_text().find("·") >= 0):
        box = child.get_window_extent(renderer)
        if (box.x1 > axisBox.x1 + 2.0):
          bleedIssues.append(
            "%s panel: '%s' ends %.0f px past its axes" % (name, child.get_text(), box.x1 - axisBox.x1))
          break
  report.append("panel separation: %s" % (
    "PASS — every value label stays inside its panel" if (not bleedIssues) else "FAIL — %s" % ("; ".join(bleedIssues))))
  if (bleedIssues):
    failures.append("panel separation")

  # --- Check 6: the font floor — every text artist is at least the floor.
  smallFonts = []

  def walkTexts(artist):
    if (not artist.get_visible()):
      return
    if (type(artist).__name__ == "Text"):
      size = artist.get_fontsize()
      if (size < Generator.FONT_FLOOR - 0.01):
        smallFonts.append("'%s' at %.1fpt" % (artist.get_text()[:24] or "(tick)", size))
    for (child) in (artist.get_children()):
      walkTexts(child)

  for (artist) in (figure.texts + [axes[name] for name in axes] + [axes["legend"].get_legend()]):
    walkTexts(artist)
  report.append("font floor: %s" % (
    "PASS — every text >= %.1fpt" % (Generator.FONT_FLOOR) if (not smallFonts) else "FAIL — %s" % (
      "; ".join(smallFonts[:5]))))
  if (smallFonts):
    failures.append("font floor")

  # --- Check 7: margins — the axes block's free space is balanced and sane.
  contentBoxes = [axes[name].get_window_extent(renderer) for name in ("modality", "task", "class", "legend")]
  contentLeft = min(box.x0 for box in contentBoxes)
  contentRight = max(box.x1 for box in contentBoxes)
  contentBottom = min(box.y0 for box in contentBoxes)
  marginsIn = {
    "left"       : contentLeft / CANVAS_DPI,
    "right"      : (canvas.width - contentRight) / CANVAS_DPI,
    "bottom"     : contentBottom / CANVAS_DPI,
    "top (strip)": (canvas.height - stripBottom) / CANVAS_DPI,
  }
  # The tick labels sit left of the axes box, so include them in the left margin measurement.
  leftmostLabel = min(box.x0 for box in labelBoxes)
  marginsIn["left"] = min(marginsIn["left"], leftmostLabel / CANVAS_DPI)
  marginIssues = []
  for (side, value) in (marginsIn.items()):
    if (value < MARGIN_MIN_IN):
      marginIssues.append("%s margin %.2fin < %.2fin" % (side, value, MARGIN_MIN_IN))
    if (value > MARGIN_MAX_IN and side != "top (strip)"):
      marginIssues.append("%s margin %.2fin > %.2fin" % (side, value, MARGIN_MAX_IN))
  report.append(
    "margins: %s — left %.2fin, right %.2fin, bottom %.2fin, strip %.2fin" % ("PASS" if (not marginIssues) else "FAIL",
                                                                              marginsIn["left"], marginsIn["right"],
                                                                              marginsIn["bottom"],
                                                                              marginsIn["top (strip)"]))
  if (marginIssues):
    failures.append("margins (%s)" % ("; ".join(marginIssues)))

  # --- Check 8: the render — save the PNG, confirm it is non-blank and
  # sized to the canvas.
  figure.savefig(args.output, dpi=200, facecolor="white")
  plt = Generator.plt
  plt.close(figure)
  from PIL import Image
  image = Image.open(args.output).convert("L")
  histogram = image.histogram()
  nonWhite = 1.0 - histogram[255] / float(sum(histogram))
  expectedSize = (int(13.0 * 200), int(8.6 * 200))
  renderIssues = []
  if (nonWhite < 0.02):
    renderIssues.append("non-white ratio %.3f looks blank" % (nonWhite))
  if (image.size != expectedSize):
    renderIssues.append("canvas %s != expected %s" % (image.size, expectedSize))
  report.append("render: %s — %s, non-white ratio %.3f" % ("PASS" if (not renderIssues) else "FAIL",
                                                           " and ".join(renderIssues) if (
                                                             renderIssues) else "sized %dx%d, content present" % image.size,
                                                           nonWhite))
  if (renderIssues):
    failures.append("render")

  # Print the report and exit.
  print("COVERAGE FIGURE LAYOUT AUDIT")
  print("=" * 64)
  for (line) in (report):
    print("  " + line)
  print("=" * 64)
  if (failures):
    print("AUDIT: FAIL — %s" % (", ".join(failures)))
    return 1
  print("AUDIT: PASS — the figure keeps its layout contract")
  return 0


if (__name__ == "__main__"):
  sys.exit(main())
