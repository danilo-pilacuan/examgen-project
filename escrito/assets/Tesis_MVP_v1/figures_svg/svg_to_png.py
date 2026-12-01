"""Render mermaid SVGs to high-resolution PNGs for LaTeX inclusion."""
import sys
from pathlib import Path

import cairosvg

SVG_DIR = Path("escrito/assets/Tesis_MVP_v1/figures_svg")
TARGET_DPI = 600
BASE_DPI = 96.0  # mermaid SVGs use 96dpi user units
SCALE = TARGET_DPI / BASE_DPI  # 6.25

svgs = sorted(SVG_DIR.glob("g*.svg"))
if not svgs:
    print("No SVGs found")
    sys.exit(1)

for svg in svgs:
    png = svg.with_suffix(".png")
    cairosvg.svg2png(url=str(svg), write_to=str(png), scale=SCALE, background_color="white")
    print(f"OK {png.name}")
