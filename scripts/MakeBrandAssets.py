#!/usr/bin/env python3
"""Generate the brand asset suite for the Medical AI Datasets catalog.

One design source — the logo.svg written by this script — produces every derived asset the site ships: the rendered logo PNG, the full favicon suite (16/32/96/apple/192/512 plus the multi-resolution ICO), the maskable icons with safe-zone padding, the Open Graph share card, and the support QR code. The suite is generated, never hand-collected, so every size derives from the same source pixels.

Usage:

    python scripts/MakeBrandAssets.py --output Site/Assets

Exit codes: 0 suite written, 1 argument/input failure, 2 rendering dependency missing.
"""

import argparse
import os
import sys
from pathlib import Path

try:
  import cairosvg
  from PIL import Image, ImageDraw, ImageFont
  import qrcode
except ImportError:
  print("[FAIL] Pillow, cairosvg, and qrcode are required: pip install Pillow cairosvg qrcode")
  sys.exit(2)

# The canonical brand gradient endpoints shared by the logo, the OG card, and the theme.
BRAND_GRADIENT_START = "#667eea"
BRAND_GRADIENT_END = "#764ba2"
# The accent green of the data node on the logo.
BRAND_NODE_COLOR = "#4ade80"
# The canonical logo markup — the single design source every raster asset derives from.
LOGO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="BrandGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="%s"/>
      <stop offset="1" stop-color="%s"/>
    </linearGradient>
  </defs>
  <rect x="16" y="16" width="480" height="480" rx="108" fill="url(#BrandGradient)"/>
  <rect x="216" y="120" width="80" height="272" rx="24" fill="#ffffff"/>
  <rect x="120" y="216" width="272" height="80" rx="24" fill="#ffffff"/>
  <circle cx="356" cy="156" r="26" fill="%s"/>
  <circle cx="156" cy="356" r="26" fill="#ffffff" fill-opacity="0.55"/>
