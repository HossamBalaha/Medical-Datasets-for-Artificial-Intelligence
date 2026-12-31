#!/usr/bin/env python3
"""The site validation gate for the static catalog.

Encodes the Pages-kit lessons: fail the deploy loudly instead of shipping a broken page. The gate verifies the entrypoint exists, every referenced local asset resolves, every catalog record has its generated page and every page its record, the sitemap covers every page, no mixed-content http references ride along, the service worker carries its cache-name line in the expected shape, and the webmanifest's icons all exist.

Usage:

    python scripts/CheckSite.py --site-root Site

Exit codes: 0 all checks pass, 1 input failure, 2 a check failed.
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
from xml.etree import ElementTree


# The files every valid site bundle must carry.
REQUIRED_FILES = ["index.html", "404.html", "robots.txt", "sitemap.xml", "site.webmanifest", "browserconfig.xml", "sw.js", ".nojekyll", "Assets/Data/datasets.json", "Assets/Data/CatalogData.js", "Assets/Js/App.js", "Assets/Js/Shared.js", "Assets/Js/Page.js", "Assets/Js/Theme.js", "Assets/Js/FrameBuster.js", "Assets/Css/App.css", "Assets/logo.svg"]
# The favicon suite entries the head references.
REQUIRED_ICONS = ["favicon.ico", "favicon-16x16.png", "favicon-32x32.png", "favicon-96x96.png", "apple-touch-icon.png", "android-chrome-192x192.png", "android-chrome-512x512.png", "maskable-192x192.png", "maskable-512x512.png", "mstile-150x150.png", "og-image.png", "logo-512.png"]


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


def CollectLocalReferences(htmlText):
  """Collect the local (site-relative) href and src references an HTML page carries."""
  # Match every href and src attribute value.
  rawReferences = re.findall(r'(?:href|src)="([^"#]+)"', htmlText)
  # Keep only the relative references; absolute URLs, mailto, and data URIs are external.
  localReferences = []
  for (reference) in (rawReferences):
    # Skip the external and special schemes.
    if (reference.startswith(("http://", "https://", "mailto:", "data:", "#", "../index.html#"))):
      continue
    # The JSON-LD script blocks carry no asset references but may carry type attributes; keep plain paths only.
    if (not re.match(r"^[A-Za-z0-9._/-]+$", reference)):
      continue
    # Keep the local reference.
    localReferences.append(reference)
  # Return the deduplicated reference list.
  return sorted(set(localReferences))


def main():
  """Run every site validation check and report the outcome."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="The site validation gate for the static catalog.")
  # The site root is the directory holding the deployed tree.
  parser.add_argument("--site-root", dest="siteRoot", default=os.environ.get("SITE_ROOT"), help="the deployed site directory (env: SITE_ROOT)")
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
  # Collect the failures as the gate runs.
  failures = []

  # CHECK 1 — the required files exist.
  for (requiredFile) in (REQUIRED_FILES):
    if (not (siteRoot / requiredFile).is_file()):
      failures.append("required file missing: %s" % (requiredFile))
  # The favicon suite entries.
  for (iconFile) in (REQUIRED_ICONS):
    if (not (siteRoot / "Assets" / "Icons" / iconFile).is_file()):
      failures.append("favicon suite file missing: Assets/Icons/%s" % (iconFile))
  print("[check] required files and favicon suite: %s" % ("FAIL" if (failures) else "ok"))

  # CHECK 2 — the entrypoint parses and closes.
  indexPath = siteRoot / "index.html"
  if (indexPath.is_file()):
    indexText = indexPath.read_text(encoding="utf-8")
    if ("</html>" not in indexText):
      failures.append("index.html is truncated (no closing html tag)")
    if ("Assets/Js/App.js" not in indexText):
      failures.append("index.html does not load its application script")
  print("[check] entrypoint integrity: %s" % ("FAIL" if (any("index.html" in failure for failure in failures)) else "ok"))

  # CHECK 3 — every local reference in every HTML page resolves to a real file.
  brokenReferences = []
  for (htmlPath) in (sorted(siteRoot.rglob("*.html"))):
    # Read the page text.
    htmlText = htmlPath.read_text(encoding="utf-8")
    # Check every local reference the page carries.
    for (reference) in (CollectLocalReferences(htmlText)):
      # Resolve the reference against the page's own directory.
      resolvedPath = (htmlPath.parent / reference).resolve()
      if (not resolvedPath.exists()):
        brokenReferences.append("%s references %s (unresolved)" % (htmlPath.relative_to(siteRoot), reference))
  failures.extend(brokenReferences)
  print("[check] local asset references: %s" % ("FAIL (%d broken)" % (len(brokenReferences)) if (brokenReferences) else "ok"))

  # CHECK 4 — every catalog record has a generated page, and every page a record.
  catalogPath = siteRoot / "Assets" / "Data" / "datasets.json"
  if (catalogPath.is_file()):
    catalog = json.loads(catalogPath.read_text(encoding="utf-8"))
    catalogSlugs = {record["Slug"] for record in catalog["Datasets"]}
    pageSlugs = {path.stem for path in (siteRoot / "Datasets").glob("*.html")}
    for (slug) in (sorted(catalogSlugs - pageSlugs)):
      failures.append("catalog record without a generated page: Datasets/%s.html" % (slug))
    for (slug) in (sorted(pageSlugs - catalogSlugs)):
      failures.append("generated page without a catalog record: Datasets/%s.html" % (slug))
    if (catalogSlugs != pageSlugs):
      print("[check] catalog/page parity: FAIL")
    else:
      print("[check] catalog/page parity: ok (%d datasets)" % (len(catalogSlugs)))

  # CHECK 5 — the sitemap covers every page exactly once.
  sitemapPath = siteRoot / "sitemap.xml"
  if (sitemapPath.is_file() and catalogPath.is_file()):
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemapTree = ElementTree.parse(sitemapPath)
    sitemapUrls = [element.find("s:loc", namespace).text for element in sitemapTree.getroot().findall("s:url", namespace)]
    if (len(sitemapUrls) != len(set(sitemapUrls))):
      failures.append("the sitemap carries duplicate URLs")
    # Every HTML page under the root must appear in the sitemap (except the excluded error page).
    expectedCount = len([path for path in siteRoot.rglob("*.html") if (path.name != "404.html")])
    if (len(sitemapUrls) != expectedCount):
      failures.append("the sitemap covers %d pages but the tree carries %d" % (len(sitemapUrls), expectedCount))
    print("[check] sitemap coverage: %s" % ("FAIL" if (any("sitemap" in failure for failure in failures)) else "ok (%d URLs)" % (len(sitemapUrls))))

  # CHECK 6 — no mixed-content http references ride along.
  mixedContent = []
  for (htmlPath) in (sorted(siteRoot.rglob("*.html"))):
    # The schema.org context URL is the one allowed http reference inside the JSON-LD blocks.
    offenders = re.findall(r'(?:href|src)="http://[^"]+"', htmlPath.read_text(encoding="utf-8"))
    for (offender) in (offenders):
      mixedContent.append("%s carries %s" % (htmlPath.relative_to(siteRoot), offender))
  failures.extend(mixedContent)
  print("[check] https-only references: %s" % ("FAIL (%d)" % (len(mixedContent)) if (mixedContent) else "ok"))

  # CHECK 7 — the service worker carries its cache-name line in the expected shape
  # (the versionless base the Pages deploy stamps with the commit sha).
  swPath = siteRoot / "sw.js"
  if (swPath.is_file()):
    swText = swPath.read_text(encoding="utf-8")
    if (not re.search(r'^const CACHE_NAME = "medical-datasets(-[0-9a-f]{7,40})?";$', swText, re.MULTILINE)):
      failures.append("sw.js carries no cache-name line in the expected shape")
    print("[check] service worker cache name: %s" % ("FAIL" if (any("sw.js" in failure for failure in failures)) else "ok"))

  # CHECK 8 — the webmanifest's icons all exist.
  manifestPath = siteRoot / "site.webmanifest"
  if (manifestPath.is_file()):
    manifest = json.loads(manifestPath.read_text(encoding="utf-8"))
    for (icon) in (manifest.get("icons", [])):
      if (not (siteRoot / icon["src"]).is_file()):
        failures.append("webmanifest icon missing: %s" % (icon["src"]))
    print("[check] webmanifest icons: %s" % ("FAIL" if (any("webmanifest" in failure for failure in failures)) else "ok"))

  # CHECK 9 — no inline style attributes or inline event handlers anywhere (the CSP blocks them silently).
  inlineOffenders = []
  for (htmlPath) in (sorted(siteRoot.rglob("*.html"))):
    # Read the page text.
    htmlText = htmlPath.read_text(encoding="utf-8")
    # Inline style attributes render as nothing under the policy's style-src 'self'.
    for (styleMatch) in (re.finditer(r'\sstyle="[^"]*"', htmlText)):
      inlineOffenders.append("%s carries an inline style attribute (move it to a stylesheet class)" % (htmlPath.relative_to(siteRoot)))
      break
    # Inline event handlers never execute under the policy's script-src 'self'.
    for (handlerMatch) in (re.finditer(r'\son[a-z]+="[^"]*"', htmlText)):
      inlineOffenders.append("%s carries an inline %s handler (wire it with addEventListener)" % (htmlPath.relative_to(siteRoot), handlerMatch.group(0).strip().split("=")[0]))
      break
  failures.extend(inlineOffenders)
  print("[check] inline style and handler hygiene: %s" % ("FAIL (%d pages)" % (len(inlineOffenders)) if (inlineOffenders) else "ok"))

  # CHECK 9b — the Google tag (GTM-TGT3ZSX2): present exactly once on every page, its block opening the head right after the page's CSP, with the browser-enforced hash of its inline stub allowlisted in that CSP.
  gtmOffenders = []
  for (htmlPath) in (sorted(siteRoot.rglob("*.html"))):
    # Read the page text.
    htmlText = htmlPath.read_text(encoding="utf-8")
    # The CSP meta must open the head so its policy governs every script that follows it (a policy placed after the scripts never constrains them).
    afterHead = htmlText.split("<head>", 1)[1].lstrip() if ("<head>" in htmlText) else ""
    if (not afterHead.startswith('<meta http-equiv="Content-Security-Policy" content="')):
      gtmOffenders.append("%s does not open its head with the Content-Security-Policy meta" % (htmlPath.relative_to(siteRoot)))
    # The Google tag's comment must precede the first script the head carries.
    googleTagIndex = afterHead.find("<!-- The Google tag for the GTM-TGT3ZSX2 container")
    firstScriptIndex = afterHead.find("<script")
    if (googleTagIndex == -1 or (firstScriptIndex != -1 and googleTagIndex > firstScriptIndex)):
      gtmOffenders.append("%s does not open its head with the Google tag" % (htmlPath.relative_to(siteRoot)))
    # The container script loads exactly once.
    if (htmlText.count("https://www.googletagmanager.com/gtm.js?id=GTM-TGT3ZSX2") != 1):
      gtmOffenders.append("%s does not load the GTM-TGT3ZSX2 container exactly once" % (htmlPath.relative_to(siteRoot)))
    # The inline stub's own hash must be allowlisted in the page's CSP.
    stubContent = None
    for (scriptBody) in (FindInlineScriptBodies(htmlText)):
      if ("window.dataLayer" in scriptBody):
        stubContent = scriptBody
        break
    if (stubContent is None):
      gtmOffenders.append("%s is missing the Google-tag inline stub" % (htmlPath.relative_to(siteRoot)))
    else:
      # The digest covers the stub's exact bytes (whitespace included) — the content browsers hash when they enforce the policy.
      stubDigest = base64.b64encode(hashlib.sha256(stubContent.encode("utf-8")).digest()).decode("ascii")
      if (("'sha256-%s'" % (stubDigest)) not in htmlText):
        gtmOffenders.append("%s carries a Google-tag stub whose hash is not allowlisted in its CSP" % (htmlPath.relative_to(siteRoot)))
  failures.extend(gtmOffenders)
  print("[check] google tag consistency: %s" % ("FAIL (%d pages)" % (len(gtmOffenders)) if (gtmOffenders) else "ok"))

  # CHECK 10 — the embedded twin carries the same record count as the fetch data file.
  twinPath = siteRoot / "Assets" / "Data" / "CatalogData.js"
  if (catalogPath.is_file() and twinPath.is_file()):
    catalogCount = len(json.loads(catalogPath.read_text(encoding="utf-8"))["Datasets"])
    twinText = twinPath.read_text(encoding="utf-8")
    twinCount = twinText.count('"Slug":')
    if (catalogCount != twinCount):
      failures.append("the embedded twin carries %d records but the data file carries %d — rerun scripts/ExtractDatasetCatalog.py" % (twinCount, catalogCount))
    print("[check] embedded data twin: %s" % ("FAIL" if (catalogCount != twinCount) else "ok (%d records)" % (twinCount)))

  # Report the summary.
  if (failures):
    print("")
    print("SITE GATE: FAIL")
    for (failure) in (failures):
      print("  - %s" % (failure))
    return 2
  print("")
  print("SITE GATE: PASS")
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the gate and propagate its exit code.
  sys.exit(main())
