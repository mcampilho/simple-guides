"""Parte 6: eclipses do Sol e da Lua."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *

RED_MOON = "#c2410c"


def poly(pts, fill, op=1.0):
    a('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{fill}" opacity="{op}"/>')


def solar_disc(cx, cy, r, kind):
    if kind == "total":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.55:.1f}" fill="#fde68a" opacity="0.18"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.22:.1f}" fill="#fef3c7" opacity="0.35"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#020617"/>')
    elif kind == "annular":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbbf24"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*0.84:.1f}" fill="#020617"/>')
    else:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbbf24"/>')
        a(f'<circle cx="{cx+r*0.6:.1f}" cy="{cy-r*0.45:.1f}" r="{r}" fill="#020617"/>')


def lunar_disc(cx, cy, r, kind):
    if kind == "total":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED_MOON}"/>')
        a(f'<circle cx="{cx-r*0.3:.1f}" cy="{cy-r*0.2:.1f}" r="{r*0.22:.1f}" fill="#7c2d12" opacity="0.6"/>')
    elif kind == "partial":
        cid = f"lp{int(cx)}"
        a(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e7e5e4"/>')
        a(f'<circle cx="{cx-r*1.1:.1f}" cy="{cy-r*0.5:.1f}" r="{r*1.5:.1f}" fill="#7c2d12" opacity="0.85" clip-path="url(#{cid})"/>')
    else:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#a8a29e"/>')
        a(f'<circle cx="{cx+r*0.3:.1f}" cy="{cy+r*0.2:.1f}" r="{r*0.22:.1f}" fill="#78716c" opacity="0.6"/>')


def build(path):
    begin()
    header(6, "Eclipses do Sol e da Lua", "Acontecem quando o Sol, a Terra e a Lua ficam exatamente alinhados", SHADOWC)
    # ---- eclipse do Sol
    space(40, 160, 900, 480, seed=21)
    label(70, 200, "ECLIPSE DO SOL · em Lua Nova", "#fde68a", 16, 800)
    label(70, 222, "Sol → Lua → Terra: a sombra da Lua cai sobre a Terra", DIM, 13.5, 600)
    sy = 370
    sun(175, sy, 72)
    mx, ex = 560, 820
    poly([(mx, sy - 14), (mx, sy + 14), (ex - 62, sy + 74), (ex - 62, sy - 74)], "#64748b", 0.35)   # penumbra
    poly([(mx, sy - 14), (mx, sy + 14), (ex - 70, sy + 2), (ex - 70, sy - 2)], "#020617", 0.9)      # umbra
    earth(ex, sy, 72, sun_deg=180, axis=False, equator=False)
    a(f'<ellipse cx="{ex-70}" cy="{sy}" rx="4" ry="5" fill="#020617"/>')
    a(f'<ellipse cx="{ex-66}" cy="{sy}" rx="9" ry="56" fill="#0f172a" opacity="0.45"/>')
    moon(mx, sy, 16, sun_deg=180)
    label(mx, sy - 34, "Lua", LIGHT, 14, 800, "middle")
    label(ex, sy - 92, "Terra", LIGHT, 14, 800, "middle")
    label(650, 290, "penumbra", "#cbd5e1", 13, 700, "middle")
    line(700, sy + 4, 700, 438, "#cbd5e1", 1.4)
    label(700, 456, "umbra", "#cbd5e1", 13, 700, "middle")
    for k, (kind, t, sub) in enumerate((("total", "Total", "dentro da umbra"),
                                         ("annular", "Anular", "Lua mais longe: anel de fogo"),
                                         ("partial", "Parcial", "na penumbra"))):
        cx = 180 + k * 290
        solar_disc(cx, 540, 30, kind)
        label(cx + 50, 534, t, LIGHT, 15, 800)
        label(cx + 50, 554, sub, DIM, 12.5, 600)
    para(70, 604, "A sombra total é estreita: no máximo cerca de 270 km. Só quem está nessa faixa vê o eclipse total.", 840, 13.5, 600, LIGHT, 1.4)
    # ---- eclipse da Lua
    space(980, 160, 900, 480, seed=23)
    label(1010, 200, "ECLIPSE DA LUA · em Lua Cheia", "#fdba74", 16, 800)
    label(1010, 222, "Sol → Terra → Lua: a Lua entra na sombra da Terra", DIM, 13.5, 600)
    sun(1115, sy, 72)
    ex2, mx2 = 1440, 1770
    poly([(ex2, sy - 58), (ex2, sy + 58), (1860, sy + 104), (1860, sy - 104)], "#64748b", 0.3)   # penumbra
    poly([(ex2, sy - 58), (ex2, sy + 58), (1860, sy + 30), (1860, sy - 30)], "#020617", 0.85)    # umbra
    earth(ex2, sy, 58, sun_deg=180, axis=False, equator=False)
    a(f'<circle cx="{mx2}" cy="{sy}" r="20" fill="{RED_MOON}"/>')
    label(ex2, sy - 78, "Terra", LIGHT, 14, 800, "middle")
    label(mx2, sy - 44, "Lua", LIGHT, 14, 800, "middle")
    label(1620, 300, "penumbra", "#cbd5e1", 13, 700, "middle")
    label(1600, sy + 5, "umbra", "#cbd5e1", 13, 700, "middle")
    for k, (kind, t, sub) in enumerate((("total", "Total", "Lua avermelhada"),
                                         ("partial", "Parcial", "só uma parte na umbra"),
                                         ("penumbral", "Penumbral", "escurece pouco"))):
        cx = 1120 + k * 290
        lunar_disc(cx, 540, 30, kind)
        label(cx + 50, 534, t, LIGHT, 15, 800)
        label(cx + 50, 554, sub, DIM, 12.5, 600)
    para(1010, 604, "Vê-se de toda a metade da Terra onde é noite. A cor vem da luz do Sol filtrada pela atmosfera da Terra.", 840, 13.5, 600, LIGHT, 1.4)
    # ---- porque não todos os meses
    y = 660
    card(40, y, 900, 360, INDIGO)
    text(68, y + 38, "Porque não há eclipses todos os meses", 18.5, 800, INDIGO)
    para(68, y + 64, "A órbita da Lua está inclinada cerca de 5° em relação à da Terra. Na maior parte das Luas Novas e Cheias, a Lua passa um pouco acima ou abaixo da sombra.", 844, 14.5, 400, INK, 1.42)
    # esquema de lado
    space(68, y + 124, 844, 146, r=12, seed=31, n=40)
    by = y + 205
    a(f'<line x1="100" y1="{by}" x2="880" y2="{by}" stroke="#fde68a" stroke-width="1.6" stroke-dasharray="6 6" opacity="0.7"/>')
    label(110, by - 10, "plano da órbita da Terra", "#fde68a", 12.5, 700)
    for k, (dx, dy, ok, t) in enumerate(((320, -36, False, "Lua Nova comum: a sombra passa ao lado"),
                                          (700, 0, True, "Lua Nova perto de um nodo: eclipse"))):
        ex_ = dx + 90
        earth(ex_, by, 26, sun_deg=180, axis=False, equator=False)
        a(f'<line x1="{dx-120}" y1="{by-dy*-1.6:.1f}" x2="{ex_+60}" y2="{by+dy*0.9:.1f}" stroke="#cbd5e1" stroke-width="1.4" opacity="0.7"/>')
        moon(dx, by + dy, 9, sun_deg=180, night=False)
        poly([(dx, by + dy - 6), (dx, by + dy + 6), (ex_ - 24, by + dy + 1), (ex_ - 24, by + dy - 1)], "#020617" if ok else "#475569", 0.9)
        label(dx - 30, y + 258, t, "#86efac" if ok else "#fca5a5", 13, 700, "middle")
    para(68, y + 300, "Os alinhamentos só acontecem perto dos nodos, os dois pontos onde as órbitas se cruzam: cerca de duas vezes por ano.", 844, 14.5, 700, INK, 1.42)
    # ---- 400 vezes
    card(960, y, 450, 360, AMBER)
    text(988, y + 38, "Uma coincidência: 400 vezes", 18.5, 800, AMBER)
    para(988, y + 66, "O Sol é cerca de 400 vezes maior do que a Lua, mas também está cerca de 400 vezes mais longe. Por isso os dois parecem ter o mesmo tamanho no céu, cerca de meio grau.", 394, 14.5, 400, INK, 1.42)
    eye_y = y + 190
    a(f'<ellipse cx="992" cy="{eye_y}" rx="12" ry="8" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="994" cy="{eye_y}" r="4" fill="{INK}"/>')
    for sgn in (-1, 1):
        a(f'<line x1="1004" y1="{eye_y}" x2="1360" y2="{eye_y+sgn*30}" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="4 4"/>')
    a(f'<circle cx="1360" cy="{eye_y}" r="30" fill="#fbbf24"/>')
    a(f'<circle cx="1066" cy="{eye_y}" r="5.3" fill="#78716c"/>')
    text(1066, eye_y + 30, "Lua", 12.5, 700, MUTED, "middle")
    text(1360, eye_y + 50, "Sol", 12.5, 700, MUTED, "middle")
    para(988, y + 262, "Quando a Lua está mais longe da Terra, parece um pouco mais pequena e não tapa o Sol todo: o eclipse é anular.", 394, 14.5, 700, INK, 1.42)
    # ---- segurança
    card(1430, y, 450, 360, RED)
    text(1458, y + 38, "Proteger os olhos", 18.5, 800, RED)
    bullets(1458, y + 70, ["Nunca olhar para o Sol sem óculos de eclipse com a norma ISO 12312-2, nem mesmo durante um eclipse parcial.",
                           "Óculos de sol, radiografias ou telemóveis não protegem.",
                           "Uma alternativa segura: projetar a imagem do Sol através de um pequeno furo num cartão.",
                           "O eclipse da Lua pode ver-se à vista desarmada, sem qualquer risco."], 394, 14.5, INK, RED)
    footer(6, "Esquemas fora de escala. Há entre 4 e 7 eclipses por ano, somando os do Sol e os da Lua.")
    end(path)
