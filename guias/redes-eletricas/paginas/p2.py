"""Parte 2: as centrais e as fontes de energia."""
from nucleo import *
from ilustracoes import *
from ..local import *


def art_hydro(cx, by):
    dam(cx - 30, by, 150, 100)


def art_coal(cx, by):
    thermal_plant(cx - 10, by, 0.66, "#475569")
    a(f'<path d="M{cx-170} {by} L{cx-135} {by-30} L{cx-100} {by} Z" fill="#1f2937"/>')


def art_gas(cx, by):
    thermal_plant(cx + 10, by, 0.66, "#e2e8f0")
    a(f'<circle cx="{cx-150}" cy="{by-30}" r="30" fill="#fed7aa" stroke="#ea580c" stroke-width="2.4"/>')
    a(f'<path d="M{cx-150} {by-5} V{by}" stroke="#94a3b8" stroke-width="5"/>')
    a(f'<path d="M{cx-160} {by-34} q10 -12 20 0" fill="none" stroke="#ea580c" stroke-width="2"/>')


def art_nuclear(cx, by):
    a(f'<path d="M{cx-190} {by} V{by-28} A34 34 0 0 1 {cx-122} {by-28} V{by} Z" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2.2"/>')
    a(f'<path d="M{cx-168} {by-56} v-14 M{cx-156} {by-60} v-14" stroke="#94a3b8" stroke-width="3"/>')
    cooling_tower(cx - 30, by, 80, 84, steam=False)
    cooling_tower(cx + 70, by, 70, 72, steam=False)


def art_wind(cx, by):
    wind_turbine(cx - 80, by, 76, 10)
    wind_turbine(cx + 20, by, 62, 45)
    wind_turbine(cx + 100, by, 52, 80)


def art_solar(cx, by):
    a(f'<circle cx="{cx-150}" cy="{by-96}" r="22" fill="#fbbf24"/>')
    for k in range(8):
        ang = math.radians(k * 45)
        a(f'<path d="M{cx-150+30*math.cos(ang):.1f} {by-96+30*math.sin(ang):.1f} L{cx-150+40*math.cos(ang):.1f} {by-96+40*math.sin(ang):.1f}" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/>')
    solar_array(cx + 30, by, 250, 70, rows=2, cols=5)


def art_sea(cx, by):
    sea_turbine(cx, by + 10, 330, 140)


def art_bio(cx, by):
    logs(cx - 150, by, 1.0)
    thermal_plant(cx - 20, by, 0.6, "#a8a29e")
    steam_vent(cx + 120, by, 1.0)


SOURCES = [
    ("Hídrica (barragens)", BLUE, "despachável", art_hydro,
     "A água da albufeira cai por uma conduta e faz girar a turbina. Guarda energia como água e há centrais que a bombeiam de volta para cima.",
     "arranca em minutos e armazena energia", "precisa de rios e vales; altera o ambiente"),
    ("Carvão", SLATE, "despachável", art_coal,
     "Queima carvão para ferver água; o vapor faz girar a turbina. Foi a base da eletricidade durante mais de um século. Portugal fechou as suas centrais em 2021.",
     "combustível barato e fácil de guardar", "é a que mais CO₂ emite por kWh"),
    ("Gás natural", ORANGE, "despachável", art_gas,
     "Ciclo combinado: uma turbina a gás e, com o calor que sobra, uma a vapor. É eficiente, arranca depressa e completa as renováveis.",
     "eficiência até cerca de 60 %", "emite CO₂ e depende de importação"),
    ("Nuclear", PURPLE, "contínua", art_nuclear,
     "A fissão do urânio aquece a água; o vapor faz girar a turbina. Um reator típico dá cerca de 1 GW sem parar. Portugal não tem centrais nucleares.",
     "quase sem CO₂ e sempre a produzir", "resíduos radioativos; obras caras e lentas"),
    ("Eólica", TEAL, "variável", art_wind,
     "O vento faz rodar pás de dezenas de metros. Um aerogerador moderno em terra dá cerca de 3 a 6 MW; no mar, ainda mais.",
     "sem combustível nem emissões", "só produz quando há vento"),
    ("Solar fotovoltaica", AMBER, "variável", art_solar,
     "Células de silício convertem luz em eletricidade, sem peças a mover. Vai do painel de um telhado às centrais com milhões de painéis.",
     "cada vez mais barata e rápida de instalar", "só de dia; precisa de inversor"),
    ("Marés e ondas", INDIGO, "previsível", art_sea,
     "A maré faz girar turbinas submersas; as ondas movem bóias e pistões. La Rance, em França, funciona desde 1966. A Aguçadoura testou ondas em 2008.",
     "marés previsíveis com décadas de antecedência", "poucos locais e equipamento caro"),
    ("Biomassa e geotermia", GREEN, "contínua", art_bio,
     "Biomassa: queima resíduos de madeira e agrícolas. Geotermia: usa o vapor que vem do interior da Terra, como em São Miguel, nos Açores.",
     "aproveita resíduos; a geotermia não pára", "a biomassa emite CO₂; geotermia só onde há calor"),
]


def build(path):
    begin()
    header(2, "As centrais e as fontes de energia", "Oito formas de pôr um gerador a rodar, ou de dispensar o gerador", GREEN)
    w, h = 445, 425
    for i, (name, c, kind, art, body, plus, minus) in enumerate(SOURCES):
        x = 40 + (i % 4) * (w + 20)
        y = 160 + (i // 4) * (h + 20)
        card(x, y, w, h, c)
        bx, by_, bw, bh = x + 24, y + 16, w - 40, 150
        rect(bx, by_, bw, bh, SKY if name != "Marés e ondas" else "#dbeafe", None, 0, 12)
        if name != "Marés e ondas":
            a(f'<rect x="{bx}" y="{by_+bh-14}" width="{bw}" height="14" fill="#cfe8c9"/>')
        a(f'<clipPath id="cl{i}"><rect x="{bx}" y="{by_}" width="{bw}" height="{bh}" rx="12"/></clipPath><g clip-path="url(#cl{i})">')
        art(bx + bw / 2, by_ + bh - 14)
        a('</g>')
        # etiqueta de tipo
        pw = pill(bx + bw - 62, by_ + 22, kind, c, "#fff", 12.5, 800, 12)
        badge(x + 46, y + 204, i + 1, c, 17, 18)
        text(x + 74, y + 211, name, 20, 800, c)
        yy = para(x + 28, y + 246, body, w - 56, 14.5, 400, INK, 1.42)
        yy = max(yy, y + 336) + 8
        a(f'<circle cx="{x+36}" cy="{yy-4}" r="9" fill="{GREEN}"/>')
        text(x + 36, yy + 1, "+", 14, 800, "#fff", "middle", raw=True)
        yy = para(x + 54, yy, plus, w - 82, 13.5, 600, INK, 1.35) + 8
        a(f'<circle cx="{x+36}" cy="{yy-4}" r="9" fill="{RED}"/>')
        text(x + 36, yy + 1, "−", 14, 800, "#fff", "middle", raw=True)
        para(x + 54, yy, minus, w - 82, 13.5, 600, INK, 1.35)
    footer(2, "Despachável: produz quando se pede. Contínua: produz sempre ao mesmo ritmo. Variável: depende do vento ou do Sol.")
    end(path)
