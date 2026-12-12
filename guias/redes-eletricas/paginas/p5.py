"""Parte 5: os níveis de tensão."""
from nucleo import *
from ilustracoes import *
from ..local import *

LEVELS = [
    ("Muito alta tensão (MAT)", "mais de 110 kV", "400 · 220 · 150 kV", MAT,
     "As autoestradas da eletricidade: ligam as grandes centrais, as subestações principais e as interligações com Espanha.",
     "centenas de km", "REN"),
    ("Alta tensão (AT)", "de 45 a 110 kV", "60 kV", AT,
     "Leva a energia da rede de transporte às subestações de cada região e alimenta grandes indústrias.",
     "dezenas de km", "E-Redes"),
    ("Média tensão (MT)", "de 1 a 45 kV", "30 · 15 · 10 kV", MT,
     "Percorre concelhos e freguesias e liga os postos de transformação, fábricas médias, hospitais e centros comerciais.",
     "de poucos a dezenas de km", "E-Redes"),
    ("Baixa tensão (BT)", "até 1 kV", "400 / 230 V", BT,
     "A rede das ruas: liga cada casa, loja e pequeno escritório ao posto de transformação mais próximo.",
     "até algumas centenas de metros", "E-Redes"),
]


def icon(i, cx, by):
    if i == 0:
        pylon(cx, by, 112)
    elif i == 1:
        pylon(cx, by, 92, "#7c8a9d")
    elif i == 2:
        p = pole(cx, by, 108)
        wires([(cx - 70, p[0][1] + 6)], [p[0]], MT, 0.0, 2.2)
    else:
        p = pole(cx, by, 84, "#92400e")
        a(f'<path d="M{cx} {by-70} q40 10 80 0" fill="none" stroke="#334155" stroke-width="2.4"/>')
        a(f'<path d="M{cx} {by-64} q-40 10 -80 0" fill="none" stroke="#334155" stroke-width="2.4"/>')


def build(path):
    begin()
    header(5, "Os níveis de tensão", "A eletricidade desce por degraus, como a água por canalizações cada vez mais pequenas", AT)
    rh, gap = 148, 14
    for i, (name, rng, volts, c, uso, alc, op) in enumerate(LEVELS):
        y = 160 + i * (rh + gap)
        card(40, y, 1840, rh, c)
        rect(52, y + 12, 220, rh - 24, tint(c, .92), None, 0, 12)
        icon(i, 162, y + rh - 22)
        yy = para(300, y + 46, name, 340, 20, 800, c, 1.2)
        text(300, yy + 6, rng, 16, 600, MUTED)
        text(670, y + 40, "TENSÕES EM PORTUGAL", 12, 800, MUTED, extra='letter-spacing="1.5"')
        text(670, y + 88, volts, 27, 800, shade(c, .15), raw=True)
        para(1030, y + 46, uso, 450, 15, 400, INK, 1.42)
        text(1520, y + 40, "ALCANCE TÍPICO", 12, 800, MUTED, extra='letter-spacing="1.5"')
        para(1520, y + 66, alc, 330, 15.5, 700, INK, 1.3)
        text(1520, y + 108, "OPERADOR", 12, 800, MUTED, extra='letter-spacing="1.5"')
        pill(1520 + (38 if op == "REN" else 45), y + 128, op, c, "#fff", 13, 800, 12, 76 if op == "REN" else 90)
    # --- quem faz o quê
    y, h = 826, 204
    card(40, y, 1230, h, TEAL)
    text(68, y + 36, "Quem faz o quê em Portugal", 18.5, 800, TEAL)
    boxes = [("Produtores", "centrais de todos os tipos", GEN), ("REN", "transporta em MAT", MAT),
             ("E-Redes", "distribui em AT, MT e BT", MT), ("Clientes", "casas, lojas e fábricas", BT)]
    bw, gp = 250, 56
    for i, (t, s, c) in enumerate(boxes):
        x = 68 + i * (bw + gp)
        rect(x, y + 58, bw, 84, tint(c, .9), c, 2, 14)
        text(x + bw / 2, y + 94, t, 20, 800, shade(c, .15), "middle")
        text(x + bw / 2, y + 120, s, 14, 600, INK, "middle")
        if i < 3:
            arrow(x + bw + 6, y + 100, x + bw + gp - 6, y + 100, c, 3)
    rect(68, y + 156, 1174, 34, "#f8fafc", LINE, 2, 10, dash=True)
    text(655, y + 179, "O comercializador é a empresa que vende a energia e envia a fatura; a eletricidade passa sempre pelas mesmas redes.", 14, 600, MUTED, "middle")
    # --- analogia
    rect(1290, y, 590, h, tint(WATER, .9), None, 0, 18)
    a(f'<path d="M1322 {y+24} q-11,15 -11,22 a11,11 0 0 0 22,0 q0,-7 -11,-22 z" fill="{WATER}"/>')
    text(1348, y + 44, "NA ANALOGIA DA ÁGUA", 12.5, 800, shade(WATER, .2), extra='letter-spacing="1.5"')
    for i, (c, k, v) in enumerate(((MAT, "MAT", "grandes adutoras entre regiões"), (AT, "AT", "condutas regionais"),
                                   (MT, "MT", "redes das cidades e vilas"), (BT, "BT", "ramais e torneiras de casa"))):
        yy = y + 84 + i * 29
        pill(1340, yy - 4, k, c, "#fff", 13, 800, 10, 54)
        text(1384, yy, v, 15, 600, INK)
    footer(5, "Classificação das tensões usada na regulação portuguesa (REN: Rede Nacional de Transporte; E-Redes: Rede Nacional de Distribuição).")
    end(path)
