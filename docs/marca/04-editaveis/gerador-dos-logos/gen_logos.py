"""Gera todas as versões do logo Pode Buscar (SVG mestre, PDF, EPS, PNG)."""
import os, subprocess, json
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

# Caminhos relativos à pasta da marca (docs/marca/), para rodar de qualquer lugar.
MARCA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONT = os.path.join(MARCA, "03-fontes", "PlusJakartaSans-800.ttf")
OUT = os.path.join(MARCA, "01-logo")

INK, ORANGE, ORANGE_LIGHT, ORANGE_DARK, WHITE = "#18181B", "#E8590C", "#F97316", "#C2410C", "#FFFFFF"

tt = TTFont(FONT)
gs = tt.getGlyphSet()
upem = tt["head"].unitsPerEm
asc, desc = tt["hhea"].ascent, tt["hhea"].descent  # desc negative

def shape(text, size, tracking=-0.03):
    blob = hb.Blob.from_file_path(FONT)
    face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    s = size / upem
    x = 0.0; paths = []; bp = BoundsPen(gs)
    names = tt.getGlyphOrder()
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = names[info.codepoint]
        pen = SVGPathPen(gs)
        # glyph y up -> svg y down; baseline at y=0
        tp = TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, -pos.y_offset * s))
        gs[gname].draw(tp)
        d = pen.getCommands()
        if d: paths.append(d)
        bpen = BoundsPen(gs)
        gs[gname].draw(TransformPen(bpen, (s, 0, 0, -s, x + pos.x_offset * s, -pos.y_offset * s)))
        if bpen.bounds:
            b = bpen.bounds
            bp.bounds = b if bp.bounds is None else (min(bp.bounds[0], b[0]), min(bp.bounds[1], b[1]), max(bp.bounds[2], b[2]), max(bp.bounds[3], b[3]))
        x += pos.x_advance * s + tracking * size
    return " ".join(paths), bp.bounds  # bounds in svg coords (y down)

def symbol(x, y, h, stroke, check):
    """Símbolo desenhado na grade de 64 do canvas; (x,y) canto da caixa de 64, h altura dessa caixa."""
    k = h / 64
    sw = 4.5
    return (f'<g transform="translate({x:.3f} {y:.3f}) scale({k:.5f})" fill="none" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M10 24 L16 12 H48 L54 24" stroke="{stroke}"/>'
            f'<rect x="10" y="24" width="44" height="30" rx="6" stroke="{stroke}"/>'
            f'<path d="M23 39 L29.5 45.5 L41 33" stroke="{check}"/></g>')

# limites de tinta do símbolo dentro da grade 64 (traço 4.5 / 2 = 2.25)
SYM_INK = (10 - 2.25, 12 - 2.25, 54 + 2.25, 54 + 2.25)

def svg_doc(w, h, body, bg=None, title="Pode Buscar"):
    rect = f'<rect width="{w:.3f}" height="{h:.3f}" fill="{bg}"/>' if bg else ""
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}" height="{h:.2f}" viewBox="0 0 {w:.3f} {h:.3f}">'
            f'<title>{title}</title>{rect}{body}</svg>\n')

def horizontal(stroke, text, check):
    S = 100.0
    d, b = shape("pode buscar", S)
    line_top, line_bot = -asc / upem * S, -desc / upem * S   # caixa de linha (CSS normal)
    sym_h = 1.63 * S; gap = 0.37 * S
    cy = (line_top + line_bot) / 2
    sx, sy = 0, cy - sym_h / 2
    k = sym_h / 64
    tx = sx + sym_h + gap
    # recorte pela tinta
    x0 = sx + SYM_INK[0] * k; x1 = tx + b[2]
    y0 = min(sy + SYM_INK[1] * k, b[1]); y1 = max(sy + SYM_INK[3] * k, b[3])
    body = (f'<g transform="translate({-x0:.3f} {-y0:.3f})">' + symbol(sx, sy, sym_h, stroke, check) +
            f'<path transform="translate({tx:.3f} 0)" d="{d}" fill="{text}"/></g>')
    return x1 - x0, y1 - y0, body

