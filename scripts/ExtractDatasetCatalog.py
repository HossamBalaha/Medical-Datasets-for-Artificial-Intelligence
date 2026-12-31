#!/usr/bin/env python3
"""Build the structured catalog data file for the dataset explorer.

The script reads the dataset Markdown sources under "Dataset Sources/" and emits "Site/Assets/Data/datasets.json" — the single data file the web catalog loads. Each record carries the catalog fields (anatomy, modality, tasks, classes) verified against the legacy index table when one exists, plus the rich metadata parsed from each Markdown page (format, image size, split, totals, citation).

Usage:

    python scripts/ExtractDatasetCatalog.py --source-root "Dataset Sources" --legacy-index scripts/LegacyCatalogTable.json --output "Site/Assets/Data/datasets.json"

Exit codes: 0 success, 1 input or reconciliation failure.
"""

import argparse
import os
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

# The metadata-table rows parsed from each Markdown source, keyed by the label text after the emoji.
METADATA_KEYS = {
  "Title"           : "Title",
  "Source"          : "SourceUrl",
  "Target Organ"    : "TargetOrgan",
  "Last Accessed"   : "LastAccessed",
  "Supported Tasks" : "SupportedTasks",
  "Image Size"      : "ImageSize",
  "Data Format"     : "DataFormat",
  "Demographics"    : "Demographics",
  "Train/Test Split": "TrainTestSplit",
  "Availability"    : "AvailabilityNote",
}
# The composition-table rows parsed from each Markdown source, keyed by the label text after the emoji.
COMPOSITION_KEYS = {
  "Total Images"    : "TotalImages",
  "Total Records"   : "TotalImages",
  "Total Videos"    : "TotalImages",
  "Total Size"      : "TotalSize",
  "Imaging Modality": "ImagingModality",
  "Color Format"    : "ColorFormat",
}


def NormalizeSlug(sourceName):
  """Convert a Markdown file name into the URL-safe page slug used by the site."""
  # Normalize unicode so the en-dash style dashes become their ASCII-safe form where possible.
  normalized = unicodedata.normalize("NFKC", sourceName)
  # Replace the dash variants the file names carry with the plain hyphen the slugs use.
  for (dash) in (["\u2013", "\u2014", "\u2212"]):
    normalized = normalized.replace(dash, "-")
  # Spell the ampersand out so the slug never needs URL escaping.
  normalized = normalized.replace("&", "And")
  # Drop the characters that force URL escaping in links and file paths.
  normalized = re.sub(r"['`,]", "", normalized)
  # Collapse any run of hyphens introduced by the replacements above.
  normalized = re.sub(r"-{2,}", "-", normalized)
  # Return the trimmed slug.
  return normalized.strip("-")


# Aliases for legacy table links that drifted from the Markdown source file names.
LEGACY_SLUG_ALIASES = {
  "CBCT-Liver-and-Liver-Tumor-Segmentation-CBCTLiTS": "CBCT-Liver-and-Liver-Tumor-Segmentation-Train-Data",
  "Rare-Neurological-Diseases-MRI-Curated"          : "Rare-Neurological-Diseases-MRI-Curated-Edition",
}


def StripMarkdown(value):
  """Strip the bold markers and surrounding whitespace from a Markdown table cell."""
  # Remove the bold wrapper and trim the remaining text.
  return value.replace("**", "").strip()


