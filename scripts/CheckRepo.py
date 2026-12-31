#!/usr/bin/env python3
"""The repository governance check run in CI.

Catches the two silent-killer classes before they strand a push: a workflow that never runs (invalid YAML) and a missing governance file. The gate also verifies no bytecode or editor residue is tracked and no placeholder text leaked into the governance set.

Usage:

    python scripts/CheckRepo.py

Exit codes: 0 all checks pass, 1 a check failed.
Requires: pyyaml.
"""

import re
import sys
from pathlib import Path

try:
  import yaml
except ImportError:
  print("[FAIL] PyYAML is required: pip install PyYAML")
  sys.exit(1)

# The governance files a public release must carry.
REQUIRED_FILES = [
  "README.md", "CHANGELOG.md", "KNOWN-ISSUES.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "SUPPORT.md",
  "DISCLAIMER.md", "IP_NOTICE.md", "ATTRIBUTION.md", "FEATURE-MATRIX.md", "CITATION.cff", "LICENSE", ".gitignore",
  ".env.example", ".readthedocs.yaml",
  ".github/FUNDING.yml", ".github/dependabot.yml", ".github/CODEOWNERS", ".github/SECURITY-INSIGHTS.yml",
  ".github/ISSUE_TEMPLATE/config.yml", ".github/ISSUE_TEMPLATE/DatasetReport.yml",
  ".github/ISSUE_TEMPLATE/SiteIssue.yml",
  "docs/conf.py", "docs/index.md", "docs/getting-started.md", "docs/requirements.txt",
  "scripts/ExtractDatasetCatalog.py", "scripts/BuildDatasetPages.py", "scripts/MakeBrandAssets.py",
  "scripts/MakeCoverageFigure.py", "scripts/MakeSitemap.py", "scripts/CheckSite.py", "scripts/CheckRepo.py",
  "scripts/BuildReleaseArchive.py", "scripts/RunAllChecks.py", "scripts/LegacyCatalogTable.json",
  "docs/_static/coverage-chart.png", "docs/_static/coverage-counts.json", "docs/_static/badges/datasets.svg",
  "docs/_static/badges/modalities.svg", "docs/_static/badges/anatomies.svg", "docs/_static/badges/task-types.svg",
  "docs/_static/badges/source-hosts.svg", "docs/_static/badges/citations.svg", "docs/_static/badges/dataset-pages.svg",
  "docs/_static/badges/updated.svg", "docs/_static/badges/license.svg", "docs/_static/badges/docs.svg",
  "Site/Assets/Data/CatalogData.js",
  "Dataset Sources", "Site/index.html",
]
# The placeholder tokens no governance file may carry.
PLACEHOLDER_PATTERNS = ["XXX", "TODO", "TBD", "[Insert ", "Lorem ipsum", "placeholder text"]
# The files the placeholder scan covers.
PLACEHOLDER_SCAN_FILES = ["README.md", "CHANGELOG.md", "KNOWN-ISSUES.md", "CONTRIBUTING.md", "SECURITY.md",
                          "SUPPORT.md", "DISCLAIMER.md", "IP_NOTICE.md", "ATTRIBUTION.md", "FEATURE-MATRIX.md",
                          "CITATION.cff"]


