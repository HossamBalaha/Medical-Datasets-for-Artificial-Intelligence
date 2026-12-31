#!/usr/bin/env python3
"""Generate the documentation's coverage figure from the real catalog data.

The figure's every value is counted from datasets.json by this script — a chart of hand-typed numbers is a defect. The figure is a three-panel coverage profile: the full modality distribution (all values, not a top-ten slice), the full task-type distribution, and the class-structure donut, rendered in the catalog's medical palette at print quality. A counts sidecar (coverage-counts.json) is written beside the PNG so CI can verify the figure's inputs are fresh without diffing rendered pixels; the two files are always written by the same run, so a fresh sidecar implies a freshly rendered chart.

The layout contract the figure keeps (audited by scripts/AuditCoverageFigure.py):

- The header strip is RESERVED space, not painted over: the constrained
  layout engine lays the panels out inside the lower 90% of the canvas
  (get_layout_engine().set(rect=...)), and the title plus the provenance
  line live in the reserved strip — no figure.text floats over a panel.
- The header aligns with the content, not the canvas edge: the title's and
  the provenance line's left edges are measured to match the leftmost
  category label of the modality panel (a two-pass draw).
- The class legend owns its own gridspec row below the donut — an
  axes-anchored legend floating over the neighboring task panel is a
  defect, and constrained_layout cannot account for one.
- The donut is a real donut (wedge width 0.42), so the center total sits
  on the white hole, never on a colored wedge.
- The font floor is 8.8pt at full size: the docs column shows the figure
  at roughly half scale, so anything smaller renders illegible there.

Usage:

    python scripts/MakeCoverageFigure.py --catalog "Site/Assets/Data/datasets.json" --output "docs/_static/coverage-chart.png"

Exit codes: 0 figure written, 1 input failure, 2 rendering dependency missing.
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
  import matplotlib

  matplotlib.use("Agg")
  import matplotlib.font_manager
  import matplotlib.pyplot as plt
  from matplotlib.colors import LinearSegmentedColormap
  from matplotlib.ticker import MaxNLocator
except ImportError:
  print("[FAIL] matplotlib is required: pip install matplotlib")
  sys.exit(2)

# The font files the figure registers so the labels render cleanly.
FONT_PATHS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]

# The catalog's medical palette: the teal-to-clinical-blue ramp the site's
# default themes carry, plus the qualitative set for the donut.
RAMP_START = "#0d9488"
RAMP_END = "#2563eb"
DONUT_COLORS = ["#0e7490", "#0891b2", "#14b8a6", "#2563eb", "#8b5cf6", "#94a3b8"]
INK_COLOR = "#1f2d33"
MUTED_COLOR = "#5f7681"
BAND_COLOR = "#f0f7f9"

# The layout numbers: the reserved header strip, the panel pads, and the
# font sizes. Every size is in points; the docs column shows the figure at
# roughly half scale, so the floor is what keeps the smallest text legible.
HEADER_RECT = (0.0, 0.0, 1.0, 0.90)
LAYOUT_PADS = {"w_pad": 0.28, "h_pad": 0.18, "wspace": 0.04, "hspace": 0.05}
FONT_FLOOR = 8.8
TITLE_SIZE = 13.0
SUPTITLE_SIZE = 19.0
SUBTITLE_SIZE = 11.0
TICK_SIZE = 10.0
XTICK_SIZE = 8.8
VALUE_SIZE = 9.3
DONUT_CENTER_SIZE = 30.0
DONUT_SUB_SIZE = 12.0
DONUT_PCT_SIZE = 9.5
LEGEND_SIZE = 9.5

# The repository root (this script lives in scripts/), for the release version.
REPO_ROOT = Path(__file__).resolve().parent.parent


def readCatalogDate():
  """Read the catalog date from CITATION.cff (the project publishes without version numbers)."""
  try:
    citationText = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    for (line) in (citationText.split("\n")):
      if (line.startswith("date-released:")):
        return line.split(":", 1)[1].strip().strip('"')
  except Exception:
    pass
  return ""


def sanitizeLabel(label):
  """Strip the emoji glyphs the catalog's labels carry — matplotlib has no emoji font, and a tofu box in a rendered figure is a defect."""
  cleaned = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]", "", str(label))
  cleaned = re.sub(r"\s{2,}", " ", cleaned).replace(" / /", " /").strip(" /")
  return cleaned


