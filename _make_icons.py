"""Generate PWA icons (192/512/180) matching the splash thumbnail in index.html.

Splash design:
  - Outer fill #1E40AF (deep blue)
  - Inner rounded square #FAFAF7 (cream), 80% of edge, corner radius = 16% of edge
  - Centered Georgia Bold Italic 'L' in #14181F (near-black), height ~60% of edge
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT_DIR = Path(__file__).parent
FONT = "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf"

BG = (30, 64, 175)        # #1E40AF
CARD = (250, 250, 247)    # #FAFAF7
INK = (20, 24, 31)        # #14181F


def render(edge: int, out_name: str) -> None:
    img = Image.new("RGB", (edge, edge), BG)
    draw = ImageDraw.Draw(img)
    margin = round(edge * 0.10)
    radius = round(edge * 0.16)
    inner = (margin, margin, edge - margin, edge - margin)
    draw.rounded_rectangle(inner, radius=radius, fill=CARD)

    font_size = round(edge * 0.62)
    font = ImageFont.truetype(FONT, font_size)
    bbox = draw.textbbox((0, 0), "L", font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (edge - tw) / 2 - bbox[0]
    ty = (edge - th) / 2 - bbox[1] - edge * 0.02
    draw.text((tx, ty), "L", font=font, fill=INK)

    img.save(OUT_DIR / out_name, format="PNG", optimize=True)
    print(f"wrote {out_name} ({edge}x{edge})")


if __name__ == "__main__":
    render(192, "icon-192.png")
    render(512, "icon-512.png")
    render(180, "apple-touch-icon.png")
