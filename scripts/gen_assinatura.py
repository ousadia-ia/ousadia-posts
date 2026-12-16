"""Gera as peças de marca que fecham os posts na linha "sátira cinematográfica".

Uso:
  python3 scripts/gen_assinatura.py posts/AAAA-MM-DD-assinaturas.json

Cada item do JSON:
  {"slug", "date", "tipo", "tema", "frase"}
  - "\n" na frase quebra a linha; um trecho entre *asteriscos* sai na cor de destaque do tema.
  - tema = laranja | negativo | creme | branco | pessego (paleta do gen_post.py; padrão: creme).
    Varie os temas na semana: o laranja é acento, não fundo de tudo.
  tipo = "carrossel" -> último slide 4:5 (1080x1350)            posts/<date>-<slug>-assinatura.jpg
         "reels"     -> cena final 9:16 (1080x1920) em JPG e MP4  posts/<date>-<slug>-assinatura.jpg/.mp4
                        (no MP4, o ponto salta do balão e a frase entra; 3 s, 30 fps)
         "estatico"  -> faixa de rodapé 1080x200 para colar sobre os 15% de baixo da imagem 4:5
                        posts/<date>-<slug>-faixa.png

Visual: fundo do tema, símbolo nas cores do tema (balão, pontos e ponto que salta),
frase em Archivo Black e "feito por ousadIA" com "IA" na cor de marca do tema.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from gen_post import BLACK_FONT, THEMES, save  # noqa: E402

INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
M = 80


def colors(tema):
    bg, fg, hi, bub, dots, jump, wm1, wm2, aux = THEMES[tema]
    return dict(bg=bg, fg=fg, hi=hi, bub=bub, dots=dots, jump=jump, wm1=wm1, wm2=wm2, aux=aux)


def bubble_symbol(x, y, k, c, jump=(133, 17), jump_r=17):
    """Símbolo da marca com o ponto que salta numa posição livre (para animar)."""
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

    return (f'<path fill="{c["bub"]}" d="{rect}"/>'
            f'<path fill="{c["dots"]}" d="{circ(37, 77, 9)} {circ(69, 77, 9)}"/>'
            f'<path fill="{c["jump"]}" d="{circ(jump[0], jump[1], jump_r)}"/>')


def black_w(text, size):
    return ImageFont.truetype(BLACK_FONT, size).getlength(text) * (1 - 0.035)


def wrap_black(text, size, max_w):
    """Devolve [(linha, destaque)]. "\n" força quebra; *trecho* marca destaque."""
    out = []
    for part in text.split("\n"):
        part = part.strip()
        hl = part.startswith("*") and part.endswith("*")
        out += [(l, hl) for l in wrap_words(part.strip("*"), size, max_w)]
    return out


def wrap_words(text, size, max_w):
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if black_w(test, size) <= max_w or not line:
            line = test
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def fit_phrase(text, max_w, max_h, start, min_size=30):
    size = start
    while size > min_size:
        lines = wrap_black(text, size, max_w)
        if max(black_w(l, size) for l, _ in lines) <= max_w and len(lines) * size * 1.02 <= max_h:
            return size, lines
        size -= 2
    return size, wrap_black(text, size, max_w)


def signature(cx, baseline, scale, c, anchor="middle"):
    """'feito por ousadIA': Inter + wordmark Archivo Black com IA em creme."""
    s_inter, s_mark = 34 * scale, 50 * scale
    w_pre = ImageFont.truetype(INTER, s_inter).getlength("feito por ")
    w_ousad = ImageFont.truetype(BLACK_FONT, s_mark).getlength("ousad") - 0.045 * s_mark * 5
    w_ia = ImageFont.truetype(BLACK_FONT, s_mark).getlength("IA")
    total = w_pre + w_ousad + w_ia
    x = cx - total / 2 if anchor == "middle" else cx
    return (f'<text x="{x:.1f}" y="{baseline:.1f}" font-family="Inter" font-weight="600" '
            f'font-size="{s_inter:.1f}" fill="{c["aux"]}">feito por </text>'
            f'<text x="{x + w_pre:.1f}" y="{baseline:.1f}" font-family="Archivo Black" '
            f'font-size="{s_mark:.1f}" letter-spacing="{-0.045*s_mark:.2f}" fill="{c["wm1"]}">ousad</text>'
            f'<text x="{x + w_pre + w_ousad:.1f}" y="{baseline:.1f}" font-family="Archivo Black" '
            f'font-size="{s_mark:.1f}" letter-spacing="{-0.045*s_mark:.2f}" fill="{c["wm2"]}">IA</text>')


def end_card_svg(frase, W, H, tema, jump=(133, 17), jump_r=17, text_opacity=1.0, text_dy=0.0):
    c = colors(tema)
    k = 2.3 if H > 1500 else 2.0
    sym_w, sym_h = 150 * k, 120 * k
    sym_x = (W - sym_w) / 2
    sym_y = H * (0.24 if H > 1500 else 0.17)
    size, lines = fit_phrase(frase, W - 2 * M - 20, H * 0.3, 104 if H > 1500 else 96)
    lh = size * 1.04
    y0 = sym_y + sym_h + 120 + size * 0.74 + text_dy
    parts = [f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>',
             bubble_symbol(sym_x, sym_y, k, c, jump, jump_r),
             f'<g opacity="{text_opacity:.3f}">']
    for i, (l, hl) in enumerate(lines):
        parts.append(f'<text x="{W/2}" y="{y0 + i*lh:.1f}" text-anchor="middle" '
                     f'font-family="Archivo Black" font-size="{size}" '
                     f'letter-spacing="{-0.035*size:.2f}" fill="{c["hi"] if hl else c["fg"]}">{escape(l)}</text>')
    parts.append("</g>")
    parts.append(signature(W / 2, H - M - 20, 1.15 if H > 1500 else 1.0, c))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")


def band_svg(frase, tema, W=1080, H=200):
    c = colors(tema)
    k = 0.85
    sym_x, sym_y = 56, (H - 120 * k) / 2 + 6
    tx = sym_x + 150 * k + 40
    size, lines = fit_phrase(frase, W - tx - 56, 90, 46, min_size=26)
    parts = [f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>',
             bubble_symbol(sym_x, sym_y, k, c)]
    y = 92 if len(lines) == 1 else 70
    for i, (l, hl) in enumerate(lines):
        parts.append(f'<text x="{tx:.1f}" y="{y + i*size*1.02:.1f}" font-family="Archivo Black" '
                     f'font-size="{size}" letter-spacing="{-0.035*size:.2f}" '
                     f'fill="{c["hi"] if hl else c["fg"]}">{escape(l)}</text>')
    parts.append(signature(tx, H - 40, 0.72, c, anchor="start"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")


def save_png(svg, W, png_path):
    svg_path = png_path.with_suffix(".svg")
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(W), "-o", str(png_path), str(svg_path)], check=True)
    svg_path.unlink()
    return png_path


def ease_out(t):
    return 1 - (1 - t) ** 3


def jump_at(t):
    """Posição do ponto (coordenadas do símbolo) no tempo t (s): sai de dentro do balão,
    passa do ponto final e assenta com um quique."""
    start, top, end = (96, 72), (140, -6), (133, 17)
    if t < 0.35:
        return start, 9
    if t < 0.75:
        u = ease_out((t - 0.35) / 0.4)
        return ((start[0] + (top[0] - start[0]) * u, start[1] + (top[1] - start[1]) * u),
                9 + 8 * u)
    if t < 1.05:
        u = (t - 0.75) / 0.3
        b = 1 - (1 - u) ** 2
        return ((top[0] + (end[0] - top[0]) * b, top[1] + (end[1] - top[1]) * b), 17)
    return end, 17


def reels_mp4(frase, tema, mp4_path, W=1080, H=1920, secs=3.0, fps=30):
    tmp = Path(tempfile.mkdtemp())
    try:
        for f in range(int(secs * fps)):
            t = f / fps
            pos, r = jump_at(t)
            u = min(max((t - 0.8) / 0.5, 0), 1)
            svg = end_card_svg(frase, W, H, tema, jump=pos, jump_r=r,
                               text_opacity=ease_out(u), text_dy=30 * (1 - ease_out(u)))
            save_png(svg, W, tmp / f"f{f:03d}.png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps),
                        "-i", str(tmp / "f%03d.png"), "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        str(mp4_path)], check=True)
    finally:
        shutil.rmtree(tmp)
    return mp4_path


def render(item, out_dir):
    base = Path(out_dir) / f'{item["date"]}-{item["slug"]}'
    tipo, frase, tema = item["tipo"], item["frase"], item.get("tema", "creme")
    if tipo == "carrossel":
        return [save(end_card_svg(frase, 1080, 1350, tema), 1080, Path(f"{base}-assinatura.jpg"))]
    if tipo == "reels":
        jpg = save(end_card_svg(frase, 1080, 1920, tema), 1080, Path(f"{base}-assinatura.jpg"))
        return [jpg, reels_mp4(frase, tema, Path(f"{base}-assinatura.mp4"))]
    if tipo == "estatico":
        return [save_png(band_svg(frase, tema), 1080, Path(f"{base}-faixa.png"))]
    raise ValueError(f"tipo desconhecido: {tipo}")


if __name__ == "__main__":
    spec = Path(sys.argv[1])
    for item in json.loads(spec.read_text(encoding="utf-8")):
        for p in render(item, spec.parent):
            print(p)