def main():
  """Run every governance check and report the outcome."""
  # Resolve the repository root as this script's parent directory.
  repoRoot = Path(__file__).resolve().parent.parent
  # Collect the failures as the gate runs.
  failures = []

  # CHECK 1 — the required files exist.
  for (requiredFile) in (REQUIRED_FILES):
    if (not (repoRoot / requiredFile).exists()):
      failures.append("required file missing: %s" % (requiredFile))
  print("[check] required files: %s" % (
    "FAIL" if (any("required file" in failure for failure in failures)) else "ok (%d paths)" % (len(REQUIRED_FILES))))

  # CHECK 2 — every workflow parses as YAML (an invalid workflow silently never runs).
  workflowFiles = sorted((repoRoot / ".github" / "workflows").glob("*.yml"))
  for (workflowFile) in (workflowFiles):
    try:
      yaml.safe_load(workflowFile.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
      failures.append("workflow does not parse: %s (%s)" % (workflowFile.name, error))
  # The other configuration YAMLs parse too.
  for (configFile) in ([".github/dependabot.yml", ".github/FUNDING.yml", ".github/SECURITY-INSIGHTS.yml",
                        ".github/ISSUE_TEMPLATE/config.yml", ".github/ISSUE_TEMPLATE/DatasetReport.yml",
                        ".github/ISSUE_TEMPLATE/SiteIssue.yml", "CITATION.cff"]):
    try:
      yaml.safe_load((repoRoot / configFile).read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
      failures.append("configuration does not parse: %s (%s)" % (configFile, error))
  print("[check] workflow and configuration YAML: %s" % (
    "FAIL" if (any("does not parse" in failure for failure in failures)) else "ok (%d workflows)" % (
      len(workflowFiles))))

  # CHECK 3 — every workflow's branch list includes the default branch and carries a dispatch escape hatch.
  for (workflowFile) in (workflowFiles):
    workflowText = workflowFile.read_text(encoding="utf-8")
    # The tag-triggered and scheduled workflows have no branch filter by design.
    if ("branches:" in workflowText):
      if ("main" not in workflowText):
        failures.append("workflow never runs on the default branch: %s" % (workflowFile.name))
    if ("workflow_dispatch" not in workflowText):
      failures.append("workflow carries no manual dispatch escape hatch: %s" % (workflowFile.name))
  print("[check] workflow triggers: %s" % (
    "FAIL" if (any(("workflow" in failure and "parse" not in failure) for failure in failures)) else "ok"))

  # CHECK 4 — no bytecode, caches, or editor residue is tracked.
  for (excluded) in (["__pycache__", ".pyc", ".idea", ".vscode", "node_modules", ".DS_Store"]):
    if (list(repoRoot.rglob(excluded))):
      failures.append("tracked residue: %s" % (excluded))
  print("[check] repository residue: %s" % ("FAIL" if (any("residue" in failure for failure in failures)) else "ok"))

  # CHECK 5 — no placeholder text leaked into the governance set.
  for (scanFile) in (PLACEHOLDER_SCAN_FILES):
    scanText = (repoRoot / scanFile).read_text(encoding="utf-8") if ((repoRoot / scanFile).is_file()) else ""
    for (pattern) in (PLACEHOLDER_PATTERNS):
      if (pattern.lower() in scanText.lower()):
        failures.append("placeholder `%s` found in %s" % (pattern, scanFile))
  print("[check] placeholder scan: %s" % ("FAIL" if (any("placeholder" in failure for failure in failures)) else "ok"))

  # CHECK 6 — the governance pairs agree.
  pairsText = (repoRoot / ".github" / "ISSUE_TEMPLATE" / "config.yml").read_text(encoding="utf-8") + (
      repoRoot / "SECURITY.md").read_text(encoding="utf-8")
  if ("h3ossam@gmail.com" not in pairsText):
    failures.append("the security pair disagrees: the issue routing and SECURITY.md must name the same email")
  fundingText = (repoRoot / ".github" / "FUNDING.yml").read_text(encoding="utf-8") + (repoRoot / "README.md").read_text(
    encoding="utf-8")
  if ("hossammbalaha" not in fundingText):
    failures.append("the funding pair disagrees: FUNDING.yml and the README badge must name the same destination")
  print(
    "[check] governance pairs: %s" % ("FAIL" if (any("pair disagrees" in failure for failure in failures)) else "ok"))

  # CHECK 7 — the version surfaces agree where they meet the reader: the citation and the changelog share one version; the application stays version-free.
  cffText = (repoRoot / "CITATION.cff").read_text(encoding="utf-8")
  changelogText = (repoRoot / "CHANGELOG.md").read_text(encoding="utf-8")
  versionMatch = re.search(r'^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?', cffText, re.MULTILINE)
  if (not versionMatch):
    failures.append("CITATION.cff carries no parseable version")
  else:
    # The changelog's newest version heading must carry the same version.
    newest = re.search(r'^## \[([0-9]+\.[0-9]+\.[0-9]+)\]', changelogText, re.MULTILINE)
    if (not newest):
      failures.append("the changelog carries no version-numbered heading")
    elif (newest.group(1) != versionMatch.group(1)):
      failures.append(
        "the changelog's newest heading carries version %s but CITATION.cff carries %s" % (newest.group(1),
                                                                                           versionMatch.group(1)))
  swText = (repoRoot / "Site" / "sw.js").read_text(encoding="utf-8")
  if (re.search(r'medical-datasets-v[0-9]', swText)):
    failures.append("the service worker cache name carries a version number")
  sharedText = (repoRoot / "Site" / "Assets" / "Js" / "Shared.js").read_text(encoding="utf-8")
  if (re.search(r'"Version"\s*:', sharedText)):
    failures.append("the application's SiteMeta carries a version key")
  indexText = (repoRoot / "Site" / "index.html").read_text(encoding="utf-8")
  if (re.search(r'>\s*Version [0-9]', indexText)):
    failures.append("the catalog footer carries a version chip")
  # The citation's release date must still appear in the changelog (the dated anchor both share).
  dateMatch = re.search(r'^date-released:\s*"?([0-9]{4}-[0-9]{2}-[0-9]{2})"?', cffText, re.MULTILINE)
  if (dateMatch and (dateMatch.group(1) not in changelogText)):
    failures.append("CITATION.cff's date-released does not appear in the changelog")
  print("[check] version agreement: %s" % ("FAIL" if (any("version" in failure for failure in failures)) else "ok"))

  # Report the summary.
  if (failures):
    print("")
    print("REPO GATE: FAIL")
    for (failure) in (failures):
      print("  - %s" % (failure))
    return 1
  print("")
  print("REPO GATE: PASS")
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the gate and propagate its exit code.
  sys.exit(main())
