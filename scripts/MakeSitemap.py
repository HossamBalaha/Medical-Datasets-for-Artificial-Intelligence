#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt for the static site.

Encodes the Pages-kit lessons: the sitemap's `lastmod` tracks the real file content (a stale date is worse than none), the `Sitemap:` host in robots.txt must be the real deployment origin (the `/<repo-name>/` Pages subpath included), and both files are derived assets — generated from the file tree, never hand-maintained.

Usage:

    python scripts/MakeSitemap.py --site-root Site --site-origin https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/

Exit codes: 0 files written, 1 input failure.
"""

import argparse
import os
import sys
import time
from pathlib import Path
from xml.etree import ElementTree

# The extensions that constitute addressable pages for the sitemap.
PAGE_SUFFIXES = (".html",)
# The conventional directory-index names that map to the bare directory URL.
INDEX_NAMES = ("index.html",)
# The directories that never enter the sitemap.
EXCLUDED_NAMES = (".git", "__pycache__", "node_modules")


def CollectPageFiles(siteRoot):
  """Collect the sitemap-addressable files under the site root, in order."""
  # Prepare the page-file collector.
  pageFiles = []
  # Walk the site tree deterministically.
  for (filePath) in (sorted(siteRoot.rglob("*"))):
    # Only regular files enter the sitemap.
    if (not filePath.is_file()):
      continue
    # Skip the version-control internals and generated caches.
    if (any(part in (EXCLUDED_NAMES) for part in filePath.parts)):
      continue
    # Skip the error page — it must never be indexed.
    if (filePath.name == "404.html"):
      continue
    # Keep only the addressable page extensions.
    if (filePath.suffix.lower() in PAGE_SUFFIXES):
      pageFiles.append(filePath)
  # Return the collected page list.
  return pageFiles


def BuildPageUrl(siteRoot, pageFile, siteOrigin):
  """Convert one page file into its URL relative to the site origin."""
  # Compute the site-relative path with forward slashes.
  relativePath = pageFile.relative_to(siteRoot).as_posix()
  # The directory-index files collapse to the bare directory URL.
  if (relativePath in INDEX_NAMES):
    return siteOrigin.rstrip("/") + "/"
  # Plain HTML pages keep their path.
  return siteOrigin.rstrip("/") + "/" + relativePath


def BuildLastmodToken(pageFile):
  """Format a file's modification time as the W3C date token sitemap.xml expects."""
  # Read the file's modification time.
  modifiedTime = pageFile.stat().st_mtime
  # Format it as the ISO date token.
  return time.strftime("%Y-%m-%d", time.localtime(modifiedTime))


def RenderSitemap(pageEntries):
  """Render the sitemap.xml document body from (url, lastmod) entries."""
  # Create the root element with the sitemap namespace.
  rootElement = ElementTree.Element("urlset", {"xmlns": "http://www.sitemaps.org/schemas/sitemap/0.9"})
  # Append one entry element per page.
  for (pageUrl, lastmodToken) in (pageEntries):
    # Create the url element for this page.
    urlElement = ElementTree.SubElement(rootElement, "url")
    # Attach the location child element.
    ElementTree.SubElement(urlElement, "loc").text = pageUrl
    # Attach the last-modification child element.
    ElementTree.SubElement(urlElement, "lastmod").text = lastmodToken
  # Serialize the tree with an XML declaration.
  return ElementTree.tostring(rootElement, encoding="unicode", xml_declaration=True) + "\n"


def RenderRobots(sitemapUrl):
  """Render the robots.txt body with the sitemap pointer."""
  # Assemble the permissive policy plus the sitemap pointer.
  return "User-agent: *\nAllow: /\n\nSitemap: %s\n" % (sitemapUrl)


def main():
  """Scan the site root, render both files, and write them out."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Generate sitemap.xml and robots.txt for the static site.")
  # The site root is the directory holding the addressable pages.
  parser.add_argument("--site-root", dest="siteRoot", default=os.environ.get("SITE_ROOT"),
                      help="directory holding the site pages (env: SITE_ROOT)")
  # The site origin is the exact deployment origin (subpath included).
  parser.add_argument("--site-origin", dest="siteOrigin", required=True, help="e.g. https://user.github.io/repo/")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Guard against a missing site root argument and environment default.
  if (not args.siteRoot):
    print("[FAIL] no site root given — pass --site-root or set SITE_ROOT in the environment")
    return 1
  # Guard against a missing site root argument and environment default.
  if (not args.siteRoot):
    print("[FAIL] no site root given — pass --site-root or set SITE_ROOT in the environment")
    return 1
  # Resolve the site root once.
  siteRoot = Path(args.siteRoot).resolve()
  # Guard against a missing site root.
  if (not siteRoot.is_dir()):
    print("[FAIL] site root `%s` is not a directory" % (siteRoot))
    return 1
  # Collect the addressable page files.
  pageFiles = CollectPageFiles(siteRoot)
  # Guard against a page-less site.
  if (not pageFiles):
    print("[FAIL] no addressable pages under `%s` — refusing to write an empty sitemap" % (siteRoot))
    return 1
  # Build the (url, lastmod) entries in scan order.
  pageEntries = [(BuildPageUrl(siteRoot, pageFile, args.siteOrigin), BuildLastmodToken(pageFile)) for pageFile in
                 pageFiles]
  # Render the sitemap document.
  sitemapText = RenderSitemap(pageEntries)
  # Compute the canonical sitemap URL from the origin.
  sitemapUrl = args.siteOrigin.rstrip("/") + "/sitemap.xml"
  # Render the robots document.
  robotsText = RenderRobots(sitemapUrl)
  # Write both files into the site root.
  (siteRoot / "sitemap.xml").write_text(sitemapText, encoding="utf-8")
  (siteRoot / "robots.txt").write_text(robotsText, encoding="utf-8")
  # Report the generated surface.
  print("Pages:   %d" % (len(pageEntries)))
  print("Sitemap: %s" % (sitemapUrl))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