def ParseMarkdownPage(pagePath):
  """Parse one dataset Markdown source into its metadata dictionary."""
  # Read the page text once.
  pageText = pagePath.read_text(encoding="utf-8")
  # Prepare the record dictionary with the slug the page is served under.
  record = {"Slug": NormalizeSlug(pagePath.stem), "SourceFile": pagePath.name}
  # Extract the first heading line as the display title when present.
  headingMatch = re.search(r"^###\s+(.+)$", pageText, flags=re.MULTILINE)
  if (headingMatch):
    record["Heading"] = headingMatch.group(1).strip()
  # Extract the study line that follows the heading on most pages.
  studyMatch = re.search(r"^\*\*Study\*\*:\s*(.+)$", pageText, flags=re.MULTILINE)
  if (studyMatch):
    record["Study"] = studyMatch.group(1).strip()
  # Parse every Markdown table row of the form "| **label** | value |" across the page.
  for (boldCell, valueCell) in re.findall(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*([^|]+)\|", pageText, flags=re.MULTILINE):
    # Normalize the label by dropping the emoji and other non-word decorations.
    cleanLabel = re.sub(r"[^\w/&\s-]", "", boldCell).strip()
    # Store the metadata row when the label is one of the known keys.
    if (cleanLabel in METADATA_KEYS):
      record[METADATA_KEYS[cleanLabel]] = StripMarkdown(valueCell)
    # Store the composition row when the label is one of the known keys.
    if (cleanLabel in COMPOSITION_KEYS):
      record[COMPOSITION_KEYS[cleanLabel]] = StripMarkdown(valueCell)
  # Extract the BibTeX citation block when the page carries one.
  citationMatch = re.search(r"```bibtex\s*(.+?)```", pageText, flags=re.DOTALL)
  if (citationMatch):
    record["Bibtex"] = citationMatch.group(1).strip()
  # Return the parsed record.
  return record


def ParseLegacyTable(legacySourcePath):
  """Read the legacy catalog table rows into slug-keyed dictionaries for reconciliation.

  The reconciliation source ships two forms: the committed `scripts/LegacyCatalogTable.json`
  (the exported legacy rows — the repository's self-contained form) or the historical
  `index.html` page itself. Both carry the same row dictionary shape.
  """
  # The committed JSON form reads directly.
  if (legacySourcePath.suffix.lower() == ".json"):
    return json.loads(legacySourcePath.read_text(encoding="utf-8"))
  # Read the legacy page text once.
  legacyText = legacySourcePath.read_text(encoding="utf-8")
  # Isolate the table body so only data rows are matched.
  bodyMatch = re.search(r"<tbody>(.*?)</tbody>", legacyText, flags=re.DOTALL)
  if (not bodyMatch):
    return {}
  # Prepare the row collector.
  legacyRows = {}
  # Match every data row of the table.
  for (rowMatch) in re.finditer(r"<tr>(.*?)</tr>", bodyMatch.group(1), flags=re.DOTALL):
    # Capture the row cells once.
    rowHtml = rowMatch.group(1)
    # Extract the dataset page link (the href defines the legacy slug).
    linkMatch = re.search(r'href="datasets/([^"]+)"[^>]*>(.*?)</a>', rowHtml, flags=re.DOTALL)
    if (not linkMatch):
      continue
    # Normalize the legacy slug and resolve the alias table's correction.
    legacySlug = NormalizeSlug(linkMatch.group(1))
    slug = LEGACY_SLUG_ALIASES.get(legacySlug, legacySlug)
    # Extract the row label with its leading emoji icon.
    rowLabel = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", linkMatch.group(2))).strip()
    # Split the icon from the name.
    icon, _, name = rowLabel.partition(" ")
    # Extract both abbreviation cells (anatomy first, modality second) with their tooltip titles.
    abbreviationMatches = re.findall(r'<abbr title="([^"]+)">([^<]*)</abbr>', rowHtml)
    anatomyTitle = abbreviationMatches[0][0] if (abbreviationMatches) else ""
    anatomyLabel = abbreviationMatches[0][1].strip() if (abbreviationMatches) else ""
    anatomyIcon, _, anatomyName = anatomyLabel.partition(" ")
    modalityTitle = abbreviationMatches[1][0] if (len(abbreviationMatches) > 1) else ""
    modalityLabel = abbreviationMatches[1][1].strip() if (len(abbreviationMatches) > 1) else ""
    modalityIcon, _, modalityName = modalityLabel.partition(" ")
    # Extract the raw cells in column order: number, dataset, anatomy, modality, classification, segmentation, others, classes, last accessed, source.
    cells = re.findall(r"<td[^>]*>(.*?)</td>", rowHtml, flags=re.DOTALL)
    # Derive the classification and segmentation support from their dedicated columns.
    hasClassification = (len(cells) > 4) and ('class="check-yes"' in cells[4])
    hasSegmentation = (len(cells) > 5) and ('class="check-yes"' in cells[5])
    # Flatten the textual cells for the remaining columns.
    plainCells = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", cell)).strip() for cell in cells]
    # Extract the source URL of the dataset (the href precedes the class attribute in the legacy markup).
    sourceMatch = re.search(r'<a[^>]*href="([^"]+)"[^>]*class="source-link"', rowHtml) or re.search(
      r'class="source-link"[^>]*href="([^"]+)"', rowHtml)
    sourceUrl = sourceMatch.group(1) if (sourceMatch) else ""
    # Assemble the legacy row record.
    legacyRows[slug] = {
      "LegacyName"       : name.strip(),
      "LegacyIcon"       : icon.strip(),
      "AnatomyIcon"      : anatomyIcon.strip(),
      "AnatomyName"      : anatomyName.strip(),
      "AnatomyTitle"     : anatomyTitle,
      "ModalityIcon"     : modalityIcon.strip(),
      "ModalityName"     : modalityName.strip(),
      "ModalityTitle"    : modalityTitle,
      "HasClassification": hasClassification,
      "HasSegmentation"  : hasSegmentation,
      "Classes"          : plainCells[7] if (len(plainCells) > 7) else "",
      "OtherTasks"       : plainCells[6] if (len(plainCells) > 6) else "",
      "LastAccessed"     : plainCells[8] if (len(plainCells) > 8) else "",
      "SourceUrl"        : sourceUrl,
    }
  # Return the slug-keyed legacy rows.
  return legacyRows


def CleanTaskToken(rawToken):
  """Clean one raw supported-tasks token into a canonical task name."""
  # Strip the decorative emoji and modifier characters from the start of the token.
  cleaned = rawToken.strip()
  while (cleaned and (ord(cleaned[0]) > 0x2000 or cleaned[0].isspace())):
    cleaned = cleaned[1:]
  # Drop the parenthetical qualifier that carries detail but not a distinct task.
  cleaned = re.sub(r"\s*\([^)]*\)$", "", cleaned).strip()
  # Apply the rule-based canonical mapping in specificity order.
  if ("Survival" in cleaned):
    return "Survival Analysis"
  if ("Time-Series" in cleaned):
    return "Time-Series"
  if ("Retrieval" in cleaned):
    return "Retrieval"
  if ("Clustering" in cleaned):
    return "Clustering"
  if ("Super-Resolution" in cleaned):
    return "Super-Resolution"
  if ("Translation" in cleaned or "Style Transfer" in cleaned):
    return "Image Translation"
  if ("Feature Extraction" in cleaned):
    return "Feature Extraction"
  if (
    "OCR" in cleaned or "NER" in cleaned or "Named Entity Recognition" in cleaned or "Table Extraction" in cleaned or "Extraction" == cleaned):
    return "Text Extraction (OCR)"
  if ("Localization" in cleaned or "ROI Annotation" in cleaned):
    return "Localization"
  if ("Detection" in cleaned or "Video Analysis" in cleaned):
    return "Detection"
  if ("Segmentation" in cleaned):
    return "Segmentation"
  if ("Grading" in cleaned or "Staging" in cleaned or "Dysplasia" in cleaned):
    return "Grading"
  if ("Regression" in cleaned or "Prediction" in cleaned):
    return "Regression"
  if ("Fusion" in cleaned):
    return "Multimodal Fusion"
  if ("Multi-label" in cleaned):
    return "Multi-label Classification"
  if ("Multiclass" in cleaned or "Multi-class" in cleaned):
    return "Multiclass Classification"
  if ("Subtyping" in cleaned):
    return "Multiclass Classification"
  if ("Binary" in cleaned):
    return "Binary Classification"
  if ("Ordinal" in cleaned):
    return "Ordinal Classification"
  if ("Classification" in cleaned or "Phenotyping" in cleaned):
    return "Classification"
  # Return the cleaned token when no rule matched.
  return cleaned


def DeriveTaskList(record, legacyRow):
  """Derive the normalized task list for a record from its supported-tasks text and legacy flags."""
  # Collect the task tokens found in the supported-tasks field.
  taskTokens = []
  supportedText = record.get("SupportedTasks", "")
  if (supportedText):
    # Split the supported-tasks text on comma boundaries before cleaning each token.
    for (rawToken) in ([part.strip() for part in supportedText.split(",")]):
      # Clean and canonicalize the token.
      taskTokens.append(CleanTaskToken(rawToken))
  # Fall back to the legacy flags when the source text carries no tasks.
  if (legacyRow):
    if (legacyRow["HasClassification"] and not any(("Classification" in token) for token in taskTokens)):
      taskTokens.append("Classification")
    if (legacyRow["HasSegmentation"] and "Segmentation" not in taskTokens):
      taskTokens.append("Segmentation")
    # Add the extra task noted in the legacy "Others" column through the same cleaner.
    otherTask = legacyRow.get("OtherTasks", "")
    if (otherTask and otherTask != "-"):
      taskTokens.append(CleanTaskToken(otherTask))
  # De-duplicate while keeping the first-seen order.
  seen = set()
  ordered = [token for token in taskTokens if (not (token in seen or seen.add(token)))]
  # Return the ordered task list.
  return ordered


def DeriveClassType(classesText):
  """Derive the normalized class-type token from the legacy classes cell."""
  # Normalize the classes text to a compact comparable form.
  compact = classesText.strip()
  # Map the known phrasings to their canonical tokens.
  if (compact.startswith("Binary")):
    return "Binary"
  if (compact.startswith("Multi-label")):
    return "Multi-label"
  if (compact.startswith("Ordinal")):
    return "Ordinal"
  if (compact.startswith("Time-Series")):
    return "Time-Series"
  if (compact.startswith("Multiclass")):
    return "Multiclass"
  # Graded and staged class enumerations are ordinal scales in nature.
  if (re.search(r"\b(Grade|Grades|Stages|Staging)\b", compact)):
    return "Ordinal"
  # Explicit enumerated class lists with a count prefix are multiclass problems.
  if (re.match(r"^\d+\s+(Classes|Types|Tissue Types|Findings|GI Findings)", compact)):
    return "Multiclass"
  # Comma-separated category enumerations without an order are multiclass problems.
  if (compact.count(",") >= 2 and not (compact.startswith("Paired"))):
    return "Multiclass"
  # Return the Other bucket when no known phrasing matches; the raw text stays in the Classes field.
  return "Other" if (compact) else "Unspecified"


def main():
  """Parse the sources and the legacy table, reconcile them, and write the catalog data file."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Build the structured catalog data file for the dataset explorer.")
  # The directory holding the dataset Markdown sources.
  parser.add_argument("--source-root", dest="sourceRoot", default=os.environ.get("DATASET_SOURCES", "Dataset Sources"),
                      help="directory holding the dataset Markdown sources (env: DATASET_SOURCES)")
  # The legacy catalog page used for reconciliation.
  parser.add_argument("--legacy-index", dest="legacyIndex", default="scripts/LegacyCatalogTable.json",
                      help="the legacy catalog table (the committed JSON or the historical index.html)")
  # The output JSON path.
  parser.add_argument("--output", dest="output", default="Site/Assets/Data/datasets.json",
                      help="output datasets.json path")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Resolve the source root.
  sourceRoot = Path(args.sourceRoot)
  # Guard against a missing source root.
  if (not sourceRoot.is_dir()):
    print("[FAIL] source root `%s` is not a directory" % (sourceRoot))
    return 1
  # Parse the legacy table when provided.
  legacyRows = ParseLegacyTable(Path(args.legacyIndex)) if (args.legacyIndex) else {}
  # Parse every Markdown source in file-name order.
  sourcePages = sorted(sourceRoot.glob("*.md"))
  # Guard against an empty source set.
  if (not sourcePages):
    print("[FAIL] no Markdown sources under `%s`" % (sourceRoot))
    return 1
  # Prepare the catalog records list.
  records = []
  # Track the slugs already seen to catch duplicates.
  seenSlugs = set()
  # Build one record per source page.
  for (pagePath) in (sourcePages):
    # Parse the Markdown page.
    record = ParseMarkdownPage(pagePath)
    # Guard against duplicate slugs.
    if (record["Slug"] in seenSlugs):
      print("[FAIL] duplicate slug `%s` from `%s`" % (record["Slug"], pagePath.name))
      return 1
    seenSlugs.add(record["Slug"])
    # Separate the descriptive source notes from the real source URLs.
    sourceUrl = record.get("SourceUrl", "")
    if (sourceUrl and not sourceUrl.lower().startswith(("http://", "https://"))):
      record["SourceNote"] = sourceUrl
      record["SourceUrl"] = ""
    # Attach the legacy row when one matches.
    legacyRow = legacyRows.get(record["Slug"], None)
    # Merge the legacy catalog fields into the record.
    if (legacyRow):
      record["CatalogIcon"] = legacyRow["LegacyIcon"]
      record["CatalogName"] = legacyRow["LegacyName"]
      record["Anatomy"] = {"Icon" : legacyRow["AnatomyIcon"], "Label": legacyRow["AnatomyName"],
                           "Title": legacyRow["AnatomyTitle"]}
      record["Modality"] = {"Icon" : legacyRow["ModalityIcon"], "Label": legacyRow["ModalityName"],
                            "Title": legacyRow["ModalityTitle"]}
      record["Classes"] = legacyRow["Classes"]
      record["ClassType"] = DeriveClassType(legacyRow["Classes"])
      # Fill an empty or missing source URL from the legacy row.
      record["SourceUrl"] = record.get("SourceUrl") or legacyRow["SourceUrl"]
    else:
      # Fall back to source-only values for pages the legacy table never listed.
      record["CatalogIcon"] = ""
      record["CatalogName"] = record.get("Title", record["Slug"].replace("-", " "))
      record["Anatomy"] = {"Icon": "", "Label": record.get("TargetOrgan", ""), "Title": record.get("TargetOrgan", "")}
      record["Modality"] = {"Icon" : "", "Label": record.get("ImagingModality", ""),
                            "Title": record.get("ImagingModality", "")}
      record["Classes"] = ""
      record["ClassType"] = "Unspecified"
      record["SourceUrl"] = record.get("SourceUrl", "")
    # Prefer the source page's last-accessed date over the legacy cell.
    record["LastAccessed"] = record.get("LastAccessed") or (legacyRow or {}).get("LastAccessed", "")
    # Derive the normalized task list.
    record["Tasks"] = DeriveTaskList(record, legacyRow)
    # Derive the source host for grouping and badges.
    try:
      record["SourceHost"] = urlparse(record["SourceUrl"]).netloc.replace("www.", "")
    except Exception:
      record["SourceHost"] = ""
    # Drop the raw parser helper fields from the final record.
    for (helperKey) in (["Heading", "SourceFile"]):
      record.pop(helperKey, None)
    # Append the assembled record.
    records.append(record)
  # Report the reconciliation outcome.
  matchedSlugs = {record["Slug"] for record in records}
  unmatchedLegacy = [slug for slug in legacyRows if (slug not in matchedSlugs)]
  if (unmatchedLegacy):
    print("[WARN] legacy rows without a Markdown source: %s" % (", ".join(sorted(unmatchedLegacy))))
  # Sort the records alphabetically by catalog name for a stable data file.
  records.sort(key=lambda record: record.get("CatalogName", "").lower())
  # Ensure the output directory exists.
  outputPath = Path(args.output)
  outputPath.parent.mkdir(parents=True, exist_ok=True)
  # Serialize the payload once so the JSON file and its script-tag twin carry identical content.
  payloadJson = json.dumps({"Datasets": records}, ensure_ascii=False, indent=2)
  # Write the catalog data file with stable formatting.
  outputPath.write_text(payloadJson + "\n", encoding="utf-8")
  # Write the script-tag twin the application reads when opened from the file system (where fetch is blocked).
  twinPath = outputPath.parent / "CatalogData.js"
  twinPath.write_text(
    "// The embedded catalog data — the script-tag twin of datasets.json, generated by the same run.\n// Browsers block fetch on file:// origins, so the application reads this payload first.\n\"use strict\";\nwindow.CatalogData = " + payloadJson + ";\n",
    encoding="utf-8")
  # Report the extraction summary.
  print("Sources parsed:  %d" % (len(sourcePages)))
  print("Legacy rows:    %d" % (len(legacyRows)))
  print("Records merged: %d" % (len(records)))
  print("Records with citation blocks: %d" % (sum(1 for record in records if (record.get("Bibtex")))))
  print("Records with source URLs:    %d" % (sum(1 for record in records if (record.get("SourceUrl")))))
  print("Output written: %s" % (outputPath))
  print("Twin written:    %s" % (outputPath.parent / "CatalogData.js"))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