def countDistributions(records):
  """Count the modality, task-type, and class-structure distributions from the catalog records."""
  modalityCounts = {}
  for (record) in (records):
    label = sanitizeLabel(record["Modality"]["Label"] or "Unspecified")
    modalityCounts[label] = modalityCounts.get(label, 0) + 1
  taskCounts = {}
  for (record) in (records):
    for (task) in (record.get("Tasks", [])):
      taskCounts[sanitizeLabel(task)] = taskCounts.get(sanitizeLabel(task), 0) + 1
  classCounts = {}
  for (record) in (records):
    label = record.get("ClassType") or "Other"
    classCounts[label] = classCounts.get(label, 0) + 1
  anatomyCounts = {}
  for (record) in (records):
    label = sanitizeLabel(record["Anatomy"]["Label"] or "Unspecified")
    anatomyCounts[label] = anatomyCounts.get(label, 0) + 1
  hostCounts = {}
  for (record) in (records):
    label = sanitizeLabel(record["SourceHost"] or "unspecified")
    hostCounts[label] = hostCounts.get(label, 0) + 1
  # Sort every distribution by count, descending.
  modalities = sorted(modalityCounts.items(), key=lambda entry: entry[1], reverse=True)
  tasks = sorted(taskCounts.items(), key=lambda entry: entry[1], reverse=True)
  classes = sorted(classCounts.items(), key=lambda entry: entry[1], reverse=True)
  anatomies = sorted(anatomyCounts.items(), key=lambda entry: entry[1], reverse=True)
  hosts = sorted(hostCounts.items(), key=lambda entry: entry[1], reverse=True)
  return (modalities, tasks, classes, anatomies, hosts)


def styleBars(axis, names, values, total, colorMap):
  """Render one ranked horizontal bar distribution in the shared house style."""
  # The alternating row bands ground the eye along long label columns.
  for (index) in (range(len(names))):
    if (index % 2 == 0):
      axis.axhspan(index - 0.5, index + 0.5, color=BAND_COLOR, alpha=0.6, zorder=0)
  # The bars colored by their magnitude through the medical ramp.
  barColors = [colorMap(value / max(values)) for value in values]
  axis.barh(names, values, color=barColors, height=0.68, zorder=3, edgecolor="white", linewidth=0.6)
  # The value and share labels beside every bar.
  for (index, value) in (enumerate(values)):
    axis.text(value + max(values) * 0.015, index, "%d · %.1f%%" % (value, value / total * 100), va="center", ha="left",
              fontsize=VALUE_SIZE, color=INK_COLOR, zorder=4)
  # The house style: dashed x grid, no spines, no top ticks.
  axis.grid(axis="x", linestyle=(0, (1, 2.4)), linewidth=0.7, alpha=0.5, color=MUTED_COLOR, zorder=1)
  axis.set_axisbelow(True)
  for (side) in ("top", "right", "left"):
    axis.spines[side].set_visible(False)
  axis.spines["bottom"].set_color("#b9cdd2")
  axis.tick_params(axis="y", labelsize=TICK_SIZE, colors=INK_COLOR, length=0)
  axis.tick_params(axis="x", labelsize=XTICK_SIZE, colors=MUTED_COLOR)
  axis.xaxis.set_major_locator(MaxNLocator(integer=True))
  # The label headroom: 30% past the longest bar keeps every "count · share"
  # label inside the panel at the raised font size.
  axis.set_xlim(0, max(values) * 1.30)
  # The ranked emphasis: the leading entry's label is bold.
  leading = names[-1]
  for (tickLabel) in (axis.get_yticklabels()):
    if (tickLabel.get_text() == leading):
      tickLabel.set_fontweight("bold")


