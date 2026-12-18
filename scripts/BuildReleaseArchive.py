#!/usr/bin/env python3
"""Clean release-archive builder.

Packages the project tree into a dated, reproducible ZIP with a SHA-256 checksum file — the same discipline the Release workflow enforces at tag time, available locally at any time. The exclusion list encodes the delivery protocol directly: no `__pycache__`, no `node_modules`, no `.git` internals, no stale builds, no agent scratch directories, and no OS junk ride along in a release artifact.

Two runs of the same tree build byte-identical archives: the ZipInfo timestamps are fixed, the manifest carries no wall-clock lines, and the file order is deterministic.

The output name follows the archive naming contract: `[ProjectName]_[TaskName]_YYYY-MM-DD_HHMM.zip`.

Usage (from the repository root):

    python scripts/BuildReleaseArchive.py --project-name MedicalDatasets --task-name Release --output-directory dist

Exit codes: 0 archive written, 1 input failure.
Requires: nothing beyond the standard library.
"""

import argparse
import hashlib
import sys
import time
import zipfile
from pathlib import Path


# Directory names that must never ride along in a release archive.
EXCLUDED_DIRECTORY_NAMES = (".git", ".idea", ".vscode", "__pycache__", "node_modules", ".pytest_cache", ".venv", "venv", "target", "agents", "dist", "docs/_build")
# File-name patterns that must never ride along in a release archive.
EXCLUDED_FILE_SUFFIXES = (".pyc", ".pyo", ".log", ".tmp", ".DS_Store", ".class")
# Root-level files that are session-local rather than releasable content.
EXCLUDED_FILE_NAMES = (".env", "VERIFICATION_REPORT.md")


def BuildExclusionPredicate():
  """Return a predicate deciding whether a path is excluded from the archive."""
  # Define the closure that answers the exclusion question for one path.
  def IsExcluded(relativePath):
    # Skip anything inside an excluded directory at any depth.
    if (any(part in EXCLUDED_DIRECTORY_NAMES for part in relativePath.parts)):
      return True
    # Skip files with excluded suffixes.
    if (relativePath.suffix.lower() in EXCLUDED_FILE_SUFFIXES):
      return True
    # Skip session-local root files only (nested .env templates stay packaged).
    if (relativePath.name in EXCLUDED_FILE_NAMES and (len(relativePath.parts) == 1)):
      return True
    # Everything else ships.
    return False
  # Return the predicate for the collector.
  return IsExcluded


def CollectArchiveFiles(repoRoot):
  """Collect the relative paths that belong in the clean archive."""
  # Prepare the relative-path collector.
  relativePaths = []
  # Build the exclusion predicate once.
  isExcluded = BuildExclusionPredicate()
  # Walk the repository tree deterministically.
  for (filePath) in (sorted(repoRoot.rglob("*"))):
    # Only regular files are packaged.
    if (not filePath.is_file()):
      continue
    # Compute the repository-relative path with forward slashes only.
    relativePath = Path(filePath.relative_to(repoRoot).as_posix())
    # Apply the exclusion predicate.
    if (isExcluded(relativePath)):
      continue
    # Keep the file for the archive.
    relativePaths.append(relativePath)
  # Return the complete, sorted pack list.
  return relativePaths


def ComputeTimestampToken():
  """Format the current local time as the YYYY-MM-DD_HHMM naming token."""
  # Read the current local time once.
  return time.strftime("%Y-%m-%d_%H%M")


def WriteDeterministicArchive(archivePath, repoRoot, relativePaths):
  """Write the archive with fixed ZipInfo timestamps and a deterministic file order."""
  # Open the archive for writing.
  with (zipfile.ZipFile(archivePath, "w", zipfile.ZIP_DEFLATED)) as archive:
    # Write every collected file in its sorted order.
    for (relativePath) in (relativePaths):
      # Read the file's bytes once.
      fileBytes = (repoRoot / relativePath).read_bytes()
      # Build a ZipInfo with a fixed timestamp so two runs of the same tree match byte for byte.
      info = zipfile.ZipInfo(relativePath.as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
      info.compress_type = zipfile.ZIP_DEFLATED
      info.external_attr = 0o644 << 16
      # Write the entry.
      archive.writestr(info, fileBytes)
  # Return the archive path.
  return archivePath


def ComputeChecksum(archivePath):
  """Compute the SHA-256 digest of the written archive."""
  # Prepare the hasher.
  hasher = hashlib.sha256()
  # Feed the archive's bytes through it.
  hasher.update(archivePath.read_bytes())
  # Return the hex digest.
  return hasher.hexdigest()


def main():
  """Collect the release files and write the deterministic archive with its checksum sidecar."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Build the clean, deterministic release archive.")
  # The project name for the archive naming contract.
  parser.add_argument("--project-name", dest="projectName", default="MedicalDatasets", help="the project name for the archive file name")
  # The task name for the archive naming contract.
  parser.add_argument("--task-name", dest="taskName", default="Release", help="the task name for the archive file name")
  # The output directory for the archive.
  parser.add_argument("--output-directory", dest="outputDirectory", default="dist", help="the directory the archive is written into")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Resolve the repository root as this script's parent directory.
  repoRoot = Path(__file__).resolve().parent.parent
  # Resolve the output directory.
  outputDirectory = Path(args.outputDirectory).resolve()
  outputDirectory.mkdir(parents=True, exist_ok=True)
  # Collect the release file list.
  relativePaths = CollectArchiveFiles(repoRoot)
  # Guard against an empty pack list.
  if (not relativePaths):
    print("[FAIL] the archive pack list is empty")
    return 1
  # Compose the archive name from the naming contract.
  archiveName = "%s_%s_%s.zip" % (args.projectName, args.taskName, ComputeTimestampToken())
  archivePath = outputDirectory / archiveName
  # Write the deterministic archive.
  WriteDeterministicArchive(archivePath, repoRoot, relativePaths)
  # Compute and write the checksum sidecar.
  checksum = ComputeChecksum(archivePath)
  sidecarPath = outputDirectory / (archiveName + ".sha256")
  sidecarPath.write_text("%s  %s\n" % (checksum, archiveName), encoding="utf-8")
  # Report the outcome.
  print("Archive:  %s" % (archivePath))
  print("Files:    %d" % (len(relativePaths)))
  print("SHA-256:  %s" % (checksum))
  print("Sidecar:  %s" % (sidecarPath))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the builder and propagate its exit code.
  sys.exit(main())
