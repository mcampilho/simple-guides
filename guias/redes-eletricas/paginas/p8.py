"""Parte 8: equilíbrio da rede, números e fontes."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def balance(cx, cy):
    """Balança: produção de um lado, consumo do outro, frequência ao centro."""
    a(f'<path d="M{cx-34} {cy+130} L{cx} {cy} L{cx+34} {cy+130} Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2.4" stroke-linejoin="round"/>')
    a(f'<rect x="{cx-200}" y="{cy-5}" width="400" height="10" rx="5" fill="#475569"/>')
    for sx in (-1, 1):
        px = cx + sx * 170
        a(f'<path d="M{px} {cy} L{px-44} {cy+64} M{px} {cy} L{px+44} {cy+64}" stroke="#64748b" stroke-width="2"/>')
        a(f'<path d="M{px-52} {cy+64} H{px+52} q-8 22 -26 22 h-0 q-18 0 -26 -22" fill="#94a3b8" stroke="#475569" stroke-width="2" transform="translate(0 0)"/>')
    wind_turbine(cx - 170, cy + 64, 72, 25)
    dwelling(cx + 170, cy + 64, 64, 46, "#b45309")
    a(f'<circle cx="{cx}" cy="{cy-58}" r="36" fill="#fff" stroke="{TEAL}" stroke-width="4"/>')
    text(cx, cy - 56, "50", 24, 800, TEAL, "middle", raw=True)
    text(cx, cy - 36, "Hz", 14, 800, TEAL, "middle", raw=True)
    text(cx - 170, cy + 118, "produção", 15, 800, GEN, "middle")
    text(cx + 170, cy + 118, "consumo", 15, 800, BT, "middle")


def demand_graph(x, y, w, h):
    """Curva ilustrativa do consumo ao longo de um dia, com a produção solar."""
    def g(t, m, s):
        return math.exp(-((t - m) ** 2) / (2 * s * s))
    def dem(t):
        return 0.38 + 0.25 * g(t, 9, 2.2) + 0.40 * g(t, 20.5, 2.4)
    def sol(t):
        return 0.62 * g(t, 13, 2.6)
    a(f'<path d="M{x} {y+h} V{y} M{x} {y+h} H{x+w}" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    pts = [(x + t / 24 * w, y + h - dem(t) * h * 1.15) for t in [i * 0.25 for i in range(97)]]
    area = [(px, y + h - sol(t) * h * 1.15) for (px, _), t in zip(pts, [i * 0.25 for i in range(97)])]
    a(f'<polygon points="{x},{y+h} {" ".join(f"{px:.1f},{py:.1f}" for px, py in area)} {x+w},{y+h}" fill="{AMBER}" opacity="0.35"/>')
    a(f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" fill="none" stroke="{BT}" stroke-width="4" stroke-linejoin="round"/>')
    for hh in (0, 6, 12, 18, 24):
        text(x + hh / 24 * w, y + h + 20, f"{hh} h", 12.5, 600, MUTED, "middle", raw=True)
    text(x + 4, y - 10, "consumo ao longo de um dia (ilustrativo)", 13, 700, MUTED)
    pill(x + w * 0.55, y + h * 0.78, "sol", AMBER, "#fff", 12.5, 800, 10)
    pill(x + w * 0.66, y + 14, "ponta da noite", BT, "#fff", 12.5, 800, 10)


def build(path):
    begin()
    header(8, "Equilíbrio, números e fontes", "A rede quase não guarda energia: o que se produz tem de ser igual ao que se consome", TEAL)
    # --- equilíbrio
    card(40, 160, 1000, 470, TEAL)
    text(68, 198, "Produção = consumo, a cada segundo", 20, 800, TEAL)
    balance(310, 300)
    demand_graph(600, 250, 400, 150)
    sx = 68
    states = [("Consumo > produção", "A frequência desce. Liga-se mais produção ou cortam-se cargas.", RED),
              ("Equilíbrio", "Frequência em 50 Hz, com margem de cerca de 0,2 Hz.", GREEN),
              ("Produção > consumo", "A frequência sobe. Reduz-se a produção ou guarda-se energia.", BLUE)]
    for i, (t, b, c) in enumerate(states):
        x = sx + i * 316
        rect(x, 482, 300, 128, tint(c, .9), None, 0, 14)
        text(x + 18, 514, t, 16.5, 800, shade(c, .2))
        para(x + 18, 540, b, 266, 14.5, 400, INK, 1.4)
    # --- como se mantém
    card(1060, 160, 820, 470, GEN)
    text(1088, 198, "Como se mantém o equilíbrio", 20, 800, GEN)
    rows = [("Centrais despacháveis", "A hídrica e o gás ajustam a produção em minutos.", BLUE),
            ("Bombagem hídrica", "Com energia a mais, bombeia-se água para cima; com energia a menos, produz-se.", TEAL),
            ("Baterias", "Guardam a energia do sol para a noite e são cada vez mais comuns.", GREEN),
            ("Interligações", "Portugal troca energia com Espanha e, por aí, com o resto da Europa.", INDIGO),
            ("Consumo flexível", "Contadores inteligentes e tarifas horárias levam consumo para as horas de sol.", ORANGE)]
    for i, (t, b, c) in enumerate(rows):
        yy = 238 + i * 76
        a(f'<circle cx="1112" cy="{yy+10}" r="18" fill="{c}"/>')
        text(1112, yy + 17, str(i + 1), 18, 800, "#fff", "middle")
        text(1148, yy + 6, t, 16.5, 800, shade(c, .15))
        para(1148, yy + 30, b, 700, 14.5, 400, INK, 1.35)
    # --- quando falha
    y, h = 650, 380
    card(40, y, 600, h, RED)
    text(68, y + 38, "Quando falha: o apagão", 18.5, 800, RED)
    para(68, y + 66, "Se a diferença entre produção e consumo for grande e súbita, a frequência sai da faixa e as proteções desligam centrais e linhas em cadeia.", 520, 14.5, 400, INK, 1.42)
    para(68, y + 148, "No apagão ibérico de 28 de abril de 2025, quase toda a Península ficou sem eletricidade durante horas.", 520, 14.5, 700, INK, 1.42)
    rect(68, y + 228, 544, 128, tint(RED, .93), None, 0, 12)
    text(84, y + 256, "Como se volta a ligar", 15.5, 800, shade(RED, .2))
    para(84, y + 280, "Arranque autónomo: uma central, muitas vezes hídrica, arranca sem rede e energiza uma linha. A rede volta por ilhas, que se vão juntando.", 512, 14, 400, INK, 1.4)
    # --- números
    x = 660
    card(x, y, 600, h, TEAL)
    text(x + 28, y + 38, "Números a reter", 18.5, 800, TEAL)
    nums = [("Frequência", "50 Hz", ACC), ("Em casa", "230 V · 400 V", BT), ("Distribuição", "60 · 30 · 15 · 10 kV", MT),
            ("Transporte", "400 · 220 · 150 kV", MAT), ("Gerador", "15 a 25 kV", GEN)]
    for i, (k, v, c) in enumerate(nums):
        yy = y + 84 + i * 46
        rect(x + 24, yy - 26, 552, 38, tint(c, .92), None, 0, 8)
        text(x + 40, yy, k, 15, 700, INK)
        text(x + 560, yy, v, 17, 800, shade(c, .15), "end")
    para(x + 28, y + 330, "kW mede potência; kWh mede energia (1 kW durante 1 hora), que é o que vem na fatura.", 544, 14, 600, INK, 1.4)
    # --- fontes
    x = 1280
    card(x, y, 600, h, SLATE)
    text(x + 28, y + 38, "Fontes e para saber mais", 18.5, 800, SLATE)
    srcs = [("REN", "ren.pt", "rede de transporte e dados de produção"),
            ("E-Redes", "e-redes.pt", "rede de distribuição e ligações"),
            ("ERSE", "erse.pt", "regulador da energia em Portugal"),
            ("ENTSO-E", "entsoe.eu", "operadores das redes europeias"),
            ("IEA", "iea.org", "estatísticas mundiais de energia")]
    for i, (k, u, d) in enumerate(srcs):
        yy = y + 80 + i * 56
        pill(x + 70, yy - 4, k, SLATE, "#fff", 13, 800, 12, 100)
        text(x + 134, yy - 2, u, 15, 800, INK, raw=True)
        text(x + 134, yy + 18, d, 13.5, 500, MUTED)
    footer(8, "Valores de referência para Portugal continental; confirmar sempre nas fontes oficiais, que se atualizam.")
    end(path)
