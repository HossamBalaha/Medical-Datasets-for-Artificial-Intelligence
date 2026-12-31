#!/usr/bin/env python3
"""The one-command check suite.

Runs every gate the CI runs, in cost order: the governance check, the regeneration check (the catalog data and the dataset pages rebuilt and compared against the committed copies), the sitemap freshness check, the site validation gate, and — when --with-docs is passed — the documentation build with warnings as errors. A claimed green gate that was not run is a fabrication; this script is how every gate runs locally before a push.

Usage:

    python scripts/RunAllChecks.py [--with-docs]

Exit codes: 0 every gate passes, 1 a gate failed.
"""

import subprocess
import sys
from pathlib import Path

# The repository root as this script's parent directory's parent.
REPO_ROOT = Path(__file__).resolve().parent.parent


def RunStep(title, command, cwd=REPO_ROOT):
  """Run one gate command and report its outcome."""
  # Announce the step.
  print("")
  print("=" * 70)
  print("STEP: %s" % (title))
  print("=" * 70)
  # Run the command and stream its output.
  result = subprocess.run(command, cwd=cwd)
  # Report the outcome.
  if (result.returncode != 0):
    print("[FAIL] %s" % (title))
    return False
  print("[ok] %s" % (title))
  # Return success.
  return True


def main():
  """Run every gate in cost order and report the summary."""
  # Track the failures.
  failedSteps = []

  # STEP 1 — the repository governance check.
  if (not RunStep("Governance check", [sys.executable, "scripts/CheckRepo.py"])):
    failedSteps.append("governance")

  # STEP 2 — the catalog data regeneration check.
  if (not RunStep("Catalog data regeneration",
                  [sys.executable, "scripts/ExtractDatasetCatalog.py", "--source-root", "Dataset Sources", "--output",
                   "/tmp/runall/datasets.json"])):
    failedSteps.append("catalog extraction")
  else:
    # Compare the regenerated catalog and its script-tag twin against the committed copies.
    regenerated = Path("/tmp/runall/datasets.json").read_text(encoding="utf-8")
    committed = (REPO_ROOT / "Site" / "Assets" / "Data" / "datasets.json").read_text(encoding="utf-8")
    regeneratedTwin = Path("/tmp/runall/CatalogData.js").read_text(encoding="utf-8")
    committedTwin = (REPO_ROOT / "Site" / "Assets" / "Data" / "CatalogData.js").read_text(encoding="utf-8")
    if (regenerated != committed or regeneratedTwin != committedTwin):
      print("[FAIL] the committed catalog data is stale — run scripts/ExtractDatasetCatalog.py and commit the result")
      failedSteps.append("catalog freshness")
    else:
      print("[ok] the committed catalog data and its embedded twin match their sources")

  # STEP 3 — the dataset pages regeneration check.
  if (not RunStep("Dataset pages regeneration",
                  [sys.executable, "scripts/BuildDatasetPages.py", "--source-root", "Dataset Sources", "--catalog",
                   "/tmp/runall/datasets.json", "--output", "/tmp/runall/pages"])):
    failedSteps.append("page generation")
  else:
    # Compare every regenerated page against the committed copies.
    regeneratedPages = {path.name: path.read_text(encoding="utf-8") for path in
                        sorted(Path("/tmp/runall/pages").glob("*.html"))}
    committedPages = {path.name: path.read_text(encoding="utf-8") for path in
                      sorted((REPO_ROOT / "Site" / "Datasets").glob("*.html"))}
    if (regeneratedPages != committedPages):
      staleCount = sum(1 for name in regeneratedPages if
                       (name not in committedPages or committedPages[name] != regeneratedPages[name]))
      print("[FAIL] %d committed dataset pages are stale — run scripts/BuildDatasetPages.py and commit the result" % (
        staleCount))
      failedSteps.append("page freshness")
    else:
      print("[ok] the %d committed dataset pages match their sources" % (len(committedPages)))

  # STEP 3.5 — the coverage figure freshness check (the sidecar proves the chart's inputs are current).
  figureCheck = subprocess.run(
    [sys.executable, "scripts/MakeCoverageFigure.py", "--catalog", "/tmp/runall/datasets.json", "--output",
     "/tmp/runall/coverage-chart.png"])
  badgeCheck = subprocess.run([sys.executable, "scripts/MakeDocBadges.py", "--output-dir", "/tmp/runall/badges"])
  if (figureCheck.returncode != 0):
    failedSteps.append("coverage figure")
  else:
    sidecarRegenerated = Path("/tmp/runall/coverage-counts.json").read_text(encoding="utf-8")
    sidecarCommitted = (REPO_ROOT / "docs" / "_static" / "coverage-counts.json").read_text(encoding="utf-8")
    if (sidecarRegenerated != sidecarCommitted):
      print("[FAIL] the committed coverage figure is stale — run scripts/MakeCoverageFigure.py and commit the result")
      failedSteps.append("coverage freshness")
    else:
      print("[ok] the committed coverage figure matches its data")
  if (badgeCheck.returncode != 0):
    failedSteps.append("doc badges")
  else:
    badgesStale = []
    for (badgePath) in (sorted((REPO_ROOT / "docs" / "_static" / "badges").glob("*.svg"))):
      scratch = Path("/tmp/runall/badges") / badgePath.name
      if (not scratch.is_file() or scratch.read_text(encoding="utf-8") != badgePath.read_text(encoding="utf-8")):
        badgesStale.append(badgePath.name)
    scratchNames = sorted((p.name for p in Path("/tmp/runall/badges").glob("*.svg")))
    committedNames = sorted((p.name for p in (REPO_ROOT / "docs" / "_static" / "badges").glob("*.svg")))
    if (badgesStale or scratchNames != committedNames):
      print("[FAIL] the committed badge suite is stale — run scripts/MakeDocBadges.py and commit the result")
      failedSteps.append("doc badges")
    else:
      print("[ok] the %d-badge suite regenerates from the data" % (len(committedNames)))

  # STEP 4 — the sitemap regeneration check.
  if (not RunStep("Sitemap regeneration",
                  [sys.executable, "scripts/MakeSitemap.py", "--site-root", "Site", "--site-origin",
                   "https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/"])):
    failedSteps.append("sitemap")

  # STEP 5 — the site validation gate.
  if (not RunStep("Site validation gate", [sys.executable, "scripts/CheckSite.py", "--site-root", "Site"])):
    failedSteps.append("site gate")

  # STEP 6 (optional) — the documentation build with warnings as errors.
  if ("--with-docs" in sys.argv):
    # Install the pinned toolchain when it is missing.
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "docs/requirements.txt"], cwd=REPO_ROOT)
    if (not RunStep("Documentation build (-W)",
                    [sys.executable, "-m", "sphinx", "-W", "-b", "html", "docs", "docs/_build/html"])):
      failedSteps.append("docs build")

  # Report the summary.
  print("")
  print("=" * 70)
  if (failedSteps):
    print("SUITE: FAIL — %s" % (", ".join(failedSteps)))
    return 1
  print("SUITE: PASS — every gate is green")
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the suite and propagate its exit code.
  sys.exit(main())
