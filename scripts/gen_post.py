"""Gera as imagens dos posts da OusadIA (estáticos e carrosséis) a partir de um arquivo JSON.

Uso:
  python3 scripts/gen_post.py posts/AAAA-MM-DD-semana.json

POST ESTÁTICO (1 imagem 1080x1080):
  {"slug", "date", "format": "estatico", "theme", "kicker", "lines", "alt", "caption"}
  -> posts/<date>-<slug>.jpg

CARROSSEL (3 a 10 slides 1080x1350):
  {"slug", "date", "format": "carrossel", "theme", "kicker", "caption",
   "slides": [{"lines", "body"?, "theme"?, "alt"}, ...]}
  -> posts/<date>-<slug>-01.jpg, -02.jpg, ...
  - slide 1 = capa (gancho forte, só "lines", mostra o kicker e "arraste →")
  - slides do meio = uma ideia cada: "lines" (título curto) + "body" (1 a 3 frases curtas)
  - último slide = fechamento com a assinatura; mostra @ousadia.ia
  - "theme" do slide é opcional (padrão: o do post). Alternar 2 temas no máximo por carrossel.

Temas: laranja | negativo | creme | branco | pessego
Linhas: *linha* = cor de destaque; "+ linha" = verde (ganho); "! linha" = vermelho (perda).
Verde/vermelho só em posts de números, e nunca no tema laranja.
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
INTER_FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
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


def wrap(text, size, max_w):
    font = ImageFont.truetype(INTER_FONT, size)
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split():
            test = f"{line} {word}".strip()
            if font.getlength(test) <= max_w:
                line = test
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def slide_svg(theme, lines_raw, W, H, kicker=None, body=None, page=None, footer_right="@ousadia.ia"):
    bg, fg, hi, bub, dots, jump, wm1, wm2, aux = THEMES[theme]

    def color(l):
        if l.startswith("*") and l.endswith("*"):
            return l.strip("*"), hi
        if l.startswith("+ "):
            return l[2:], GREEN
        if l.startswith("! "):
            return l[2:], RED
        return l, fg

    lines = [color(l) for l in lines_raw]
    n = len(lines)
    widest = max(text_width(t, 100) for t, _ in lines)
    top, bottom = 260, H - 200

    body_lines, bsize, blh = [], 42, 58
    if body:
        body_lines = wrap(body, bsize, W - 2 * M)
    body_h = blh * len(body_lines) + (50 if body_lines else 0)

    size = min(100 * (W - 2 * M) / widest, (bottom - top - body_h) / n, 140 if not body else 110)
    lh = size
    block = lh * (n - 1) + size * 0.74 + body_h
    y = top + (bottom - top - block) / 2 + size * 0.74

    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>',
             symbol(M - 6, M - 14, 0.95, bub, dots, jump)]
    right_top = page or (kicker.upper() if kicker else None)
    if right_top:
        parts.append(f'<text x="{W-M}" y="{M+70}" text-anchor="end" font-family="Inter" '
                     f'font-weight="600" font-size="26" letter-spacing="4" fill="{aux}">'
                     f'{escape(right_top)}</text>')
    for i, (t, c) in enumerate(lines):
        parts.append(
            f'<text x="{M}" y="{y + i*lh:.1f}" font-family="Archivo Black" font-size="{size:.1f}" '
            f'letter-spacing="{-0.035*size:.2f}" fill="{c}">{escape(t)}</text>')
    by = y + (n - 1) * lh + 50 + bsize
    for j, bl in enumerate(body_lines):
        parts.append(f'<text x="{M}" y="{by + j*blh:.1f}" font-family="Inter" font-weight="600" '
                     f'font-size="{bsize}" fill="{fg}">{escape(bl)}</text>')

    fy = H - M + 6
    ia_x = M + ImageFont.truetype(BLACK_FONT, 54).getlength("ousad") - 2.4 * 5
    parts.append(f'<text x="{M}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{wm1}">ousad</text>')
    parts.append(f'<text x="{ia_x:.1f}" y="{fy}" font-family="Archivo Black" font-size="54" '
                 f'letter-spacing="-2.4" fill="{wm2}">IA</text>')
    parts.append(f'<text x="{W-M}" y="{fy}" text-anchor="end" font-family="Inter" '
                 f'font-weight="600" font-size="30" fill="{aux}">{escape(footer_right)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")


def save(svg, W, jpg_path):
    svg_path, png_path = jpg_path.with_suffix(".svg"), jpg_path.with_suffix(".png")
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(W), "-o", str(png_path), str(svg_path)], check=True)
    Image.open(png_path).convert("RGB").save(jpg_path, quality=95)
    svg_path.unlink()
    png_path.unlink()
    return jpg_path


def render(post, out_dir):
    base = f'{post["date"]}-{post["slug"]}'
    if post.get("format", "estatico") == "carrossel":
        slides = post["slides"]
        total = len(slides)
        if not 3 <= total <= 10:
            raise ValueError(f"{base}: carrossel precisa de 3 a 10 slides")
        W, H = 1080, 1350
        out = []
        for i, s in enumerate(slides, 1):
            first, last = i == 1, i == total
            svg = slide_svg(
                s.get("theme", post["theme"]), s["lines"], W, H,
                kicker=post.get("kicker") if first else None,
                body=s.get("body"),
                page=None if first else f"{i:02d}/{total:02d}",
                footer_right="@ousadia.ia" if last else "arraste →",
            )
            out.append(save(svg, W, Path(out_dir) / f"{base}-{i:02d}.jpg"))
        return out
    W = H = 1080
    svg = slide_svg(post["theme"], post["lines"], W, H, kicker=post.get("kicker"))
    return [save(svg, W, Path(out_dir) / f"{base}.jpg")]


if __name__ == "__main__":
    spec = Path(sys.argv[1])
    for post in json.loads(spec.read_text(encoding="utf-8")):
        for p in render(post, spec.parent):
            print(p)
