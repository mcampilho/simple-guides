"""Elementos só deste guia: nomes de cores do tema de redes e desenhos próprios.

As páginas fazem `from ..local import *` depois do núcleo e das ilustrações,
por isso o que estiver aqui tem prioridade.
"""
from nucleo.paleta import (GREEN, GREEN_L, PURPLE, PURPLE_L, TEAL, TEAL_L, SLATE, SLATE_L,
                           BLUE, ORANGE)
from nucleo.svg import a, text
from ilustracoes import comboio, simbolos
from ilustracoes.simbolos import wifi

# cores com significado neste guia
LAN, LAN_L = GREEN, GREEN_L
WAN, WAN_L = PURPLE, PURPLE_L
ROUTER, ROUTER_L = TEAL, TEAL_L
SWITCH, SWITCH_L = SLATE, SLATE_L


def router_icon(cx, cy, color, r=20):
    """Círculo com duas setas opostas (símbolo habitual de router)."""
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>')
    k = r / 20
    a(f'<path d="M{cx-11*k},{cy-5*k} L{cx+9*k},{cy-5*k} M{cx+4*k},{cy-10*k} L{cx+10*k},{cy-5*k} L{cx+4*k},{cy}" stroke="#fff" stroke-width="{2.6*k}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="M{cx+11*k},{cy+6*k} L{cx-9*k},{cy+6*k} M{cx-4*k},{cy+1*k} L{cx-10*k},{cy+6*k} L{cx-4*k},{cy+11*k}" stroke="#fff" stroke-width="{2.6*k}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def _nat(cx, cy, color):
    a(f'<rect x="{cx-26}" y="{cy-14}" width="52" height="28" rx="6" fill="{color}"/>')
    text(cx, cy + 6, "NAT", 15, 800, "#fff", "middle")


def _switch(cx, cy, color):
    for i in range(4):
        a(f'<rect x="{cx-26+i*13}" y="{cy-6}" width="10" height="10" rx="2" fill="{color}"/>')


STATION_ICONS = {
    "router": router_icon,
    "nat": _nat,
    "ap": lambda cx, cy, c: wifi(cx, cy + 12, c),
    "switch": _switch,
    "plain": None,
}


def station(cx, cy, label, color, sub=None, kind="router", w=104, h=66, label_size=16):
    """Estação de rede: o tipo (router, nat, ap, switch, plain) escolhe o ícone."""
    simbolos.station(cx, cy, label, color, sub, STATION_ICONS[kind], w, h, label_size)


def hero_train(x0, ty, n=3, colors=(BLUE, ORANGE, LAN), s=1.0, tags=True, wagon_w=160, gap=16, tag_ip="203.0.113.10"):
    """Comboio de pacotes de dados com a etiqueta do IP de destino."""
    return comboio.hero_train(x0, ty, n, colors, s, "Pacote de dados",
                              ["IP de destino", tag_ip] if tags else None,
                              wagon_w, gap, 124, ROUTER)
