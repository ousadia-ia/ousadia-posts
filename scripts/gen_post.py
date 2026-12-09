"""Gera as imagens 1080x1080 dos posts da OusadIA a partir de um arquivo JSON.

Uso:
  python3 scripts/gen_post.py posts/AAAA-MM-DD-semana.json

Cada post no JSON: {"slug", "date", "theme", "kicker", "lines", "caption", "alt"}
- theme: laranja | negativo | creme | branco | pessego
- lines: linhas da frase. *linha* = cor de destaque; "+ linha" = verde (ganho);
  "! linha" = vermelho (perda). Verde/vermelho só em posts de números, e nunca em fundo laranja.
A imagem sai em posts/<date>-<slug>.jpg
"""
import json
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont

# Manual da Marca OusadIA + paleta de apoio (doc "ousadIA — Apresentação da Anti-Agência")
ORANGE, INK, CREAM, WHITE = "#FF4D00", "#0E0B1A", "#FFF4EC", "#FFFFFF"
ORANGE_DARK, ORANGE_LIGHT = "#C93C00", "#FFD9C4"   # laranja escuro: texto laranja sobre fundo claro
GREY_WARM = "#6E6875"
GREEN, RED = "#1E9E5A", "#D92D20"                  # só para ganho (+) e perda (!) em posts de números
THEMES = {
    #            fundo         texto  destaque      balão   pontos  salto   "ousad" "IA"         apoio
    "laranja":  (ORANGE,       INK,   CREAM,        INK,    CREAM,  CREAM,  INK,    CREAM,       INK),
    "negativo": (INK,          WHITE, ORANGE,       ORANGE, CREAM,  CREAM,  WHITE,  ORANGE,      CREAM),
    "creme":    (CREAM,        INK,   ORANGE_DARK,  INK,    ORANGE, ORANGE, INK,    ORANGE,      GREY_WARM),
    "branco":   (WHITE,        INK,   ORANGE_DARK,  INK,    ORANGE, ORANGE, INK,    ORANGE,      GREY_WARM),
    "pessego":  (ORANGE_LIGHT, INK,   ORANGE_DARK,  INK,    ORANGE, ORANGE, INK,    ORANGE_DARK, INK),
}
BLACK_FONT = "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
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
    return ImageFont.truetype(BLACK_FONT, size).getlength(text) * (1 - 0.035)


def render(post, out_dir):
    bg, fg, hi, bub, dots, jump, wm1, wm2, aux = THEMES[post["theme"]]
    def color(l):
        if l.startswith("*") and l.endswith("*"):
            return l.strip("*"), hi
        if l.startswith("+ "):   # número de ganho
            return l[2:], GREEN
        if l.startswith("! "):   # número de perda
            return l[2:], RED
        return l, fg
    lines = [color(l) for l in post["lines"]]
    top, bottom = 260, 880
    n = len(lines)
    widest = max(text_width(t, 100) for t, _ in lines)
    size = min(100 * (W - 2 * M) / widest, (bottom - top) / n, 140)
    lh = size
    block = lh * (n - 1) + size * 0.74
    y = top + (bottom - top - block) / 2 + size * 0.74

    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>',
             symbol(M - 6, M - 14, 0.95, bub, dots, jump)]
    if post.get("kicker"):
        parts.append(f'<text x="{W-M}" y="{M+70}" text-anchor="end" font-family="Inter" '
                     f'font-weight="600" font-size="26" letter-spacing="4" fill="{aux}">'
                     f'{escape(post["kicker"].upper())}</text>')
    for i, (t, c) in enumerate(lines):
        parts.append(
            f'<text x="{M}" y="{y + i*lh:.1f}" font-family="Archivo Black" font-size="{size:.1f}" '
            f'letter-spacing="{-0.035*size:.2f}" fill="{c}">{escape(t)}</text>')
    fy = H - M + 6
    ia_x = M + ImageFont.truetype(BLACK_FONT, 54).getlength("ousad") - 2.4 * 5
    parts.append(f'<text x="{M}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{wm1}">ousad</text>')
    parts.append(f'<text x="{ia_x:.1f}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{wm2}">IA</text>')
    parts.append(f'<text x="{W-M}" y="{fy}" text-anchor="end" font-family="Inter" '
                 f'font-weight="500" font-size="30" fill="{aux}">@ousadia.ia</text>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")
    base = Path(out_dir) / f'{post["date"]}-{post["slug"]}'
    svg_path, png_path, jpg_path = base.with_suffix(".svg"), base.with_suffix(".png"), base.with_suffix(".jpg")
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(W), "-o", str(png_path), str(svg_path)], check=True)
    Image.open(png_path).convert("RGB").save(jpg_path, quality=95)
    svg_path.unlink()
    png_path.unlink()
    return jpg_path


if __name__ == "__main__":
    spec = Path(sys.argv[1])
    for post in json.loads(spec.read_text(encoding="utf-8")):
        print(render(post, spec.parent))