def vertical(stroke, text, check):
    S = 100.0
    d, b = shape("pode buscar", S)
    tw = b[2] - b[0]
    sym_h = 2.4 * S; k = sym_h / 64
    sym_ink_w = (SYM_INK[2] - SYM_INK[0]) * k
    W = max(tw, sym_ink_w)
    sx = (W - 64 * k) / 2
    sy = -SYM_INK[1] * k
    sym_bottom = sy + SYM_INK[3] * k
    gap = 0.2 * S
    baseline = sym_bottom + gap - b[1]          # topo da tinta do texto logo abaixo do gap
    tx = (W - tw) / 2 - b[0]
    H = baseline + b[3]
    body = symbol(sx, sy, sym_h, stroke, check) + f'<path transform="translate({tx:.3f} {baseline:.3f})" d="{d}" fill="{text}"/>'
    return W, H, body

def simbolo(stroke, check):
    k = 512 / 64
    x0, y0 = SYM_INK[0] * k, SYM_INK[1] * k
    w, h = (SYM_INK[2] - SYM_INK[0]) * k, (SYM_INK[3] - SYM_INK[1]) * k
    return w, h, f'<g transform="translate({-x0:.3f} {-y0:.3f})">' + symbol(0, 0, 512, stroke, check) + '</g>'

def app_icon(radius=True):
    N = 1024
    r = 0.23 * N if radius else 0
    sym_h = N * 68 / 112   # mesma proporção do canvas (68 sobre 112)
    off = (N - sym_h) / 2
    body = (f'<rect width="{N}" height="{N}" rx="{r:.2f}" fill="{ORANGE}"/>' + symbol(off, off, sym_h, WHITE, WHITE))
    return N, N, body

def favicon_small():
    """16 px: só o "ok" branco sobre laranja, traço grosso (legível em tamanho mínimo)."""
    body = (f'<rect width="64" height="64" rx="14" fill="{ORANGE}"/>'
            '<path d="M17 33 L28 44 L47 22" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    return 64, 64, body

def watermark():
    w, h, body = simbolo(INK, INK)
    return w, h, f'<g opacity="0.06">{body}</g>'

def export(rel, w, h, body, pngs=(), bg=None, eps=True):
    base = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(base), exist_ok=True)
    svg = base + ".svg"
    open(svg, "w").write(svg_doc(w, h, body, bg))
    vecdir = os.path.dirname(base)
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", base + ".pdf", svg], check=True)
    if eps:
        subprocess.run(["rsvg-convert", "-f", "eps", "-o", base + ".eps", svg], check=True)
    for px in pngs:
        # largura em px
        subprocess.run(["rsvg-convert", "-w", str(px), "-o", f"{base}_{px}px.png", svg], check=True)

VARIANTS = {
    "cor":       (INK, INK, ORANGE),
    "negativo":  (WHITE, WHITE, ORANGE_LIGHT),
    "preto":     (INK, INK, INK),
    "branco":    (WHITE, WHITE, WHITE),
    "laranja":   (ORANGE_DARK, ORANGE_DARK, ORANGE_DARK),
}

for vname, (st, tx, ck) in VARIANTS.items():
    w, h, b = horizontal(st, tx, ck)
    export(f"horizontal/pode-buscar_horizontal_{vname}", w, h, b, pngs=(600, 1200, 2400))
    w, h, b = vertical(st, tx, ck)
    export(f"vertical/pode-buscar_vertical_{vname}", w, h, b, pngs=(400, 800, 1600))
    w, h, b = simbolo(st, ck)
    export(f"simbolo/pode-buscar_simbolo_{vname}", w, h, b, pngs=(128, 512, 1024))

w, h, b = app_icon(True);  export("icone-app/pode-buscar_icone-app_arredondado", w, h, b, pngs=(180, 512, 1024))
w, h, b = app_icon(False); export("icone-app/pode-buscar_icone-app_quadrado-para-lojas", w, h, b, pngs=(512, 1024))
w, h, b = favicon_small(); export("favicon/pode-buscar_favicon-16", w, h, b, pngs=(16,), eps=False)
w, h, b = app_icon(True);  export("favicon/pode-buscar_favicon", w, h, b, pngs=(32, 48, 192), eps=False)
w, h, b = watermark();     export("marca-dagua/pode-buscar_marca-dagua_6porcento", w, h, b, pngs=(1024, 2048))
print("ok")