def buildFigure(records):
  """Build the three-panel coverage figure and return it with its axes, ready to save."""
  total = len(records)
  (modalities, tasks, classes, anatomies, hosts) = countDistributions(records)
  # Register the fonts so every label renders.
  for (fontPath) in (FONT_PATHS):
    try:
      matplotlib.font_manager.fontManager.addfont(fontPath)
    except Exception:
      # A missing optional font falls back to the default face.
      pass
  plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
  plt.rcParams["axes.unicode_minus"] = False
  # The magnitude ramp shared by both bar panels.
  colorMap = LinearSegmentedColormap.from_list("medical", [RAMP_START, RAMP_END])
  # Build the three-panel profile with constrained layout, its margins pinned
  # for reproducible whitespace, and the header strip reserved off the top.
  figure = plt.figure(figsize=(13.0, 8.6), constrained_layout=True)
  figure.get_layout_engine().set(rect=HEADER_RECT)
  figure.set_constrained_layout_pads(**LAYOUT_PADS)
  grid = figure.add_gridspec(2, 2, width_ratios=[1.06, 1.0], height_ratios=[1.05, 1.40])
  # The right-top cell splits into the donut and its own legend row, so the
  # legend never floats over the task panel below it.
  rightTop = grid[0, 1].subgridspec(2, 1, height_ratios=[2.9, 1.0])
  modalityAxis = figure.add_subplot(grid[:, 0])
  taskAxis = figure.add_subplot(grid[1, 1])
  classAxis = figure.add_subplot(rightTop[0, 0])
  legendAxis = figure.add_subplot(rightTop[1, 0])
  legendAxis.axis("off")
  # The left panel: the full modality distribution.
  styleBars(modalityAxis, [name for (name, count) in (reversed(modalities))],
            [count for (name, count) in (reversed(modalities))], total, colorMap)
  modalityAxis.set_title("Datasets by modality (all %d)" % (len(modalities)), fontsize=TITLE_SIZE, fontweight="bold",
                         color=INK_COLOR, pad=10, loc="left")
  # The right-bottom panel: the full task-type distribution.
  styleBars(taskAxis, [name for (name, count) in (reversed(tasks))], [count for (name, count) in (reversed(tasks))],
            total, colorMap)
  taskAxis.set_title("Datasets by task type (all %d)" % (len(tasks)), fontsize=TITLE_SIZE, fontweight="bold",
                     color=INK_COLOR, pad=10, loc="left")
  # The right-top panel: the class-structure donut — a real donut (wedge
  # width 0.42), so the center total sits on the white hole.
  wedgeValues = [count for (name, count) in (classes)]
  wedges, _, autotexts = classAxis.pie(wedgeValues, colors=DONUT_COLORS[:len(wedgeValues)], startangle=90,
                                       counterclock=False,
                                       wedgeprops={"width": 0.42, "linewidth": 1.4, "edgecolor": "white"},
                                       autopct=lambda share: ("%.1f%%" % (share)) if (share >= 4.0) else "",
                                       pctdistance=0.78)
  for (autotext) in (autotexts):
    autotext.set_color("#ffffff")
    autotext.set_fontsize(DONUT_PCT_SIZE)
    autotext.set_fontweight("bold")
  # The donut hole carries the catalog's total.
  classAxis.text(0, 0.06, str(total), ha="center", va="center", fontsize=DONUT_CENTER_SIZE, fontweight="bold",
                 color=INK_COLOR)
  classAxis.text(0, -0.26, "datasets", ha="center", va="center", fontsize=DONUT_SUB_SIZE, color=MUTED_COLOR)
  classAxis.set_title("Class structure", fontsize=TITLE_SIZE, fontweight="bold", color=INK_COLOR, pad=10, loc="left")
  # The legend lives in its own reserved row below the ring.
  legendAxis.legend(wedges, ["%s — %d" % (name, count) for (name, count) in (classes)], loc="center", ncol=3,
                    frameon=False, fontsize=LEGEND_SIZE, handlelength=1.0, columnspacing=1.2, handletextpad=0.5)
  # The figure's header, drawn into the reserved strip and aligned to the
  # content: a first pass lays the panels out, the leftmost category label's
  # edge is measured, and the header is placed to match it exactly.
  figure.canvas.draw()
  renderer = figure.canvas.get_renderer()
  labelEdge = min((label.get_window_extent(renderer).x0 for label in modalityAxis.get_yticklabels()), default=0.0)
  headerX = min(max(labelEdge / figure.bbox.width, 0.0), 1.0)
  figure.text(headerX, 0.982, "Medical AI Datasets — Coverage Profile", fontsize=SUPTITLE_SIZE, fontweight="bold",
              color=INK_COLOR, ha="left", va="top")
  catalogDate = readCatalogDate()
  dateLabel = ("catalog dated %s · " % (catalogDate)) if (catalogDate) else ""
  figure.text(headerX, 0.935,
              "%s counted live from datasets.json — %d datasets, %d modalities, %d task types, %d class structures" % (
                dateLabel, total, len(modalities), len(tasks), len(classes)), fontsize=SUBTITLE_SIZE, color=MUTED_COLOR,
              ha="left", va="top")
  # The axes the audit walks: the three panels plus the legend row.
  axes = {"modality": modalityAxis, "task": taskAxis, "class": classAxis, "legend": legendAxis}
  info = {"total"  : total, "modalities": len(modalities), "tasks": len(tasks), "classes": len(classes),
          "headerX": headerX}
  return (figure, axes, info)


