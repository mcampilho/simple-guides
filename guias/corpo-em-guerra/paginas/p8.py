"""Parte 8: três inimigos lado a lado."""
from nucleo import *
from ilustracoes import *
from ..local import *

ENEMIES = [("Constipação", COLD), ("Gripe", FLU), ("COVID-19", COVID)]
ROWS = [
    ("Incubação", "~2 dias", "1 a 2 dias", "3 a 5 dias"),
    ("Início", "gradual", "súbito", "gradual"),
    ("Febre", "rara nos adultos", "comum e alta, 3 a 4 dias", "possível"),
    ("Dores no corpo", "ligeiras", "fortes", "frequentes"),
    ("Cansaço", "ligeiro", "forte", "frequente, pode durar"),
    ("Nariz", "muito afetado", "às vezes", "comum"),
    ("Garganta", "irritada no início", "comum", "comum, logo no início"),
    ("Tosse", "ligeira a moderada", "comum, seca", "comum"),
    ("Olfato", "só pelo nariz entupido", "raramente afetado", "pode perder-se"),
    ("Duração típica", "7 a 10 dias", "cerca de 1 semana", "1 a 2 semanas"),
    ("Sem sintomas", "frequente", "cerca de 1 em 3", "cerca de 4 em 10"),
]
SOURCES = [
    "Lessler et al. 2009, Lancet Infect Dis · doi:10.1016/S1473-3099(09)70069-6",
    "Wu et al. 2022, JAMA Netw Open · doi:10.1001/jamanetworkopen.2022.28008",
    "Killingley et al. 2022, Nat Med · doi:10.1038/s41591-022-01780-9",
    "Carrat et al. 2008, Am J Epidemiol · doi:10.1093/aje/kwm375",
    "Eccles 2005, Lancet Infect Dis · doi:10.1016/S1473-3099(05)70270-X",
    "Ebell et al. 2013, Ann Fam Med · doi:10.1370/afm.1430",
    "Iwasaki e Pillai 2014, Nat Rev Immunol · doi:10.1038/nri3665",
    "Sette e Crotty 2021, Cell · doi:10.1016/j.cell.2021.01.007",
]


def build(path):
    begin()
    header(8, "Três inimigos lado a lado", "Como se distinguem, como treinar o exército e quando pedir reforços", PURPLE)
    # tabela
    tx, ty, lw, cw, rh = 40, 160, 220, 300, 52
    tw_ = lw + 3 * cw
    rect(tx, ty, tw_, 76 + rh * len(ROWS) + 10, "#fff", LINE, 2, 16)
    for j, (name, c) in enumerate(ENEMIES):
        x = tx + lw + j * cw
        virus(x + 34, ty + 40, 15, c, face=True)
        text(x + 62, ty + 48, name, 21, 800, c)
    for i, (label, *vals) in enumerate(ROWS):
        y = ty + 76 + i * rh
        if i % 2 == 0:
            a(f'<rect x="{tx+8}" y="{y}" width="{tw_-16}" height="{rh}" rx="8" fill="{LINE}" fill-opacity="0.45"/>')
        text(tx + 24, y + rh / 2 + 6, label, 15.5, 800, INK)
        for j, v in enumerate(vals):
            text(tx + lw + j * cw + 14, y + rh / 2 + 6, v, 15.5, 500, INK)
    # vacinas
    rx, rw = 1200, 680
    card(rx, 160, rw, 300, GREEN, band=10)
    text(rx + 30, 212, "Treino sem guerra: as vacinas", 21, 800, GREEN)
    para(rx + 30, 244, "Uma vacina mostra ao exército um retrato do inimigo sem a guerra. Formam-se veteranos antes do primeiro ataque.", rw - 60, 15.5, 400, INK, 1.4)
    bullets(rx + 34, 318, [
        "Gripe: vacina anual, porque o vírus muda de disfarce.",
        "COVID-19: vacinas atualizadas para as variantes recentes.",
        "Constipação: sem vacina, há demasiados tipos de vírus.",
    ], rw - 70, 15.5, INK, GREEN, gap=8)
    # ajuda
    card(rx, 480, rw, 336, RED, band=10)
    text(rx + 30, 532, "Quando pedir reforços médicos", 21, 800, RED)
    bullets(rx + 34, 568, [
        "Falta de ar, ou dor ou pressão no peito",
        "Confusão, sonolência difícil de acordar, lábios azulados",
        "Febre que dura mais de 3 dias, ou que melhora e volta",
        "Sinais de desidratação (pouca urina, tonturas)",
        "Bebés, idosos, grávidas e doentes crónicos: contactar mais cedo",
    ], rw - 70, 15.5, INK, RED, gap=7)
    rect(rx + 30, 756, rw - 60, 44, tint(RED, .9), None, 0, 10)
    text(rx + rw / 2, 784, "Em Portugal: SNS 24, 808 24 24 24 · Emergência: 112", 15.5, 800, RED, "middle")
    # fontes
    rect(40, 836, 1840, 188, "#fff", LINE, 2, 16)
    text(64, 868, "Fontes", 17, 800, INK)
    for i, s in enumerate(SOURCES):
        x = 64 + (i % 2) * 910
        y = 904 + (i // 2) * 30
        text(x, y, s, 14, 500, MUTED)
    footer(8, "Guia educativo. Em caso de dúvida, fale com um profissional de saúde.")
    end(path)
