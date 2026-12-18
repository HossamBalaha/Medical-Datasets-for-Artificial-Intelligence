#!/usr/bin/env python3
"""Generate the documentation's coverage figure from the real catalog data.

The figure's every value is counted from datasets.json by this script — a chart of hand-typed numbers is a defect. The figure is a three-panel coverage profile: the full modality distribution (all values, not a top-ten slice), the full task-type distribution, and the class-structure donut, rendered in the catalog's medical palette at print quality. A counts sidecar (coverage-counts.json) is written beside the PNG so CI can verify the figure's inputs are fresh without diffing rendered pixels; the two files are always written by the same run, so a fresh sidecar implies a freshly rendered chart.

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

# The repository root (this script lives in scripts/), for the release version.
REPO_ROOT = Path(__file__).resolve().parent.parent


def readReleaseVersion():
  """Read the release version from CITATION.cff, the repository's single version source."""
  try:
    citationText = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    for (line) in (citationText.split("\n")):
      if (line.startswith("version:")):
        return line.split(":", 1)[1].strip().strip('"')
  except Exception:
    pass
  return ""


def sanitizeLabel(label):
  """Strip the emoji glyphs the catalog's labels carry — matplotlib has no emoji font, and a tofu box in a rendered figure is a defect."""
  cleaned = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]", "", str(label))
  cleaned = re.sub(r"\s{2,}", " ", cleaned).replace(" / /", " /").strip(" /")
  return cleaned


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
    axis.text(value + max(values) * 0.015, index, "%d · %.1f%%" % (value, value / total * 100), va="center", ha="left", fontsize=8.2, color=INK_COLOR, zorder=4)
  # The house style: dashed x grid, no spines, no top ticks.
  axis.grid(axis="x", linestyle=(0, (1, 2.4)), linewidth=0.7, alpha=0.5, color=MUTED_COLOR, zorder=1)
  axis.set_axisbelow(True)
  for (side) in ("top", "right", "left"):
    axis.spines[side].set_visible(False)
  axis.spines["bottom"].set_color("#b9cdd2")
  axis.tick_params(axis="y", labelsize=8.6, colors=INK_COLOR, length=0)
  axis.tick_params(axis="x", labelsize=8, colors=MUTED_COLOR)
  axis.xaxis.set_major_locator(MaxNLocator(integer=True))
  axis.set_xlim(0, max(values) * 1.24)
  # The ranked emphasis: the leading entry's label is bold.
  leading = names[-1]
  for (tickLabel) in (axis.get_yticklabels()):
    if (tickLabel.get_text() == leading):
      tickLabel.set_fontweight("bold")


