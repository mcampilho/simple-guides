"""Parte 1: do movimento à eletricidade."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def alternator(cx, cy, rot=28):
    """Corte de um gerador: estator com bobinas e rotor (íman) a girar."""
    R = 150
    a(f'<circle cx="{cx}" cy="{cy}" r="{R+26}" fill="#e2e8f0" stroke="#94a3b8" stroke-width="3"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{R-4}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>')
    for k in range(4):
        ang = k * 90
        a(f'<g transform="rotate({ang} {cx} {cy})">')
        a(f'<rect x="{cx+R-62}" y="{cy-30}" width="52" height="60" rx="8" fill="#d97706" stroke="#92400e" stroke-width="2"/>')
        for j in range(4):
            a(f'<path d="M{cx+R-56+j*11} {cy-26} v52" stroke="#fcd34d" stroke-width="2" opacity="0.8"/>')
        a('</g>')
    a(f'<g transform="rotate({rot} {cx} {cy})">')
    a(f'<circle cx="{cx}" cy="{cy}" r="82" fill="#cbd5e1"/>')
    a(f'<path d="M{cx} {cy-70} H{cx-24} A24 24 0 0 0 {cx-24} {cy+70} H{cx} Z" fill="#dc2626"/>')
    a(f'<path d="M{cx} {cy-70} H{cx+24} A24 24 0 0 1 {cx+24} {cy+70} H{cx} Z" fill="#2563eb"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="#64748b" stroke-width="3"/>')
    a('</g>')
    # N e S ficam na vertical (letras não rodam)
    ang = math.radians(rot)
    for s_, c_, ch in ((-1, "#fff", "N"), (1, "#fff", "S")):
        text(cx + s_ * 38 * math.cos(ang) , cy + s_ * 38 * math.sin(ang) + 9, ch, 26, 800, c_, "middle", raw=True)
    a(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#475569"/>')
    a(f'<path d="M{cx-130} {cy-150} A200 200 0 0 1 {cx-40} {cy-196}" fill="none" stroke="{GEN}" stroke-width="4" marker-end="url(#ah-d97706)"/>')


def turbine_rotor(cx, cy, r=60, rot=0):
    for k in range(6):
        ang = math.radians(rot + k * 60)
        a(f'<path d="M{cx} {cy} L{cx+r*math.cos(ang-0.22):.1f} {cy+r*math.sin(ang-0.22):.1f} L{cx+r*math.cos(ang+0.22):.1f} {cy+r*math.sin(ang+0.22):.1f} Z" fill="#94a3b8" stroke="#475569" stroke-width="1.6" stroke-linejoin="round"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#475569"/>')


def sine(x, y, w, amp, color, cycles=2, phase=0, sw=3.5):
    pts = []
    for i in range(0, 121):
        t = i / 120
        pts.append(f"{x+t*w:.1f},{y-amp*math.sin(2*math.pi*(cycles*t+phase)):.1f}")
    a(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')


def build(path):
    begin()
    header(1, "Do movimento à eletricidade", "Quase todas as centrais fazem o mesmo: fazem girar um íman dentro de bobinas", GEN)
    # painel do gerador
    card(40, 160, 1180, 505, GEN)
    text(78, 202, "O gerador: um íman a girar dentro de bobinas", 20, 800, GEN)
    cx, cy = 470, 415
    # turbina e veio
    turbine_rotor(130, cy, 66, 12)
    a(f'<rect x="196" y="{cy-9}" width="{cx-196-100}" height="18" fill="#94a3b8" stroke="#64748b" stroke-width="1.6"/>')
    text(130, cy + 108, "turbina", 15, 800, MUTED, "middle")
    para(130, cy + 128, "movida por vapor, água ou vento", 150, 13, 500, MUTED, 1.3, "middle")
    alternator(cx, cy)
    text(cx, cy + 206, "gerador", 15, 800, MUTED, "middle")
    text(cx, cy + 228, "íman (rotor) dentro de bobinas (estator)", 13, 500, MUTED, "middle")
    # ligação à lâmpada e gráfico
    a(f'<path d="M{cx+176} {cy-40} H770 M{cx+176} {cy+40} H770" stroke="{GEN}" stroke-width="4" fill="none"/>')
    bulb(810, cy, 24, True)
    rect(700, 228, 490, 122, "#f8fafc", LINE, 2, 12)
    text(715, 251, "TENSÃO PRODUZIDA", 12.5, 800, MUTED, extra='letter-spacing="1.5"')
    a(f'<path d="M718 296 H1170" stroke="#cbd5e1" stroke-width="2"/>')
    sine(718, 296, 440, 28, ACC, 2)
    text(1170, 340, "sobe e desce com cada volta", 13, 600, MUTED, "end")
    for i, t_ in enumerate(("A turbina faz girar o rotor", "O campo magnético muda junto das bobinas", "Nas bobinas surge tensão alternada")):
        badge(722, 516 + i * 46, i + 1, GEN, 15, 16)
        text(750, 522 + i * 46, t_, 16, 700, INK)
    # princípio e analogia
    info(1240, 160, 640, 170, GEN, "Princípio de Faraday (1831)",
         "Um íman em movimento junto de um fio empurra os eletrões do fio: aparece uma corrente. Mais voltas de fio e um íman mais forte dão mais tensão. É a energia do movimento a ser convertida em energia elétrica.")
    card(1240, 345, 640, 320, WATER)
    text(1268, 383, "A analogia da água, em todo o guia", 18.5, 800, WATER)
    rows = [("Tensão (volt, V)", "pressão da água"), ("Corrente (ampere, A)", "caudal (litros por segundo)"),
            ("Potência (watt, W)", "pressão × caudal"), ("Gerador", "bomba que dá pressão"),
            ("Fio condutor", "cano"), ("Transformador", "válvula redutora de pressão")]
    for i, (k, v) in enumerate(rows):
        yy = 424 + i * 38
        if i % 2 == 0:
            rect(1262, yy - 22, 596, 34, tint(WATER, .92), None, 0, 8)
        text(1276, yy, k, 15, 800, INK)
        text(1556, yy, "≈", 15, 800, WATER, "middle", raw=True)
        text(1580, yy, v, 15, 600, shade(WATER, .2))
    para(1268, 650, "Quando a analogia falha, o guia diz.", 580, 13, 500, MUTED, 1.3)
    # o que faz girar a turbina
    y, h = 685, 345
    w = 445
    items = [
        ("Vapor", GEN, "Carvão, gás, nuclear, biomassa e geotermia aquecem água. O vapor sob pressão empurra as pás da turbina. É o caso da maior parte da eletricidade do mundo."),
        ("Água", WATER, "Uma barragem, a maré ou as ondas fazem a água empurrar diretamente a turbina. Não há combustão nem vapor: só a energia da queda ou da corrente."),
        ("Vento", TEAL, "O vento faz rodar as pás do aerogerador. Um multiplicador de velocidade ou um gerador especial transforma a rotação lenta em eletricidade."),
        ("Luz, sem peças a girar", AMBER, "Uma célula solar de silício converte luz diretamente em eletricidade, sem turbina nem íman. Produz corrente contínua: vê a página 3."),
    ]
    for i, (t, c, body) in enumerate(items):
        x = 40 + i * (w + 20)
        card(x, y, w, h, c)
        yy = para(x + 28, y + 38, t, w - 56, 19, 800, c, 1.25)
        para(x + 28, yy + 8, body, w - 56, 14.5, 400, INK, 1.42)
    gy = y + h - 22
    thermal_plant(40 + 150, gy, 0.75)
    dam(40 + 465 + 150, gy, 180, 110)
    wind_turbine(40 + 2 * 465 + 220, gy, 110, 20)
    solar_array(40 + 3 * 465 + 220, gy, 260, 80)
    footer(1, "Energia primária: a que vem da natureza (água, vento, Sol, combustíveis). A elétrica é uma forma de a transportar.")
    end(path)
