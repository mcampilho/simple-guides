"""Parte 5: as fases da Lua."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *

PHASES = ["Lua Nova", "Lua Crescente", "Quarto Crescente", "Crescente Gibosa",
          "Lua Cheia", "Minguante Gibosa", "Quarto Minguante", "Lua Minguante"]
DAYS = ["dia 0", "dia 4", "dia 7", "dia 11", "dia 15", "dia 18", "dia 22", "dia 26"]


def build(path):
    begin()
    header(5, "As fases da Lua", "Metade da Lua está sempre iluminada; o que muda é quanto dessa metade vemos da Terra", INDIGO)
    space(40, 160, 1160, 860, seed=9)
    # Sol à esquerda
    rays(70, 600, 300, 600, 9, 600, "#fde68a", 0.25, 2)
    label(70, 200, "← LUZ DO SOL", "#fde68a", 15, 800)
    label(1170, 200, "VISTA DE CIMA DO POLO NORTE", DIM, 14, 800, "end")
    cx, cy, R, R2 = 640, 600, 215, 320
    orbit(cx, cy, R, R, "#94a3b8", 2, "6 6", 0.8)
    earth(cx, cy, 52, sun_deg=180, axis=False, equator=False)
    # seta de órbita (anti-horário visto de cima)
    a0, a1 = math.radians(160), math.radians(115)
    Rr = R - 34
    a(f'<path d="M{cx+Rr*math.cos(a0):.1f} {cy+Rr*math.sin(a0):.1f} A{Rr} {Rr} 0 0 0 {cx+Rr*math.cos(a1):.1f} {cy+Rr*math.sin(a1):.1f}" fill="none" stroke="#fde68a" stroke-width="2.6" marker-end="url(#ah-fde68a)"/>')
    for k in range(8):
        ang = math.radians(180 - 45 * k)
        mx, my = cx + R * math.cos(ang), cy + R * math.sin(ang)
        moon(mx, my, 24, sun_deg=180, night=True)
        ix, iy = cx + R2 * math.cos(ang), cy + R2 * math.sin(ang)
        moon_phase(ix, iy, 40, k / 8)
        # posição do rótulo
        c, s = math.cos(ang), math.sin(ang)
        if abs(s) > 0.9:                      # em cima / em baixo
            ty = iy + (62 if s > 0 else -76)
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
        elif abs(c) > 0.9:                    # esquerda / direita
            ty = iy + 64
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
        else:
            ty = iy + (62 if s > 0 else -76)
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
    para(70, 960, "Por dentro: a Lua vista do espaço. Por fora: como a vemos da Terra no hemisfério norte.", 560, 13.5, 600, DIM, 1.4)
    # coluna da direita
    x, w = 1220, 660
    card(x, 160, w, 170, INDIGO)
    text(x + 28, 198, "Porque o mês lunar tem 29,5 dias", 18.5, 800, INDIGO)
    para(x + 28, 226, "A Lua dá uma volta à Terra em 27,3 dias. Mas, entretanto, a Terra avançou na órbita à volta do Sol e a Lua precisa de mais uns 2 dias para voltar a ficar alinhada com o Sol. De Lua Nova a Lua Nova vão 29,5 dias.", w - 56, 14.5, 400, INK, 1.42)
    card(x, 350, w, 280, VIOLET)
    text(x + 28, 388, "«A Lua é mentirosa»", 18.5, 800, VIOLET)
    para(x + 28, 416, "No hemisfério norte, quando parece um D está a crescer; quando parece um C está a decrescer.", 330, 14.5, 400, INK, 1.42)
    for k, (p, t1, t2) in enumerate(((0.18, "parece um D", "mas é crescente"), (0.82, "parece um C", "mas é minguante"))):
        mx = x + 440 + k * 124
        a(f'<rect x="{mx-56}" y="420" width="112" height="186" rx="12" fill="{SPACE}"/>')
        moon_phase(mx, 494, 34, p)
        text(mx, 556, t1, 12, 700, LIGHT, "middle")
        text(mx, 574, t2, 12, 700, "#c4b5fd", "middle")
    para(x + 28, 520, "No hemisfério sul é ao contrário, e perto do equador a Lua crescente parece um sorriso.", 330, 14.5, 400, INK, 1.42)
    card(x, 650, w, 370, TEAL)
    text(x + 28, 688, "Quando a podemos ver", 18.5, 800, TEAL)
    rows = [("Lua Nova", "nasce e põe-se com o Sol: não se vê"),
            ("Quarto Crescente", "visível à tarde e no início da noite"),
            ("Lua Cheia", "nasce ao pôr do Sol e fica toda a noite"),
            ("Quarto Minguante", "nasce por volta da meia-noite, vê-se de manhã")]
    yy = 712
    for k, (n, t) in enumerate(rows):
        rect(x + 28, yy, w - 56, 52, tint(TEAL, .9) if k % 2 == 0 else "#fff", None, 0, 8)
        moon_phase(x + 56, yy + 26, 17, (0, 0.25, 0.5, 0.75)[k])
        text(x + 86, yy + 32, n, 15, 800, shade(TEAL, .2))
        text(x + 276, yy + 32, t, 14.5, 400, INK)
        yy += 56
    para(x + 28, yy + 22, "A Lua nasce, em média, cerca de 50 minutos mais tarde em cada dia que passa.", w - 56, 14.5, 700, INK, 1.42)
    footer(5, "Dias contados a partir da Lua Nova, arredondados. O ciclo completo (mês sinódico) dura em média 29,53 dias.")
    end(path)