def main():
  """Count the catalog's distributions and render the coverage figure."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Generate the coverage figure from the real catalog data.")
  # The catalog data file.
  parser.add_argument("--catalog", dest="catalog", default="Site/Assets/Data/datasets.json", help="the datasets.json file to count from")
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
  # Count the three distributions.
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
  # Sort the distributions by count.
  modalities = sorted(modalityCounts.items(), key=lambda entry: entry[1], reverse=True)
  tasks = sorted(taskCounts.items(), key=lambda entry: entry[1], reverse=True)
  classes = sorted(classCounts.items(), key=lambda entry: entry[1], reverse=True)
  total = len(records)
  # Build the three-panel profile with constrained layout.
  figure = plt.figure(figsize=(13.4, 8.8), constrained_layout=True)
  grid = figure.add_gridspec(2, 2, width_ratios=[1.06, 1.0], height_ratios=[1.0, 1.42])
  modalityAxis = figure.add_subplot(grid[:, 0])
  taskAxis = figure.add_subplot(grid[1, 1])
  classAxis = figure.add_subplot(grid[0, 1])
  # The left panel: the full modality distribution.
  styleBars(modalityAxis, [sanitizeLabel(name) for (name, count) in (reversed(modalities))], [count for (name, count) in (reversed(modalities))], total, colorMap)
  modalityAxis.set_title("Datasets by modality (all %d)" % (len(modalities)), fontsize=11.5, fontweight="bold", color=INK_COLOR, pad=10, loc="left")
  # The right-bottom panel: the full task-type distribution.
  styleBars(taskAxis, [sanitizeLabel(name) for (name, count) in (reversed(tasks))], [count for (name, count) in (reversed(tasks))], total, colorMap)
  taskAxis.set_title("Datasets by task type (all %d)" % (len(tasks)), fontsize=11.5, fontweight="bold", color=INK_COLOR, pad=10, loc="left")
  # The right-top panel: the class-structure donut with its center total.
  wedgeLabels = [name for (name, count) in (classes)]
  wedgeValues = [count for (name, count) in (classes)]
  wedges, _, autotexts = classAxis.pie(wedgeValues, colors=DONUT_COLORS[:len(wedgeValues)], startangle=90, counterclock=False, wedgeprops={"linewidth": 1.4, "edgecolor": "white"}, autopct=lambda share: ("%.1f%%" % (share)) if (share >= 4.0) else "", pctdistance=0.76)
  for (autotext) in (autotexts):
    autotext.set_color("#ffffff")
    autotext.set_fontsize(8.4)
    autotext.set_fontweight("bold")
  # The donut hole carries the catalog's total.
  classAxis.text(0, 0.06, str(total), ha="center", va="center", fontsize=26, fontweight="bold", color=INK_COLOR)
  classAxis.text(0, -0.24, "datasets", ha="center", va="center", fontsize=10.5, color=MUTED_COLOR)
  # The donut legend sits below its ring, outside the plot area.
  classAxis.legend(wedges, ["%s — %d" % (name, count) for (name, count) in (classes)], loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=3, frameon=False, fontsize=8.2, handlelength=1.0, columnspacing=1.1)
  classAxis.set_title("Class structure", fontsize=11.5, fontweight="bold", color=INK_COLOR, pad=10, loc="left")
  # The figure's header block.
  figure.suptitle("Medical AI Datasets — Coverage Profile", fontsize=17, fontweight="bold", color=INK_COLOR, x=0.012, ha="left")
  releaseVersion = readReleaseVersion()
  versionLabel = ("release v%s · " % (releaseVersion)) if (releaseVersion) else ""
  figure.text(0.012, 0.968, "%s counted live from datasets.json — %d datasets, %d modalities, %d task types, %d class structures" % (versionLabel, total, len(modalities), len(tasks), len(classes)), fontsize=10, color=MUTED_COLOR, ha="left", va="top")
  # Ensure the output directory exists.
  outputPath = Path(args.output)
  outputPath.parent.mkdir(parents=True, exist_ok=True)
  # Write the figure at print quality.
  figure.savefig(outputPath, dpi=200, facecolor="white")
  plt.close(figure)
  # Write the deterministic counts sidecar CI diffs against (pixel bytes vary across renderer versions; counts do not).
  sidecar = {
    "Datasets": total,
    "Modalities": {name: count for (name, count) in (modalities)},
    "TaskTypes": {name: count for (name, count) in (tasks)},
    "ClassStructure": {name: count for (name, count) in (classes)},
  }
  sidecarPath = outputPath.parent / "coverage-counts.json"
  sidecarPath.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
  print("Sidecar written: %s" % (sidecarPath))
  # Report the counted values so the docs can cite them.
  print("Figure written: %s" % (outputPath))
  print("Counted from %d records: %d modalities, %d task types, %d class structures" % (total, len(modalities), len(tasks), len(classes)))
  print("Leading modalities: %s" % (", ".join("%s (%d)" % (entry) for entry in (modalities[:5]))))
  print("Leading tasks: %s" % (", ".join("%s (%d)" % (entry) for entry in (tasks[:5]))))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
