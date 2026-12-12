"""Comboio reutilizável: carris, vagões simples e detalhados, locomotiva a vapor.

Nada aqui é específico de um tema: os rótulos e as etiquetas são parâmetros.
"""
import math

from nucleo.paleta import TEAL, RED, BLUE, ORANGE, GREEN, TAG_S
from nucleo.svg import a, text, line, tag


def track(pts, color, w=1.0, closed=False):
    """Carril desenhado ao longo de uma lista de pontos [(x, y), ...]."""
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + (" Z" if closed else "")
    a(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="0.22" stroke-width="{16*w}" stroke-linejoin="round" stroke-linecap="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{14*w}" stroke-dasharray="{3*w} {9*w}" stroke-opacity="0.55" stroke-linejoin="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{4*w}" stroke-linejoin="round" stroke-linecap="round"/>')


def wagon(x, ty, color, label="", w=80, h=34, tag_lines=None, tag_w=None, tag_size=11, label_size=12, op=1):
    """Vagão simples. x = esquerda, ty = altura do carril."""
    by = ty - 8
    o = f' opacity="{op}"' if op != 1 else ""
    a(f'<g{o}>')
    a(f'<rect x="{x:.1f}" y="{by-h:.1f}" width="{w}" height="{h}" rx="7" fill="{color}" stroke="#0f172a" stroke-opacity="0.25" stroke-width="1.5"/>')
    a(f'<rect x="{x+6:.1f}" y="{by-h+6:.1f}" width="{w-12}" height="{h*0.32:.1f}" rx="3" fill="#fff" fill-opacity="0.25"/>')
    if label:
        text(x + w / 2, by - h * 0.22, label, label_size, 700, "#fff", "middle")
    for cx in (x + 16, x + w - 16):
        a(f'<circle cx="{cx:.1f}" cy="{ty-4}" r="6" fill="#334155"/><circle cx="{cx:.1f}" cy="{ty-4}" r="2" fill="#e2e8f0"/>')
    a('</g>')
    if tag_lines:
        line(x + w / 2, by - h, x + w / 2, by - h - 10, TAG_S, 1.5)
        tag(x + w / 2, by - h - 10, tag_lines, tag_size, tag_w)


def _wheel(cx, cy, r, spokes=8):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#1f2937"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r-2.6:.1f}" fill="#475569"/>')
    for k in range(spokes):
        ang = math.pi * 2 * k / spokes
        a(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx+(r-3)*math.cos(ang):.1f}" y2="{cy+(r-3)*math.sin(ang):.1f}" stroke="#cbd5e1" stroke-width="1.3"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{max(2.2, r*0.25):.1f}" fill="#e2e8f0" stroke="#1f2937" stroke-width="1"/>')


def loco_detailed(x, ty, color=TEAL, s=1.0, smoke=True, light=True):
    """Locomotiva a vapor virada para a ESQUERDA (frente em x). Comprimento ~172*s. ty = carril."""
    dark = "#0f172a"
    a(f'<g transform="translate({x:.1f},{ty:.1f}) scale({s})">')
    if light:
        a('<path d="M4,-58 L-70,-80 L-70,-36 Z" fill="#fde047" fill-opacity="0.28"/>')
    if smoke:
        for (sx, sy, r, op) in [(44, -94, 7, .55), (60, -101, 9, .45), (80, -106, 11, .35), (104, -109, 12, .25), (130, -110, 12, .16)]:
            a(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="#94a3b8" fill-opacity="{op}"/>')
    # limpa-vias e para-choques
    a(f'<path d="M2,-6 L18,-26 L22,-26 L22,-6 Z" fill="#334155"/>')
    for k in range(3):
        a(f'<line x1="{6+k*5}" y1="-6" x2="{14+k*3}" y2="-22" stroke="#94a3b8" stroke-width="1"/>')
    a(f'<rect x="14" y="-36" width="10" height="12" rx="2" fill="{RED}"/>')
    a('<rect x="8" y="-33" width="7" height="6" rx="2" fill="#1f2937"/>')
    # cilindro
    a(f'<rect x="24" y="-34" width="26" height="14" rx="4" fill="#334155"/>')
    # caldeira
    a(f'<rect x="22" y="-62" width="90" height="34" rx="15" fill="{color}" stroke="{dark}" stroke-opacity="0.35" stroke-width="1.5"/>')
    a('<rect x="22" y="-62" width="22" height="34" rx="10" fill="#1f2937"/>')
    a('<circle cx="33" cy="-45" r="3" fill="#94a3b8"/>')
    a('<rect x="30" y="-58" width="76" height="6" rx="3" fill="#fff" fill-opacity="0.22"/>')
    for bx in (58, 78, 98):
        a(f'<rect x="{bx}" y="-62" width="3.5" height="34" fill="#fbbf24" fill-opacity="0.85"/>')
    # chaminé, domos, apito
    a('<path d="M28,-62 L30,-80 L42,-80 L44,-62 Z" fill="#1f2937"/>')
    a('<rect x="25" y="-86" width="22" height="7" rx="2" fill="#334155"/>')
    a(f'<path d="M62,-62 Q62,-74 70,-74 Q78,-74 78,-62 Z" fill="#fbbf24" stroke="{dark}" stroke-opacity="0.3"/>')
    a(f'<path d="M86,-62 Q86,-70 92,-70 Q98,-70 98,-62 Z" fill="{color}" stroke="{dark}" stroke-opacity="0.3"/>')
    a('<rect x="104" y="-72" width="3" height="10" fill="#fbbf24"/>')
    # farol
    if light:
        a('<rect x="16" y="-66" width="10" height="10" rx="2" fill="#334155"/>')
        a('<circle cx="17" cy="-61" r="3.6" fill="#fde047"/>')
    # cabine
    a(f'<rect x="110" y="-84" width="46" height="60" rx="4" fill="{color}" stroke="{dark}" stroke-opacity="0.35" stroke-width="1.5"/>')
    a('<rect x="104" y="-90" width="58" height="8" rx="3" fill="#1f2937"/>')
    a('<rect x="118" y="-76" width="28" height="20" rx="4" fill="#e0f2fe" stroke="#1f2937" stroke-width="1.5"/>')
    a('<line x1="132" y1="-76" x2="132" y2="-56" stroke="#1f2937" stroke-width="1.5"/>')
    a('<rect x="114" y="-48" width="38" height="4" rx="2" fill="#fbbf24"/>')
    # estrado e engate traseiro
    a('<rect x="14" y="-28" width="148" height="7" rx="2" fill="#1f2937"/>')
    a('<rect x="160" y="-24" width="12" height="5" rx="2" fill="#334155"/>')
    # rodas e biela
    _wheel(38, -9, 8, 6)
    for cx in (70, 104, 138):
        _wheel(cx, -14, 13)
    a('<line x1="66" y1="-10" x2="142" y2="-10" stroke="#e2e8f0" stroke-width="3.2" stroke-linecap="round"/>')
    a('<line x1="40" y1="-27" x2="66" y2="-10" stroke="#cbd5e1" stroke-width="2.4" stroke-linecap="round"/>')
    a('</g>')


def wagon_detailed(x, ty, color, label="", w=160, h=44, label_size=14,
                   tag_lines=None, tag_w=None, tag_size=12, s=1.0):
    """Vagão com tejadilho, nervuras, para-choques e bogies. x = esquerda."""
    by = -10
    a(f'<g transform="translate({x:.1f},{ty:.1f}) scale({s})">')
    a(f'<rect x="-6" y="{by-14:.1f}" width="{w+12}" height="5" rx="2" fill="#1f2937"/>')
    for bx in (-6, w + 2):
        a(f'<rect x="{bx}" y="{by-22}" width="4" height="10" rx="1" fill="#334155"/>')
    a(f'<rect x="0" y="{by-h:.1f}" width="{w}" height="{h-10}" rx="6" fill="{color}" stroke="#0f172a" stroke-opacity="0.3" stroke-width="1.5"/>')
    a(f'<rect x="-3" y="{by-h-5:.1f}" width="{w+6}" height="8" rx="4" fill="#334155"/>')
    for k in range(1, 6):
        xx = w * k / 6
        a(f'<line x1="{xx:.1f}" y1="{by-h+5:.1f}" x2="{xx:.1f}" y2="{by-13:.1f}" stroke="#000" stroke-opacity="0.12" stroke-width="2"/>')
    a(f'<rect x="{w*0.07:.1f}" y="{by-h+7:.1f}" width="{w*0.86:.1f}" height="{h*0.38:.1f}" rx="4" fill="#fff" fill-opacity="0.92"/>')
    text(w / 2, by - h + 7 + h * 0.38 * 0.72, label, label_size, 800, color, "middle")
    for cx in (22, 40, w - 40, w - 22):
        _wheel(cx, -8, 8, 6)
    a('</g>')
    if tag_lines:
        top = ty + (by - h - 5) * s
        line(x + w * s / 2, top, x + w * s / 2, top - 10, TAG_S, 1.5)
        tag(x + w * s / 2, top - 10, tag_lines, tag_size, tag_w)


def coupler(x1, x2, y):
    line(x1, y, x2, y, "#334155", 3.5)


def hero_train(x0, ty, n=3, colors=(BLUE, ORANGE, GREEN), s=1.0, label="", tag_lines=None,
               wagon_w=160, gap=16, tag_w=124, loco_color=TEAL):
    """Comboio completo: locomotiva à esquerda (frente) a puxar n vagões detalhados.

    Devolve o x a seguir ao último vagão.
    """
    loco_detailed(x0, ty, loco_color, s)
    x = x0 + 168 * s
    for i in range(n):
        coupler(x - (gap - 2) * s, x + 2 * s, ty - 21 * s)
        wagon_detailed(x, ty, colors[i % len(colors)], label, wagon_w, 44, 14 if wagon_w >= 160 else 13,
                       tag_lines, tag_w, 12, s)
        x += (wagon_w + gap) * s
    return x


def train_facing_right(xfront, ty, color, n=2, s=0.7, colors=(BLUE, ORANGE, GREEN), label="",
                       wagon_w=76, wagon_h=28, label_size=11):
    """Comboio virado para a DIREITA: a frente da locomotiva fica em xfront, os vagões atrás."""
    a(f'<g transform="translate({xfront},0) scale(-1,1) translate({-xfront},0)">')
    loco_detailed(xfront, ty, color, s, smoke=True, light=True)
    a('</g>')
    x = xfront - 170 * s
    for i in range(n):
        x -= wagon_w + 8
        wagon(x, ty, colors[i % len(colors)], label, wagon_w, wagon_h, label_size=label_size)
        x -= 6
