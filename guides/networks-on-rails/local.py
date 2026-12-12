"""Elements for this guide only: names of the grid theme's colours and its own drawings.

Pages do `from ..local import *` after the core and the illustrations,
so whatever is defined here takes priority.
"""
from core.palette import (GREEN, GREEN_L, PURPLE, PURPLE_L, TEAL, TEAL_L, SLATE, SLATE_L,
                           BLUE, ORANGE)
from core.svg import a, text
from illustrations import train, symbols
from illustrations.symbols import wifi

# colours with a meaning in this guide
LAN, LAN_L = GREEN, GREEN_L
WAN, WAN_L = PURPLE, PURPLE_L
ROUTER, ROUTER_L = TEAL, TEAL_L
SWITCH, SWITCH_L = SLATE, SLATE_L


def router_icon(cx, cy, color, r=20):
    """Circle with two opposite arrows (the usual router symbol)."""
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
    """Network station: the type (router, nat, ap, switch, plain) chooses the icon."""
    symbols.station(cx, cy, label, color, sub, STATION_ICONS[kind], w, h, label_size)


def hero_train(x0, ty, n=3, colors=(BLUE, ORANGE, LAN), s=1.0, tags=True, wagon_w=160, gap=16, tag_ip="203.0.113.10"):
    """Train of data packets with the destination IP label."""
    return train.hero_train(x0, ty, n, colors, s, "Data packet",
                              ["Destination IP", tag_ip] if tags else None,
                              wagon_w, gap, 124, ROUTER)
