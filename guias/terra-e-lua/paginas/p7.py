"""Parte 7: números, próximos eclipses em Portugal e fontes."""
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(7, "Números, datas e fontes", "Os valores principais e os próximos eclipses que se podem ver em Portugal", TEAL)
    # ---- próximos eclipses
    card(40, 160, 1120, 600, SHADOWC)
    text(68, 198, "Próximos eclipses visíveis em Portugal", 18.5, 800, SHADOWC)
    rows = [("2 ago 2027", "Eclipse do Sol", "parcial", "De manhã. Total no sul de Espanha; no Alentejo e no Algarve a Lua tapa mais de 90% do Sol.", "partial", AMBER),
            ("12 jan 2028", "Eclipse da Lua", "parcial", "De madrugada. Só uma parte da Lua entra na sombra da Terra.", "lpartial", RED),
            ("26 jan 2028", "Eclipse do Sol", "anular", "Ao fim da tarde. Anel de fogo no Algarve, no sul do Baixo Alentejo e na Madeira; em Lisboa é parcial (cerca de 81%).", "annular", ORANGE),
            ("31 dez 2028", "Eclipse da Lua", "total", "Ao fim da tarde. Em Lisboa a Lua nasce já dentro da sombra, avermelhada.", "ltotal", RED)]
    y = 226
    for k, (date, kind, sub, body, icon, col) in enumerate(rows):
        rect(68, y, 1064, 104, tint(col, .92), None, 0, 12)
        a(f'<rect x="84" y="{y+12}" width="80" height="80" rx="10" fill="{SPACE}"/>')
        from .p6 import solar_disc, lunar_disc
        if icon in ("partial", "annular"):
            solar_disc(124, y + 52, 24, icon)
        else:
            lunar_disc(124, y + 52, 24, "partial" if icon == "lpartial" else "total")
        text(186, y + 42, date, 22, 800, shade(col, .25))
        text(186, y + 70, f"{T(kind)} {T(sub)}", 15, 700, INK, raw=True)
        para(420, y + 36, body, 690, 14.5, 400, INK, 1.42)
        y += 114
    para(68, y + 20, "O eclipse total de 12 de agosto de 2026 só foi total num pequeno canto do nordeste, junto a Bragança. O próximo eclipse total do Sol em Portugal continental só acontece em 2144.", 1064, 14.5, 700, INK, 1.42)
    # ---- números-chave
    x, w = 1180, 700
    card(x, 160, w, 600, TEAL)
    text(x + 28, 198, "Números-chave", 18.5, 800, TEAL)
    groups = [("TERRA", EARTHC, [("Diâmetro", "12 742 km"), ("Inclinação do eixo", "23,44°"),
                                 ("Rotação (dia sideral)", "23 h 56 min 4 s"), ("Translação (ano)", "365,2422 dias"),
                                 ("Distância ao Sol", "147,1 a 152,1 milhões de km")]),
              ("LUA", MOONC, [("Diâmetro", "3474 km"), ("Distância à Terra", "356 500 a 406 700 km"),
                              ("Rotação e volta à Terra", "27,32 dias"), ("De Lua Nova a Lua Nova", "29,53 dias"),
                              ("Inclinação da órbita", "5,1°")])]
    yy = 230
    for g, col, items in groups:
        section(x + 28, yy + 14, g, col)
        yy += 30
        for k, (n, v) in enumerate(items):
            rect(x + 28, yy, w - 56, 40, tint(col, .9) if k % 2 == 0 else "#fff", None, 0, 8)
            text(x + 44, yy + 26, n, 14.5, 600, INK)
            text(x + w - 44, yy + 26, v, 15, 800, shade(col, .2), "end")
            yy += 42
        yy += 16
    # ---- fontes
    card(40, 780, 1840, 240, MUTED)
    text(68, 818, "Fontes", 18.5, 800, INK)
    src = [("NASA · NSSDCA", "Earth Fact Sheet e Moon Fact Sheet (nssdc.gsfc.nasa.gov)"),
           ("NASA · Fred Espenak", "Catálogos de eclipses do Sol e da Lua (eclipse.gsfc.nasa.gov, eclipsewise.com)"),
           ("Instituto Geográfico Nacional (Espanha)", "Eclipses de 2026, 2027 e 2028 na Península Ibérica (ign.es)"),
           ("Observatório Astronómico de Lisboa", "Efemérides, nascer e pôr do Sol em Lisboa (oal.ul.pt)"),
           ("timeanddate.com", "Circunstâncias locais dos eclipses em Lisboa, Faro e Funchal"),
           ("ESA e NASA Science", "Inclinação do eixo, estações, bloqueio de maré e afastamento da Lua")]
    for k, (n, t) in enumerate(src):
        cx = 68 + (k % 2) * 910
        cy = 852 + (k // 2) * 52
        text(cx, cy, n, 14.5, 800, INK)
        text(cx, cy + 22, t, 13.5, 400, MUTED)
    footer(7, "Horas e percentagens de eclipses variam com o local; confirme perto da data num observatório ou em timeanddate.com.")
    end(path)