def main():
  """Count the catalog's distributions and render the coverage figure."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Generate the coverage figure from the real catalog data.")
  # The catalog data file.
  parser.add_argument("--catalog", dest="catalog", default="Site/Assets/Data/datasets.json",
                      help="the datasets.json file to count from")
  # The output figure path.
  parser.add_argument("--output", dest="output", default="docs/_static/coverage-chart.png", help="the output PNG path")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Resolve the catalog path.
  catalogPath = Path(args.catalog)
  if (not catalogPath.is_file()):
    print("[FAIL] catalog `%s` not found — run ExtractDatasetCatalog.py first" % (catalogPath))
    return 1
  # Load the catalog data.
  records = json.loads(catalogPath.read_text(encoding="utf-8"))["Datasets"]
  # Build the figure.
  (figure, axes, info) = buildFigure(records)
  # Ensure the output directory exists.
  outputPath = Path(args.output)
  outputPath.parent.mkdir(parents=True, exist_ok=True)
  # Write the figure at print quality.
  figure.savefig(outputPath, dpi=200, facecolor="white")
  plt.close(figure)
  # Re-count the distributions for the sidecar (the figure builder owns the
  # figures; the sidecar owns the plain counts).
  (modalities, tasks, classes, anatomies, hosts) = countDistributions(records)
  # Build and write the second figure: the anatomy and source-host profile,
  # two ranked bar panels in the same house style as the coverage chart.
  # The magnitude ramp shared by both panels (the same ramp buildFigure uses).
  colorMap = LinearSegmentedColormap.from_list("medical", [RAMP_START, RAMP_END])
  anatomyFigure = plt.figure(figsize=(13.0, 9.2), constrained_layout=True)
  anatomyFigure.get_layout_engine().set(rect=HEADER_RECT)
  anatomyFigure.set_constrained_layout_pads(**LAYOUT_PADS)
  anatomyGrid = anatomyFigure.add_gridspec(1, 2, width_ratios=[1.12, 1.0])
  anatomyAxis = anatomyFigure.add_subplot(anatomyGrid[0, 0])
  hostAxis = anatomyFigure.add_subplot(anatomyGrid[0, 1])
  styleBars(anatomyAxis, [name for (name, count) in (reversed(anatomies))],
            [count for (name, count) in (reversed(anatomies))], info["total"], colorMap)
  anatomyAxis.set_title("Datasets by anatomy and organ (all %d)" % (len(anatomies)), fontsize=TITLE_SIZE,
                        fontweight="bold", color=INK_COLOR, pad=10, loc="left")
  styleBars(hostAxis, [name for (name, count) in (reversed(hosts[:16]))],
            [count for (name, count) in (reversed(hosts[:16]))], info["total"], colorMap)
  hostAxis.set_title("Top 16 source hosts (of %d)" % (len(hosts)), fontsize=TITLE_SIZE, fontweight="bold",
                     color=INK_COLOR, pad=10, loc="left")
  anatomyFigure.canvas.draw()
  renderer2 = anatomyFigure.canvas.get_renderer()
  labelEdge2 = min((label.get_window_extent(renderer2).x0 for label in anatomyAxis.get_yticklabels()), default=0.0)
  headerX2 = min(max(labelEdge2 / anatomyFigure.bbox.width, 0.0), 1.0)
  anatomyFigure.text(headerX2, 0.985, "Medical AI Datasets — Anatomy and Source Profile", fontsize=SUPTITLE_SIZE,
                     fontweight="bold", color=INK_COLOR, ha="left", va="top")
  catalogDate = readCatalogDate()
  dateLabel = ("catalog dated %s · " % (catalogDate)) if (catalogDate) else ""
  anatomyFigure.text(headerX2, 0.938,
                     "%s counted live from datasets.json — %d anatomies, %d source hosts" % (dateLabel, len(anatomies),
                                                                                             len(hosts)),
                     fontsize=SUBTITLE_SIZE, color=MUTED_COLOR, ha="left", va="top")
  anatomyOutputPath = outputPath.parent / "anatomy-chart.png"
  anatomyFigure.savefig(anatomyOutputPath, dpi=200, facecolor="white")
  plt.close(anatomyFigure)
  print("Anatomy figure written: %s" % (anatomyOutputPath))

  # Write the deterministic counts sidecar CI diffs against (pixel bytes vary across renderer versions; counts do not).
  sidecar = {
    "Datasets"      : info["total"],
    "Modalities"    : {name: count for (name, count) in (modalities)},
    "TaskTypes"     : {name: count for (name, count) in (tasks)},
    "ClassStructure": {name: count for (name, count) in (classes)},
    "Anatomies"     : {name: count for (name, count) in (anatomies)},
    "SourceHosts"   : {name: count for (name, count) in (hosts)},
  }
  sidecarPath = outputPath.parent / "coverage-counts.json"
  sidecarPath.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
  print("Sidecar written: %s" % (sidecarPath))
  # Report the counted values so the docs can cite them.
  print("Figure written: %s" % (outputPath))
  print(
    "Counted from %d records: %d modalities, %d task types, %d class structures" % (info["total"], info["modalities"],
                                                                                    info["tasks"], info["classes"]))
  print("Leading modalities: %s" % (", ".join("%s (%d)" % (entry) for entry in (modalities[:5]))))
  print("Leading tasks: %s" % (", ".join("%s (%d)" % (entry) for entry in (tasks[:5]))))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
