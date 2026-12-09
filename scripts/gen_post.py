"""Gera a imagem 1080x1080 de um post da OusadIA.

Uso:
  python3 scripts/gen_post.py SAIDA.png "linha 1" "linha 2" "*linha em creme*" ...
Linhas entre *asteriscos* saem em creme (destaque); as outras em preto.
"""
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont

ORANGE, INK, CREAM = "#FF4D00", "#0E0B1A", "#FFF4EC"
FONT_FILE = "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
W = H = 1080
M = 80


def symbol(x, y, k, bubble, dots, jump):
    def P(px, py):
        return x + px * k, y + py * k

    x0, y0 = P(0, 34)
    x1, y1 = P(122, 120)
    R, r = 36 * k, 8 * k
    rect = (f"M{x0+R},{y0} H{x1-R} A{R},{R} 0 0 1 {x1},{y0+R} V{y1-R} "
            f"A{R},{R} 0 0 1 {x1-R},{y1} H{x0+r} A{r},{r} 0 0 1 {x0},{y1-r} V{y0+R} "
            f"A{R},{R} 0 0 1 {x0+R},{y0} Z")

    def circ(cx, cy, rr):
        cx, cy = P(cx, cy)
        rr *= k
        return f"M{cx-rr},{cy} a{rr},{rr} 0 1 0 {2*rr},0 a{rr},{rr} 0 1 0 {-2*rr},0 Z"

    return (f'<path fill="{bubble}" d="{rect}"/>'
            f'<path fill="{dots}" d="{circ(37, 77, 9)} {circ(69, 77, 9)}"/>'
            f'<path fill="{jump}" d="{circ(133, 17, 17)}"/>')


def text_width(text, size):
    font = ImageFont.truetype(FONT_FILE, size)
    return font.getlength(text) * (1 - 0.035)  # compensa o letter-spacing negativo


def build(out_png, raw_lines):
    lines = [(l.strip("*"), CREAM if l.startswith("*") and l.endswith("*") else INK)
             for l in raw_lines]
    top, bottom = 250, 880
    n = len(lines)
    widest = max(text_width(t, 100) for t, _ in lines)
    size = min(100 * (W - 2 * M) / widest, (bottom - top) / (n * 1.0), 130)
    lh = size * 1.0
    block = lh * (n - 1) + size * 0.74
    y = top + (bottom - top - block) / 2 + size * 0.74

    parts = [f'<rect width="{W}" height="{H}" fill="{ORANGE}"/>',
             symbol(M - 6, M - 14, 0.95, INK, CREAM, CREAM)]
    for i, (t, c) in enumerate(lines):
        parts.append(
            f'<text x="{M}" y="{y + i*lh:.1f}" font-family="Archivo Black" font-size="{size:.1f}" '
            f'letter-spacing="{-0.035*size:.2f}" fill="{c}">{escape(t)}</text>')
    fy = H - M + 6
    ia_x = M + ImageFont.truetype(FONT_FILE, 54).getlength("ousad") - 2.4 * 5
    parts.append(f'<text x="{M}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{INK}">ousad</text>')
    parts.append(f'<text x="{ia_x:.1f}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{CREAM}">IA</text>')
    parts.append(f'<text x="{W-M}" y="{fy}" text-anchor="end" font-family="Inter" '
                 f'font-weight="500" font-size="30" fill="{INK}">@ousadia.ia</text>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")
    out = Path(out_png)
    out.parent.mkdir(parents=True, exist_ok=True)
    svg_path = out.with_suffix(".svg")
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(W), "-o", str(out), str(svg_path)], check=True)
    Image.open(out).convert("RGB").save(out.with_suffix(".jpg"), quality=95)
    svg_path.unlink()
    out.unlink()
    return out.with_suffix(".jpg")


if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2:]))
