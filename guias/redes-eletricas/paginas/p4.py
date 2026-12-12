"""Parte 4: porque a alta tensão."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(4, "Porquê a alta tensão", "Para a mesma potência, mais tensão quer dizer menos corrente e muito menos perdas", MAT)
    # --- painel principal
    card(40, 160, 1180, 540, MAT)
    text(78, 202, "Transportar 10 MW de três maneiras", 20, 800, MAT)
    para(78, 226, "A corrente é a potência a dividir pela tensão. O cobre de que o cabo precisa cresce com a corrente.", 1080, 14.5, 500, MUTED, 1.3)
    cols = [("400 V", BT, "25 000 A", 25000, "×1 000 000"), ("20 kV", MT, "500 A", 500, "×400"), ("400 kV", MAT, "25 A", 25, "×1")]
    cw = 360
    for i, (v, c, amp, cur, loss) in enumerate(cols):
        cx = 78 + 30 + i * 380 + cw / 2 - 20
        pill(cx, 276, v, c, "#fff", 18, 800, 18)
        text(cx, 336, amp, 38, 800, shade(c, .15), "middle", raw=True)
        text(cx, 362, "corrente", 14, 600, MUTED, "middle")
        r = 3.4 * math.sqrt(cur / 25)
        cy = 535
        a(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#d97706" stroke="#92400e" stroke-width="2"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{max(r*0.55,1.5):.1f}" fill="#f59e0b" opacity="0.7"/>')
        if cur == 25:
            a(f'<path d="M{cx} {cy-10} V{cy-40}" stroke="{MUTED}" stroke-width="1.6"/>')
            text(cx, cy - 48, "um fio fino, quase invisível", 14, 600, MUTED, "middle")
        rect(cx - 150, 652, 300, 38, tint(c, .9), None, 0, 10)
        text(cx - 136, 677, "perdas", 14, 600, INK)
        text(cx + 138, 677, loss, 18, 800, shade(c, .15), "end", raw=True)
    text(98, 400, "secção de cobre (área proporcional à corrente)", 13.5, 700, MUTED)
    # --- fórmulas
    card(1240, 160, 640, 215, MAT)
    text(1268, 200, "Duas fórmulas chegam", 18.5, 800, MAT)
    text(1268, 262, "P = U × I", 46, 800, INK, raw=True)
    text(1540, 252, "potência = tensão × corrente", 15, 600, MUTED)
    text(1268, 320, "Perdas = R × I²", 36, 800, RED)
    text(1630, 312, "R é a resistência do fio", 15, 600, MUTED)
    para(1268, 350, "Dividir a corrente por 1000 divide as perdas por um milhão.", 580, 14.5, 700, INK, 1.4)
    analogy(1240, 390, 640, 150,
            "Para a mesma potência, há um cano fino com muita pressão e pouco caudal, ou um cano enorme com pouca pressão e muito caudal. O atrito no cano cresce depressa com o caudal: por isso se transporta a pressão alta.")
    card(1240, 552, 640, 148, MAT)
    text(1268, 590, "Valores simplificados", 18.5, 800, MAT)
    para(1268, 616, "Na rede trifásica, P = √3 × U × I; as conclusões são as mesmas. As tensões de 20 kV e 400 kV são exemplos.", 580, 14.5, 400, INK, 1.42)
    # --- linha de baixo
    y, h, w = 720, 310, 600
    x = 40
    info(x, y, w, h, TEAL, "Porque não subir ainda mais?",
         "Quanto maior a tensão, maiores têm de ser os isoladores, as torres e as distâncias de segurança, e mais caros são os transformadores. Em Portugal o máximo é 400 kV. A China tem linhas de 1100 kV.")
    pylon(x + 480, y + h - 14, 170)
    x = 660
    info(x, y, w, h, GEN, "Quanto se perde?",
         "Mesmo com a alta tensão, em média 5 a 10 % da eletricidade perde-se entre a central e a casa, sobretudo em calor nos fios. Cada transformador grande perde menos de 1 %.")
    fact(x + 28, y + h - 120, 260, 100, "5 a 10 %", "perdas médias na rede", GEN, 28)
    x = 1280
    card(x, y, w, h, WATER)
    text(x + 28, y + 38, "Ordens de grandeza", 18.5, 800, WATER)
    for i, (k, v) in enumerate((("Uma casa, na ponta", "3 a 7 kW"), ("Um aerogerador em terra", "3 a 6 MW"),
                                ("Um reator nuclear", "≈ 1 GW"), ("Portugal, na ponta do consumo", "≈ 9 GW"))):
        yy = y + 84 + i * 52
        rect(x + 24, yy - 26, w - 48, 40, tint(WATER, .92 if i % 2 == 0 else .96), None, 0, 8)
        text(x + 40, yy, k, 15, 700, INK)
        text(x + w - 40, yy, v, 17, 800, shade(WATER, .2), "end")
    text(x + 28, y + h - 22, "1 kW = 1000 W; 1 MW = 1000 kW; 1 GW = 1000 MW", 13, 500, MUTED)
    footer(4, "Resistência do cabo e potência constantes; cobre proporcional à corrente.")
    end(path)