</svg>
''' % (BRAND_GRADIENT_START, BRAND_GRADIENT_END, BRAND_NODE_COLOR)
# The PNG sizes the favicon suite generates: (filename, pixel size, purpose).
PNG_SIZES = [
  ("favicon-16x16.png", 16, "any"),
  ("favicon-32x32.png", 32, "any"),
  ("favicon-96x96.png", 96, "any"),
  ("apple-touch-icon.png", 180, "any"),
  ("android-chrome-192x192.png", 192, "any"),
  ("android-chrome-512x512.png", 512, "any"),
  ("mstile-150x150.png", 150, "tile"),
  ("maskable-192x192.png", 192, "maskable"),
  ("maskable-512x512.png", 512, "maskable"),
]
# The multi-resolution sizes packed into favicon.ico.
ICO_SIZES = [(16, 16), (32, 32), (48, 48)]


def RenderLogoPng(logoSvg, size):
  """Render the logo SVG to an RGBA image at the requested square size."""
  # Render the SVG bytes into PNG bytes at the target size.
  pngBytes = cairosvg.svg2png(bytestring=logoSvg.encode("utf-8"), output_width=size, output_height=size)
  # Load the rendered bytes into a Pillow image.
  import io
  return Image.open(io.BytesIO(pngBytes)).convert("RGBA")


def ComposeMaskable(source, size):
  """Compose the logo onto a full-bleed gradient tile for the maskable icon variant."""
  # Prepare the gradient tile the maskable icon paints edge to edge.
  tile = Image.new("RGBA", (size, size), (0, 0, 0, 255))
  drawer = ImageDraw.Draw(tile)
  # Approximate the diagonal brand gradient with horizontal interpolation rows.
  startRgb = tuple(int(BRAND_GRADIENT_START[i:i + 2], 16) for i in (1, 3, 5))
  endRgb = tuple(int(BRAND_GRADIENT_END[i:i + 2], 16) for i in (1, 3, 5))
  for (row) in (range(size)):
    # Interpolate both gradient channels for this row.
    mixed = tuple(
      int(startRgb[channel] + (endRgb[channel] - startRgb[channel]) * (row / max(1, size - 1))) for channel in
      range(3)) + (255,)
    drawer.line([(0, row), (size, row)], fill=mixed)
  # Scale the logo into the maskable safe zone (80% of the tile).
  innerSize = int(size * 0.62)
  scaled = source.resize((innerSize, innerSize), Image.LANCZOS)
  # Center the safe-zone logo on the gradient tile.
  offset = ((size - innerSize) // 2, (size - innerSize) // 2)
  tile.alpha_composite(scaled, offset)
  # Return the composed maskable tile.
  return tile


def ComposeOgCard(logo):
  """Compose the 1200x630 Open Graph share card."""
  # Prepare the card canvas with the diagonal brand gradient.
  width, height = 1200, 630
  card = Image.new("RGBA", (width, height), (0, 0, 0, 255))
  drawer = ImageDraw.Draw(card)
  # Approximate the diagonal gradient by interpolating per row.
  startRgb = tuple(int(BRAND_GRADIENT_START[i:i + 2], 16) for i in (1, 3, 5))
  endRgb = tuple(int(BRAND_GRADIENT_END[i:i + 2], 16) for i in (1, 3, 5))
  for (row) in (range(height)):
    # Interpolate along the vertical axis of the diagonal blend.
    t = row / max(1, height - 1)
    mixed = tuple(int(startRgb[channel] + (endRgb[channel] - startRgb[channel]) * t) for channel in range(3)) + (255,)
    drawer.line([(0, row), (width, row)], fill=mixed)
  # Soften the gradient with a translucent dark veil so the text reads clearly.
  veil = Image.new("RGBA", (width, height), (10, 10, 40, 90))
  card = Image.alpha_composite(card, veil)
  drawer = ImageDraw.Draw(card)
  # Resolve a font that renders the card text from the system font directories.
  fontPaths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
               "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
  textFont = None
  for (fontPath) in (fontPaths):
    try:
      textFont = ImageFont.truetype(fontPath, 64)
      break
    except OSError:
      continue
  if (textFont is None):
    textFont = ImageFont.load_default()
  # Draw the card headline and supporting lines.
  drawer.text((96, 210), "Medical AI Datasets", font=textFont, fill=(255, 255, 255, 255))
  # Draw the subtitle at a smaller size.
  subFont = None
  for (fontPath) in (fontPaths):
    try:
      subFont = ImageFont.truetype(fontPath, 34)
      break
    except OSError:
      continue
  if (subFont is None):
    subFont = ImageFont.load_default()
  drawer.text((98, 310), "A curated catalog of 107 medical imaging and clinical datasets", font=subFont,
              fill=(226, 226, 245, 255))
  drawer.text((98, 366), "Search, filter, and export task-specific data for AI research", font=subFont,
              fill=(190, 190, 220, 255))
  # Draw the author line at the bottom.
  drawer.text((98, 540), "Hossam Magdy Balaha", font=subFont, fill=(255, 255, 255, 235))
  # Paste the logo at the top-left of the card.
  card.alpha_composite(logo.resize((140, 140), Image.LANCZOS), (96, 44))
  # Return the composed card.
  return card


def main():
  """Write the logo source, the favicon suite, the OG card, and the QR code."""
  # Parse the command line arguments.
  parser = argparse.ArgumentParser(description="Generate the brand asset suite for the Medical AI Datasets catalog.")
  # The output assets directory.
  parser.add_argument("--output", dest="output", default="Site/Assets", help="output assets directory")
  # The funding URL the QR code encodes.
  parser.add_argument("--funding-url", dest="fundingUrl",
                      default=os.environ.get("FUNDING_URL", "https://www.buymeacoffee.com/hossammbalaha"),
                      help="the funding URL the QR code encodes (env: FUNDING_URL)")
  # Read the parsed arguments.
  args = parser.parse_args()
  # Resolve the output directories.
  outputRoot = Path(args.output)
  iconsDir = outputRoot / "Icons"
  iconsDir.mkdir(parents=True, exist_ok=True)
  # Write the canonical SVG logo beside its raster derivatives.
  (outputRoot / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
  print("[ok] logo.svg")
  # Render the master logo image every raster size derives from.
  masterLogo = RenderLogoPng(LOGO_SVG, 512)
  masterLogo.save(iconsDir / "logo-512.png", format="PNG")
  print("[ok] Icons/logo-512.png")
  # Generate every favicon size from the master render.
  for (name, size, purpose) in (PNG_SIZES):
    if (purpose == "maskable"):
      # Maskable icons are composed onto the full-bleed gradient tile.
      image = ComposeMaskable(masterLogo, size)
    else:
      # Regular icons are the plain resized logo (apple-touch composited opaque by the browser).
      image = masterLogo.resize((size, size), Image.LANCZOS)
    image.save(iconsDir / name, format="PNG")
    print("[ok] Icons/%s" % (name))
  # The multi-resolution ICO covers pinned tabs and legacy browsers.
  icoImage = masterLogo.resize((48, 48), Image.LANCZOS)
  icoImage.save(iconsDir / "favicon.ico", format="ICO", sizes=ICO_SIZES)
  print("[ok] Icons/favicon.ico")
  # The Open Graph share card.
  ogCard = ComposeOgCard(masterLogo)
  ogCard.convert("RGB").save(iconsDir / "og-image.png", format="PNG", optimize=True)
  print("[ok] Icons/og-image.png")
  # The support QR code rendered from the funding URL.
  qrImage = qrcode.make(args.fundingUrl, box_size=12, border=2).convert("RGB")
  qrImage.save(iconsDir / "qr-code.png", format="PNG", optimize=True)
  print("[ok] Icons/qr-code.png")
  # Report the suite.
  print("Brand asset suite written into %s" % (outputRoot))
  # Return success.
  return 0


if (__name__ == "__main__"):
  # Run the generator and propagate its exit code.
  sys.exit(main())
