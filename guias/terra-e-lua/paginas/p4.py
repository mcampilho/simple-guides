"""Parte 4: a Lua, a sua rotação e a face que nunca vemos."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def marked_moon(cx, cy, r, face_deg):
    """Lua com uma marca vermelha na face que aponta para face_deg (0 = direita, 90 = baixo)."""
    moon(cx, cy, r, sun_deg=180, night=True)
    t = math.radians(face_deg)
    mx, my = cx + math.cos(t) * r * 0.62, cy + math.sin(t) * r * 0.62
    a(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r*0.3:.1f}" fill="#e11d48" stroke="#fff" stroke-width="2"/>')


def scene(x0, w, rotating):
    cx, cy, R, mr = x0 + w / 2, 430, 165, 30
    orbit(cx, cy, R, R, "#94a3b8", 2, "6 6", 0.8)
    earth(cx, cy, 46, sun_deg=180, axis=False, equator=False)
    for k, ang in enumerate((0, 90, 180, 270)):
        mx, my = cx + R * math.cos(math.radians(ang)), cy + R * math.sin(math.radians(ang))
        face = ang + 180 if rotating else 0
        marked_moon(mx, my, mr, face)
        sees = rotating or ang == 180
        col = "#86efac" if sees else "#fca5a5"
        # linha de vista da Terra
        line(cx + 52 * math.cos(math.radians(ang)), cy + 52 * math.sin(math.radians(ang)),
             mx - (mr + 6) * math.cos(math.radians(ang)), my - (mr + 6) * math.sin(math.radians(ang)), col, 1.6, "3 5")
    # seta de órbita
    a0, a1 = math.radians(320), math.radians(250)
    Rr = R + 48
    x0_, y0_ = cx + Rr * math.cos(a0), cy + Rr * math.sin(a0)
    x1_, y1_ = cx + Rr * math.cos(a1), cy + Rr * math.sin(a1)
    a(f'<path d="M{x0_:.1f} {y0_:.1f} A{Rr} {Rr} 0 0 0 {x1_:.1f} {y1_:.1f}" fill="none" stroke="#fde68a" stroke-width="2.6" marker-end="url(#ah-fde68a)"/>')


def build(path):
    begin()
    header(4, "A Lua e a face que nunca vemos", "A Lua roda sobre si mesma exatamente ao mesmo ritmo a que dá a volta à Terra", MOONC)
    space(40, 160, 1840, 520, seed=5)
    a(f'<line x1="960" y1="190" x2="960" y2="650" stroke="#334155" stroke-width="2"/>')
    label(80, 205, "SE A LUA NÃO RODASSE", "#fca5a5", 16, 800)
    para(80, 232, "A marca apontaria sempre para o mesmo lado do espaço. Da Terra veríamos a Lua toda ao longo do mês.", 380, 13.5, 600, DIM, 1.4)
    label(1000, 205, "O QUE ACONTECE DE FACTO", "#86efac", 16, 800)
    para(1000, 232, "Uma volta sobre si mesma por cada volta à Terra: a marca está sempre virada para nós.", 380, 13.5, 600, DIM, 1.4)
    scene(480, 480, False)
    scene(1400, 480, True)
    label(560, 660, "a marca só está virada para a Terra numa das posições", "#fca5a5", 13.5, 700, "middle")
    label(1480, 660, "a marca está sempre virada para a Terra", "#86efac", 13.5, 700, "middle")
    # Sol à esquerda (indicação)
    label(80, 640, "← luz do Sol", "#fde68a", 14, 700)
    # números
    y = 700
    fw = 445
    facts = [("27,3 dias", "uma volta à Terra e, ao mesmo tempo, uma volta sobre si mesma", MOONC),
             ("384 400 km", "distância média: cabem cerca de 30 Terras pelo meio", INDIGO),
             ("3474 km", "diâmetro da Lua, pouco mais de um quarto do da Terra (12 742 km)", TEAL),
             ("3,8 cm/ano", "a Lua afasta-se lentamente, medido com laser desde 1969", ORANGE)]
    for k, (big, small, col) in enumerate(facts):
        fact(40 + k * (fw + 20), y, fw, 130, big, small, col, 30)
    y = 850
    info(40, y, 600, 170, MOONC, "Porque ficou assim: bloqueio de maré",
         "A gravidade da Terra deformou ligeiramente a Lua jovem, que rodava mais depressa. Esse esforço foi-a travando ao longo de milhões de anos, até a rotação ficar acertada com a órbita.", 14)
    info(660, y, 600, 170, VIOLET, "Vemos um pouco mais de metade: 59%",
         "A órbita não é um círculo perfeito e está inclinada. A Lua parece balançar um pouco (libração) e, ao longo do tempo, deixa espreitar parte da face escondida.", 14)
    info(1280, y, 600, 170, AMBER, "A face escondida não é escura",
         "Recebe tanta luz do Sol como a outra: está iluminada na Lua Nova, quando não a vemos. Foi fotografada pela primeira vez em 1959, pela sonda Luna 3.", 14)
    footer(4, "Esquema fora de escala. A marca vermelha é imaginária e serve só para acompanhar a mesma face da Lua.")
    end(path)
