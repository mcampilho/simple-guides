"""Ícones de dispositivos: computadores, telemóveis, servidores e afins.

Todos recebem o centro (cx) e a base (cy), uma cor e uma escala s.
"""
from nucleo.paleta import INK
from nucleo.svg import a


def pc(cx, cy, color=INK, s=1.0):
    w, h = 30 * s, 20 * s
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{3*s:.1f}" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="{cx-w/2+4*s:.1f}" y="{cy-h+4*s:.1f}" width="{w-8*s:.1f}" height="{h-8*s:.1f}" rx="1" fill="{color}" fill-opacity="0.2"/>')
    a(f'<path d="M{cx-4*s:.1f},{cy:.1f} L{cx-6*s:.1f},{cy+6*s:.1f} L{cx+6*s:.1f},{cy+6*s:.1f} L{cx+4*s:.1f},{cy:.1f}" fill="{color}"/>')


def laptop(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-13" y="-17" width="26" height="17" rx="2" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-9" y="-13" width="18" height="9" rx="1" fill="{color}" fill-opacity="0.2"/>')
    a(f'<path d="M-18,1 L18,1 L15,5 L-15,5 Z" fill="{color}"/>')
    a('</g>')


def phone(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-9" y="-30" width="18" height="30" rx="3.5" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-6" y="-26" width="12" height="20" rx="1" fill="{color}" fill-opacity="0.2"/>')
    a(f'<circle cx="0" cy="-3" r="1.5" fill="{color}"/>')
    a('</g>')


def tablet(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-16" y="-34" width="32" height="34" rx="4" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-12" y="-30" width="24" height="24" rx="1" fill="{color}" fill-opacity="0.2"/>')
    a(f'<circle cx="0" cy="-3" r="1.5" fill="{color}"/>')
    a('</g>')


def tv(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-26" y="-34" width="52" height="30" rx="3" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-22" y="-30" width="44" height="22" rx="1" fill="{color}" fill-opacity="0.2"/>')
    a(f'<path d="M-10,0 L-6,-4 L6,-4 L10,0 Z" fill="{color}"/>')
    a(f'<path d="M-4,-24 L6,-19 L-4,-14 Z" fill="{color}"/>')
    a('</g>')


def raspberry(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a('<rect x="-26" y="-32" width="52" height="32" rx="4" fill="#16a34a" fill-opacity="0.9" stroke="#14532d" stroke-width="1.6"/>')
    for k in range(10):
        a(f'<rect x="{-22+k*4.2:.1f}" y="-30" width="2.4" height="3" fill="#fbbf24"/>')
    a('<rect x="-12" y="-20" width="14" height="12" rx="1" fill="#1f2937"/>')
    a('<rect x="14" y="-22" width="14" height="9" rx="1" fill="#cbd5e1" stroke="#475569"/>')
    a('<rect x="14" y="-11" width="14" height="9" rx="1" fill="#cbd5e1" stroke="#475569"/>')
    a('<circle cx="-21" cy="-6" r="2" fill="#fff"/><circle cx="-21" cy="-26" r="0" fill="#fff"/>')
    a('</g>')


def smartplug(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-16" y="-34" width="32" height="34" rx="9" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<circle cx="-5.5" cy="-17" r="2.6" fill="{color}"/><circle cx="5.5" cy="-17" r="2.6" fill="{color}"/>')
    a(f'<circle cx="10" cy="-28" r="2.2" fill="#22c55e"/>')
    a('</g>')


def printer(cx, cy, color=INK, s=1.0):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-14" y="-34" width="28" height="10" fill="#fff" stroke="{color}" stroke-width="2"/>')
    a(f'<rect x="-22" y="-25" width="44" height="18" rx="3" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-12" y="-10" width="24" height="12" fill="#fff" stroke="{color}" stroke-width="2"/>')
    a(f'<circle cx="15" cy="-19" r="2" fill="{color}"/>')
    a('</g>')


def server(cx, cy, color=INK, s=1.0, units=3):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    for i in range(units):
        y = -12 * units + i * 12
        a(f'<rect x="-16" y="{y}" width="32" height="10" rx="2" fill="#fff" stroke="{color}" stroke-width="2"/>')
        a(f'<circle cx="10" cy="{y+5}" r="1.8" fill="{color}"/><line x1="-11" y1="{y+5}" x2="2" y2="{y+5}" stroke="{color}" stroke-width="1.5"/>')
    a('</g>')
