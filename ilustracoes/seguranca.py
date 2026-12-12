"""Segurança: cadeado, chave, porta, loja, janela, caixa do correio, selo de lacre,
alvará, cartões de identificação e de acesso, envelope, pessoa e molde de chave."""
import math

from nucleo.svg import a, text
from .biologia import tint, shade

_ids = [0]


def _uid(p):
    _ids[0] += 1
    return f"{p}{_ids[0]}"


def padlock(cx, cy, s=1.0, color="#2563eb", open=False, keyhole=True):
    """Cadeado com o centro do corpo em (cx, cy). Corpo 44x36 à escala 1."""
    w, h = 44 * s, 36 * s
    sw = 6 * s
    lift = 12 * s if open else 0
    r = 13 * s
    sx = cx + (r * 0.0)
    top = cy - h / 2
    a(f'<path d="M{sx-r:.1f},{top+2*s-lift:.1f} L{sx-r:.1f},{top-8*s-lift:.1f} A{r:.1f},{r:.1f} 0 0 1 {sx+r:.1f},{top-8*s-lift:.1f} '
      f'L{sx+r:.1f},{top+(2*s if not open else -6*s)-lift:.1f}" fill="none" stroke="{shade(color, .25)}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
    a(f'<rect x="{cx-w/2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{6*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{cx-w/2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h*0.32:.1f}" rx="{6*s:.1f}" fill="#fff" opacity="0.14"/>')
    if keyhole:
        a(f'<circle cx="{cx:.1f}" cy="{cy-2*s:.1f}" r="{4.5*s:.1f}" fill="{shade(color, .55)}"/>')
        a(f'<rect x="{cx-2*s:.1f}" y="{cy-1*s:.1f}" width="{4*s:.1f}" height="{10*s:.1f}" rx="{1.5*s:.1f}" fill="{shade(color, .55)}"/>')


def key(cx, cy, s=1.0, color="#d97706", angle=0, teeth=(1, 0, 1, 1)):
    """Chave com o centro da cabeça em (cx, cy); a haste aponta para a direita (angle roda)."""
    a(f'<g transform="rotate({angle} {cx:.1f} {cy:.1f})">')
    r = 12 * s
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}"/>')
    a(f'<circle cx="{cx-3*s:.1f}" cy="{cy:.1f}" r="{4.5*s:.1f}" fill="#fff"/>')
    L = 40 * s
    a(f'<rect x="{cx+r-2*s:.1f}" y="{cy-3.5*s:.1f}" width="{L:.1f}" height="{7*s:.1f}" rx="{2*s:.1f}" fill="{color}"/>')
    for i, t in enumerate(teeth):
        tx = cx + r + L - 8 * s - i * 8 * s
        th = (6 + 4 * t) * s
        a(f'<rect x="{tx:.1f}" y="{cy+3*s:.1f}" width="{5*s:.1f}" height="{th:.1f}" fill="{color}"/>')
    a('</g>')


def door(x, y, w, h, color="#92400e", open=False, number=None, lock=None):
    """Porta (retângulo com puxador). open=True mostra-a entreaberta. lock: cor de um cadeado."""
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="{shade(color, .5)}"/>')
    if open:
        a(f'<polygon points="{x:.1f},{y:.1f} {x+w*0.45:.1f},{y+h*0.06:.1f} {x+w*0.45:.1f},{y+h*0.94:.1f} {x:.1f},{y+h:.1f}" fill="{color}"/>')
        a(f'<rect x="{x+w*0.45:.1f}" y="{y:.1f}" width="{w*0.55:.1f}" height="{h:.1f}" fill="#fde68a" opacity="0.55"/>')
    else:
        a(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-3:.1f}" rx="3" fill="{color}"/>')
        for i in range(2):
            a(f'<rect x="{x+w*0.18:.1f}" y="{y+h*(0.1+0.45*i):.1f}" width="{w*0.64:.1f}" height="{h*0.33:.1f}" rx="3" fill="none" stroke="{shade(color, .25)}" stroke-width="2"/>')
        a(f'<circle cx="{x+w*0.82:.1f}" cy="{y+h*0.55:.1f}" r="{max(w*0.05, 2.5):.1f}" fill="#fcd34d"/>')
    if number is not None:
        a(f'<rect x="{x+w/2-17:.1f}" y="{y-26:.1f}" width="34" height="20" rx="4" fill="#fff" stroke="{shade(color, .2)}" stroke-width="1.6"/>')
        text(x + w / 2, y - 11, str(number), 13, 800, shade(color, .3), "middle", raw=True)
    if lock:
        padlock(x + w * 0.82, y + h * 0.55 + 6, 0.45, lock)


def window(x, y, w, h, frame="#475569", open=False, curtain=None, sill=True):
    """Janela com caixilho, vidro com reflexo, padieira e parapeito; open mostra uma folha aberta; curtain fecha com cortina."""
    gid = _uid("wg")
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0f2fe"/>'
      f'<stop offset="1" stop-color="#7dd3fc"/></linearGradient></defs>')
    t = max(min(w, h) * 0.07, 2)
    # padieira e parapeito
    a(f'<rect x="{x-t*1.2:.1f}" y="{y-t*1.6:.1f}" width="{w+t*2.4:.1f}" height="{t*1.4:.1f}" rx="{t*0.4:.1f}" fill="{shade(frame, .15)}"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="url(#{gid})" stroke="{frame}" stroke-width="{t:.1f}"/>')
    # reflexos
    a(f'<path d="M{x+w*0.12:.1f},{y+h*0.55:.1f} L{x+w*0.42:.1f},{y+h*0.12:.1f} L{x+w*0.52:.1f},{y+h*0.12:.1f} L{x+w*0.22:.1f},{y+h*0.55:.1f} Z" fill="#fff" opacity="0.55"/>')
    a(f'<path d="M{x+w*0.58:.1f},{y+h*0.88:.1f} L{x+w*0.86:.1f},{y+h*0.5:.1f} L{x+w*0.9:.1f},{y+h*0.56:.1f} L{x+w*0.64:.1f},{y+h*0.88:.1f} Z" fill="#fff" opacity="0.35"/>')
    if curtain:
        a(f'<path d="M{x+2:.1f},{y+2:.1f} L{x+w-2:.1f},{y+2:.1f} L{x+w-2:.1f},{y+h-2:.1f} Q{x+w/2:.1f},{y+h*0.8:.1f} {x+2:.1f},{y+h-2:.1f} Z" fill="{curtain}"/>')
        for k in (0.3, 0.5, 0.7):
            a(f'<line x1="{x+w*k:.1f}" y1="{y+3:.1f}" x2="{x+w*k:.1f}" y2="{y+h*0.82:.1f}" stroke="{shade(curtain, .2)}" stroke-width="1.2" opacity="0.6"/>')
    elif open:
        a(f'<polygon points="{x+w/2:.1f},{y:.1f} {x+w*0.95:.1f},{y+h*0.1:.1f} {x+w*0.95:.1f},{y+h*0.9:.1f} {x+w/2:.1f},{y+h:.1f}" fill="#e0f2fe" stroke="{frame}" stroke-width="{t*0.8:.1f}"/>')
    a(f'<line x1="{x+w/2:.1f}" y1="{y:.1f}" x2="{x+w/2:.1f}" y2="{y+h:.1f}" stroke="{frame}" stroke-width="{t*0.8:.1f}"/>')
    if not open and not curtain:
        a(f'<line x1="{x:.1f}" y1="{y+h/2:.1f}" x2="{x+w:.1f}" y2="{y+h/2:.1f}" stroke="{frame}" stroke-width="{t*0.8:.1f}"/>')
    if sill:
        a(f'<rect x="{x-t*1.6:.1f}" y="{y+h-t*0.2:.1f}" width="{w+t*3.2:.1f}" height="{t*1.5:.1f}" rx="{t*0.4:.1f}" fill="#e2e8f0" stroke="{shade(frame, .1)}" stroke-width="{max(t*0.35, 0.8):.1f}"/>')


def _shadow(cx, by, w):
    a(f'<ellipse cx="{cx:.1f}" cy="{by+2:.1f}" rx="{w*0.56:.1f}" ry="{max(w*0.025, 2.5):.1f}" fill="#0f172a" opacity="0.10"/>')


def _bush(cx, by, r, color="#16a34a"):
    a(f'<circle cx="{cx-r*0.55:.1f}" cy="{by-r*0.6:.1f}" r="{r*0.65:.1f}" fill="{shade(color, .15)}"/>')
    a(f'<circle cx="{cx+r*0.55:.1f}" cy="{by-r*0.6:.1f}" r="{r*0.65:.1f}" fill="{shade(color, .1)}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{by-r*0.95:.1f}" r="{r*0.75:.1f}" fill="{color}"/>')
    a(f'<circle cx="{cx-r*0.25:.1f}" cy="{by-r*1.2:.1f}" r="{r*0.22:.1f}" fill="{tint(color, .35)}" opacity="0.8"/>')


def _lamp(cx, cy, s):
    a(f'<rect x="{cx-1.2*s:.1f}" y="{cy-9*s:.1f}" width="{2.4*s:.1f}" height="{5*s:.1f}" fill="#334155"/>')
    a(f'<path d="M{cx-4*s:.1f},{cy-4*s:.1f} H{cx+4*s:.1f} L{cx+3*s:.1f},{cy+5*s:.1f} H{cx-3*s:.1f} Z" fill="#fde68a" stroke="#334155" stroke-width="{1.2*s:.1f}"/>')
    a(f'<rect x="{cx-4.5*s:.1f}" y="{cy-5.5*s:.1f}" width="{9*s:.1f}" height="{2*s:.1f}" rx="{0.8*s:.1f}" fill="#334155"/>')


def shop(cx, by, w, h, color="#2563eb", sign=None, sign_size=None, door_color="#92400e", awning=True, lock=None, open_door=False):
    """Fachada de loja/banco: cornija, letreiro, toldo, pilastras, montra com reflexos e porta com bandeira. by = linha do chão."""
    x, y = cx - w / 2, by - h
    s = max(w / 200, 0.3)
    gid = _uid("sg")
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
      f'<stop offset="1" stop-color="{tint(color, .9)}"/></linearGradient></defs>')
    _shadow(cx, by, w)
    # fachada
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{4*s:.1f}" fill="url(#{gid})" stroke="{shade(color, .1)}" stroke-width="{max(2.6*s, 1.4):.1f}"/>')
    # rodapé de pedra
    ph = max(h * 0.05, 3)
    a(f'<rect x="{x:.1f}" y="{by-ph:.1f}" width="{w:.1f}" height="{ph:.1f}" fill="{tint("#64748b", .45)}"/>')
    # pilastras laterais
    pw = w * 0.05
    for px in (x, x + w - pw):
        a(f'<rect x="{px:.1f}" y="{y+h*0.2:.1f}" width="{pw:.1f}" height="{h*0.8-ph:.1f}" fill="{tint(color, .78)}"/>')
        a(f'<rect x="{px-pw*0.15:.1f}" y="{y+h*0.2:.1f}" width="{pw*1.3:.1f}" height="{max(h*0.025, 2):.1f}" fill="{tint(color, .6)}"/>')
    # cornija e letreiro
    sy, sh = y - 8 * s, h * 0.2
    a(f'<rect x="{x-8*s:.1f}" y="{sy-5*s:.1f}" width="{w+16*s:.1f}" height="{6*s:.1f}" rx="{2*s:.1f}" fill="{shade(color, .35)}"/>')
    a(f'<rect x="{x-6*s:.1f}" y="{sy:.1f}" width="{w+12*s:.1f}" height="{sh:.1f}" rx="{4*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x-1*s:.1f}" y="{sy+4*s:.1f}" width="{w+2*s:.1f}" height="{sh-8*s:.1f}" rx="{3*s:.1f}" fill="none" stroke="{tint(color, .45)}" stroke-width="{max(1.4*s, 0.8):.1f}"/>')
    if sign:
        fs = sign_size or min(h * 0.11, 20)
        text(cx, sy + sh / 2 + fs * 0.35, sign, fs, 800, "#fff", "middle")
    # toldo com sombra
    ay = sy + sh
    if awning:
        n = 6
        ah = h * 0.08
        a(f'<rect x="{x:.1f}" y="{ay:.1f}" width="{w:.1f}" height="{h*0.06:.1f}" fill="#0f172a" opacity="0.06"/>')
        for i in range(n):
            ax = x - 6 * s + i * (w + 12 * s) / n
            sw_ = (w + 12 * s) / n
            c = tint(color, .7) if i % 2 == 0 else "#fff"
            a(f'<path d="M{ax:.1f},{ay:.1f} L{ax+sw_:.1f},{ay:.1f} L{ax+sw_:.1f},{ay+ah:.1f} Q{ax+sw_/2:.1f},{ay+ah*1.75:.1f} {ax:.1f},{ay+ah:.1f} Z" fill="{c}" stroke="{color}" stroke-width="{max(1.2*s, 0.8):.1f}"/>')
        a(f'<rect x="{x-6*s:.1f}" y="{ay-1:.1f}" width="{w+12*s:.1f}" height="{max(3*s, 1.5):.1f}" fill="{shade(color, .2)}"/>')
    # porta com aro, bandeira e degrau
    dw, dh = w * 0.24, h * 0.5
    dx, dy = cx + w * 0.12, by - dh
    a(f'<rect x="{dx-4*s:.1f}" y="{dy-12*s:.1f}" width="{dw+8*s:.1f}" height="{dh+12*s:.1f}" rx="{3*s:.1f}" fill="{tint("#64748b", .55)}"/>')
    a(f'<rect x="{dx:.1f}" y="{dy-9*s:.1f}" width="{dw:.1f}" height="{7*s:.1f}" rx="{1.5*s:.1f}" fill="#bae6fd" stroke="#475569" stroke-width="{max(1.2*s, 0.7):.1f}"/>')
    door(dx, dy, dw, dh, door_color, open=open_door, lock=lock)
    a(f'<rect x="{dx-7*s:.1f}" y="{by-3*s:.1f}" width="{dw+14*s:.1f}" height="{4*s:.1f}" rx="{1.5*s:.1f}" fill="#94a3b8"/>')
    if w >= 120:
        _lamp(dx + dw + 12 * s, dy + dh * 0.25, s * 1.3)
    # montra
    wx, wwid, wh = x + w * 0.1, w * 0.36, dh * 0.62
    a(f'<rect x="{wx-4*s:.1f}" y="{by-dh-4*s:.1f}" width="{wwid+8*s:.1f}" height="{wh+8*s:.1f}" rx="{3*s:.1f}" fill="{tint("#64748b", .55)}"/>')
    window(wx, by - dh, wwid, wh, "#475569", sill=False)
    a(f'<rect x="{wx-6*s:.1f}" y="{by-dh+wh+2*s:.1f}" width="{wwid+12*s:.1f}" height="{4*s:.1f}" rx="{1.5*s:.1f}" fill="#94a3b8"/>')
    # floreira por baixo da montra
    if w >= 150:
        fy = by - dh + wh + 6 * s
        a(f'<rect x="{wx+wwid*0.08:.1f}" y="{fy+8*s:.1f}" width="{wwid*0.84:.1f}" height="{9*s:.1f}" rx="{2*s:.1f}" fill="{shade("#b45309", .1)}"/>')
        for k in range(5):
            _bush(wx + wwid * (0.18 + 0.16 * k), fy + 10 * s, 6 * s, "#22c55e" if k % 2 else "#16a34a")


def dwelling(cx, by, w, h, color="#b45309", door_color="#92400e", lock=None, windows=True):
    """Casa com telhado de telha, chaminé, beirado, cunhais, janelas com parapeito, degrau, candeeiro e arbustos. by = linha do chão."""
    x, y = cx - w / 2, by - h
    s = max(w / 200, 0.25)
    rid, gid = _uid("rf"), _uid("wl")
    peak = y - h * 0.45
    a(f'<defs><clipPath id="{rid}"><polygon points="{x-10*s:.1f},{y+4*s:.1f} {cx:.1f},{peak:.1f} {x+w+10*s:.1f},{y+4*s:.1f}"/></clipPath>'
      f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbeb"/><stop offset="1" stop-color="#fde9c9"/></linearGradient></defs>')
    _shadow(cx, by, w)
    # chaminé (atrás do telhado)
    chx = cx + w * 0.22
    a(f'<rect x="{chx:.1f}" y="{peak+h*0.08:.1f}" width="{w*0.1:.1f}" height="{h*0.35:.1f}" fill="{shade("#9a3412", .05)}"/>')
    a(f'<rect x="{chx-w*0.015:.1f}" y="{peak+h*0.05:.1f}" width="{w*0.13:.1f}" height="{h*0.05:.1f}" rx="{1.5*s:.1f}" fill="{shade("#9a3412", .3)}"/>')
    for k in range(3):
        a(f'<line x1="{chx:.1f}" y1="{peak+h*(0.15+0.07*k):.1f}" x2="{chx+w*0.1:.1f}" y2="{peak+h*(0.15+0.07*k):.1f}" stroke="{tint("#9a3412", .35)}" stroke-width="{max(s, 0.6):.1f}"/>')
    # parede
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="url(#{gid})" stroke="{shade(color, .15)}" stroke-width="{max(2.2*s, 1):.1f}"/>')
    # cunhais
    for k in range(int(h / (14 * s)) if s > 0 else 0):
        qy = y + 6 * s + k * 14 * s
        if qy + 10 * s > by - h * 0.06:
            break
        ww = w * (0.05 if k % 2 else 0.035)
        a(f'<rect x="{x+1:.1f}" y="{qy:.1f}" width="{ww:.1f}" height="{10*s:.1f}" fill="{tint(color, .7)}"/>')
        a(f'<rect x="{x+w-1-ww:.1f}" y="{qy:.1f}" width="{ww:.1f}" height="{10*s:.1f}" fill="{tint(color, .7)}"/>')
    # sombra do beirado e rodapé
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h*0.06:.1f}" fill="#0f172a" opacity="0.08"/>')
    a(f'<rect x="{x:.1f}" y="{by-h*0.06:.1f}" width="{w:.1f}" height="{h*0.06:.1f}" fill="{tint("#64748b", .45)}"/>')
    # telhado com fiadas de telha
    a(f'<polygon points="{x-10*s:.1f},{y+4*s:.1f} {cx:.1f},{peak:.1f} {x+w+10*s:.1f},{y+4*s:.1f}" fill="{color}"/>')
    a(f'<g clip-path="url(#{rid})">')
    rows = max(int(h * 0.45 / (9 * s)), 3)
    for r in range(rows):
        ry = y + 4 * s - (r + 1) * (y + 4 * s - peak) / (rows + 0.5)
        a(f'<line x1="{x-12*s:.1f}" y1="{ry:.1f}" x2="{x+w+12*s:.1f}" y2="{ry:.1f}" stroke="{shade(color, .22)}" stroke-width="{max(1.3*s, 0.7):.1f}"/>')
        step = 12 * s
        off = (r % 2) * step / 2
        xx = x - 12 * s + off
        while xx < x + w + 12 * s:
            a(f'<path d="M{xx:.1f},{ry:.1f} q{step/2:.1f},{6*s:.1f} {step:.1f},0" fill="none" stroke="{shade(color, .18)}" stroke-width="{max(s, 0.6):.1f}" opacity="0.7"/>')
            xx += step
    a(f'<polygon points="{cx:.1f},{peak:.1f} {x+w+12*s:.1f},{y+4*s:.1f} {cx:.1f},{y+4*s:.1f}" fill="#0f172a" opacity="0.08"/>')
    a('</g>')
    # beirado e cumeeira
    a(f'<path d="M{x-12*s:.1f},{y+5*s:.1f} L{cx:.1f},{peak-2*s:.1f} L{x+w+12*s:.1f},{y+5*s:.1f}" fill="none" stroke="{shade(color, .35)}" stroke-width="{max(4*s, 1.6):.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
    # óculo no frontão
    if h >= 90:
        r = h * 0.07
        oy = y - h * 0.16
        a(f'<circle cx="{cx:.1f}" cy="{oy:.1f}" r="{r+2*s:.1f}" fill="#fff7ed" stroke="{shade(color, .3)}" stroke-width="{max(1.5*s, 0.8):.1f}"/>')
        a(f'<circle cx="{cx:.1f}" cy="{oy:.1f}" r="{r:.1f}" fill="#bae6fd" stroke="#475569" stroke-width="{max(1.5*s, 0.8):.1f}"/>')
        a(f'<line x1="{cx-r:.1f}" y1="{oy:.1f}" x2="{cx+r:.1f}" y2="{oy:.1f}" stroke="#475569" stroke-width="{max(1.2*s, 0.6):.1f}"/>')
        a(f'<line x1="{cx:.1f}" y1="{oy-r:.1f}" x2="{cx:.1f}" y2="{oy+r:.1f}" stroke="#475569" stroke-width="{max(1.2*s, 0.6):.1f}"/>')
    # porta com aro, degrau e candeeiro
    dw, dh = w * 0.24, h * 0.56
    dx, dy = cx - dw / 2, by - dh
    a(f'<rect x="{dx-4*s:.1f}" y="{dy-5*s:.1f}" width="{dw+8*s:.1f}" height="{dh+5*s:.1f}" rx="{3*s:.1f}" fill="{tint("#64748b", .5)}"/>')
    door(dx, dy, dw, dh, door_color, lock=lock)
    a(f'<rect x="{dx-8*s:.1f}" y="{by-4*s:.1f}" width="{dw+16*s:.1f}" height="{5*s:.1f}" rx="{1.5*s:.1f}" fill="#94a3b8"/>')
    if w >= 100:
        _lamp(dx + dw + 10 * s, dy + dh * 0.2, s * 1.4)
    if windows:
        ww = w * 0.2
        window(x + w * 0.08, y + h * 0.2, ww, ww * 0.9)
        window(x + w - w * 0.08 - ww, y + h * 0.2, ww, ww * 0.9)
    if w >= 120:
        _bush(x + w * 0.17, by - h * 0.03, 11 * s, "#16a34a")
        _bush(x + w * 0.83, by - h * 0.03, 11 * s, "#22c55e")


def mailbox(cx, cy, s=1.0, color="#7c3aed", letter=False, open=False):
    """Caixa do correio com tampa arredondada, ranhura com aba (para todos), placa de nome
    e porta com dobradiças e fechadura de cilindro (só para o dono)."""
    w, h = 90 * s, 110 * s
    x, y = cx - w / 2, cy - h / 2
    gid = _uid("mb")
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{tint(color, .12)}"/>'
      f'<stop offset="0.55" stop-color="{color}"/><stop offset="1" stop-color="{shade(color, .22)}"/></linearGradient></defs>')
    sw = max(1.4 * s, 0.7)
    # corpo
    a(f'<rect x="{x:.1f}" y="{y+6*s:.1f}" width="{w:.1f}" height="{h-6*s:.1f}" rx="{8*s:.1f}" fill="url(#{gid})"/>')
    # tampa arredondada com pala
    a(f'<path d="M{x-4*s:.1f},{y+12*s:.1f} Q{x-4*s:.1f},{y-6*s:.1f} {cx:.1f},{y-8*s:.1f} Q{x+w+4*s:.1f},{y-6*s:.1f} {x+w+4*s:.1f},{y+12*s:.1f} Z" fill="{shade(color, .3)}"/>')
    a(f'<path d="M{x+6*s:.1f},{y+2*s:.1f} Q{cx:.1f},{y-6*s:.1f} {x+w-14*s:.1f},{y:.1f}" fill="none" stroke="{tint(color, .45)}" stroke-width="{sw:.1f}" stroke-linecap="round" opacity="0.7"/>')
    # ranhura com moldura e aba
    a(f'<rect x="{x+9*s:.1f}" y="{y+14*s:.1f}" width="{w-18*s:.1f}" height="{14*s:.1f}" rx="{4*s:.1f}" fill="{tint(color, .55)}"/>')
    a(f'<rect x="{x+12*s:.1f}" y="{y+17*s:.1f}" width="{w-24*s:.1f}" height="{8*s:.1f}" rx="{3*s:.1f}" fill="{shade(color, .65)}"/>')
    if not letter:
        a(f'<rect x="{x+12*s:.1f}" y="{y+16*s:.1f}" width="{w-24*s:.1f}" height="{5*s:.1f}" rx="{2*s:.1f}" fill="{tint(color, .3)}"/>')
    # placa do nome
    a(f'<rect x="{cx-18*s:.1f}" y="{y+32*s:.1f}" width="{36*s:.1f}" height="{8*s:.1f}" rx="{1.5*s:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="{max(0.8*s, 0.5):.1f}"/>')
    a(f'<rect x="{cx-12*s:.1f}" y="{y+35*s:.1f}" width="{24*s:.1f}" height="{2*s:.1f}" rx="1" fill="#b45309" opacity="0.6"/>')
    # porta
    px, py, pw, ph = x + 8 * s, y + 45 * s, w - 16 * s, h - 55 * s
    if open:
        a(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="{5*s:.1f}" fill="{shade(color, .6)}"/>')
        a(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{8*s:.1f}" rx="{4*s:.1f}" fill="#0f172a" opacity="0.25"/>')
        envelope(cx, py + ph * 0.6, 44 * s, 28 * s, "#fff")
        # porta aberta para a esquerda, vista de lado
        a(f'<path d="M{px:.1f},{py:.1f} L{px-12*s:.1f},{py+6*s:.1f} L{px-12*s:.1f},{py+ph-6*s:.1f} L{px:.1f},{py+ph:.1f} Z" fill="{shade(color, .15)}"/>')
    else:
        a(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="{5*s:.1f}" fill="{shade(color, .08)}" stroke="{shade(color, .4)}" stroke-width="{sw:.1f}"/>')
        a(f'<rect x="{px+5*s:.1f}" y="{py+5*s:.1f}" width="{pw-10*s:.1f}" height="{ph-10*s:.1f}" rx="{3*s:.1f}" fill="none" stroke="{tint(color, .35)}" stroke-width="{max(s, 0.5):.1f}" opacity="0.8"/>')
        for hy in (py + 8 * s, py + ph - 14 * s):
            a(f'<rect x="{px-2*s:.1f}" y="{hy:.1f}" width="{5*s:.1f}" height="{7*s:.1f}" rx="{1.5*s:.1f}" fill="#cbd5e1" stroke="#64748b" stroke-width="{max(0.6*s, 0.4):.1f}"/>')
        lx, ly = px + pw - 13 * s, py + ph * 0.45
        a(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{6*s:.1f}" fill="#fde68a" stroke="#b45309" stroke-width="{max(s, 0.6):.1f}"/>')
        a(f'<circle cx="{lx:.1f}" cy="{ly-1.2*s:.1f}" r="{1.8*s:.1f}" fill="#78350f"/>')
        a(f'<rect x="{lx-0.8*s:.1f}" y="{ly-1*s:.1f}" width="{1.6*s:.1f}" height="{4*s:.1f}" fill="#78350f"/>')
    # rebites e pés
    for rx_ in (x + 4 * s, x + w - 4 * s):
        a(f'<circle cx="{rx_:.1f}" cy="{y+14*s:.1f}" r="{1.4*s:.1f}" fill="{tint(color, .5)}"/>')
    a(f'<rect x="{x+4*s:.1f}" y="{y+h-2*s:.1f}" width="{w-8*s:.1f}" height="{4*s:.1f}" rx="{2*s:.1f}" fill="{shade(color, .4)}"/>')
    if letter:
        a(f'<g transform="rotate(-8 {cx:.1f} {y+4*s:.1f})">')
        envelope(cx, y + 4 * s, 46 * s, 30 * s, "#fff")
        a('</g>')


def envelope(cx, cy, w, h, fill="#fff", stroke="#64748b", seal=None):
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    a(f'<path d="M{x:.1f},{y:.1f} L{cx:.1f},{cy+h*0.12:.1f} L{x+w:.1f},{y:.1f}" fill="none" stroke="{stroke}" stroke-width="1.8"/>')
    if seal:
        wax_seal(cx, cy + h * 0.1, h * 0.26, seal)


def wax_seal(cx, cy, r, color="#b91c1c", mark=None):
    """Selo de lacre: círculo ondulado com uma marca no meio."""
    pts = []
    for i in range(24):
        t = 2 * math.pi * i / 24
        rr = r * (1 if i % 2 == 0 else 0.9)
        pts.append(f"{cx+rr*math.cos(t):.1f},{cy+rr*math.sin(t):.1f}")
    a(f'<polygon points="{" ".join(pts)}" fill="{color}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.66:.1f}" fill="none" stroke="{shade(color, .3)}" stroke-width="{max(r*0.08, 1):.1f}"/>')
    if mark:
        text(cx, cy + r * 0.28, mark, r * 0.8, 900, tint(color, .6), "middle", raw=True)


def permit(cx, cy, w, h, color="#16a34a", title_lines=3, seal_color="#b91c1c"):
    """Alvará / certificado emoldurado: linhas de texto e um selo."""
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="{shade(color, .35)}"/>')
    a(f'<rect x="{x+6:.1f}" y="{y+6:.1f}" width="{w-12:.1f}" height="{h-12:.1f}" rx="2" fill="#fffdf5"/>')
    a(f'<rect x="{x+w*0.2:.1f}" y="{y+h*0.14:.1f}" width="{w*0.6:.1f}" height="{h*0.07:.1f}" rx="2" fill="{color}"/>')
    for i in range(title_lines):
        ww = w * (0.66 if i % 2 == 0 else 0.5)
        a(f'<rect x="{cx-ww/2:.1f}" y="{y+h*(0.32+0.11*i):.1f}" width="{ww:.1f}" height="{max(h*0.035, 2):.1f}" rx="1" fill="#cbd5e1"/>')
    wax_seal(x + w * 0.76, y + h * 0.78, min(w, h) * 0.12, seal_color)


def id_card(cx, cy, s=1.0, color="#2563eb"):
    """Cartão de identificação com foto."""
    w, h = 96 * s, 62 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{7*s:.1f}" fill="#fff" stroke="{color}" stroke-width="{2.4*s:.1f}"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{13*s:.1f}" rx="{6*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x+8*s:.1f}" y="{y+20*s:.1f}" width="{26*s:.1f}" height="{34*s:.1f}" rx="{3*s:.1f}" fill="{tint(color, .8)}"/>')
    a(f'<circle cx="{x+21*s:.1f}" cy="{y+32*s:.1f}" r="{6*s:.1f}" fill="{tint(color, .35)}"/>')
    a(f'<path d="M{x+11*s:.1f},{y+52*s:.1f} Q{x+21*s:.1f},{y+38*s:.1f} {x+31*s:.1f},{y+52*s:.1f} Z" fill="{tint(color, .35)}"/>')
    for i, ww in enumerate((46, 38, 42)):
        a(f'<rect x="{x+42*s:.1f}" y="{y+(24+10*i)*s:.1f}" width="{ww*s:.1f}" height="{4*s:.1f}" rx="2" fill="#cbd5e1"/>')


def key_card(cx, cy, s=1.0, color="#ea580c", label=None):
    """Cartão de acesso (como os dos hotéis) com chip."""
    w, h = 96 * s, 62 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{8*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x+12*s:.1f}" y="{y+18*s:.1f}" width="{20*s:.1f}" height="{16*s:.1f}" rx="{3*s:.1f}" fill="#fcd34d"/>')
    for k in range(3):
        r = (8 + 6 * k) * s
        a(f'<path d="M{x+w-26*s:.1f},{y+h/2-r*0.7:.1f} A{r:.1f},{r:.1f} 0 0 1 {x+w-26*s:.1f},{y+h/2+r*0.7:.1f}" fill="none" stroke="#fff" stroke-width="{2.2*s:.1f}" stroke-linecap="round" opacity="0.85"/>')
    if label:
        text(x + 12 * s, y + h - 10 * s, label, 11 * s, 800, "#fff", raw=True)


def person(cx, by, s=1.0, color="#475569", hat=None):
    """Pessoa simples: cabeça e tronco. by = base."""
    a(f'<path d="M{cx-22*s:.1f},{by:.1f} Q{cx-22*s:.1f},{by-40*s:.1f} {cx:.1f},{by-40*s:.1f} Q{cx+22*s:.1f},{by-40*s:.1f} {cx+22*s:.1f},{by:.1f} Z" fill="{color}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{by-56*s:.1f}" r="{14*s:.1f}" fill="{tint(color, .45)}"/>')
    if hat:
        a(f'<rect x="{cx-16*s:.1f}" y="{by-74*s:.1f}" width="{32*s:.1f}" height="{8*s:.1f}" rx="{3*s:.1f}" fill="{hat}"/>')
        a(f'<rect x="{cx-11*s:.1f}" y="{by-84*s:.1f}" width="{22*s:.1f}" height="{12*s:.1f}" rx="{3*s:.1f}" fill="{hat}"/>')


def key_mould(cx, cy, s=1.0, color="#4f46e5"):
    """Molde (impressão) de uma chave num bloco: o que o porteiro guarda em vez da chave."""
    w, h = 96 * s, 46 * s
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{6*s:.1f}" fill="{tint(color, .75)}" stroke="{color}" stroke-width="{2*s:.1f}"/>')
    a(f'<g opacity="0.55">')
    key(cx - 30 * s, cy, 0.8 * s, shade(color, .35))
    a('</g>')


def ring_of_keys(cx, cy, s=1.0, color="#d97706", n=5):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{12*s:.1f}" fill="none" stroke="#64748b" stroke-width="{3*s:.1f}"/>')
    for i in range(n):
        ang = 40 + i * (100 / max(n - 1, 1))
        t = math.radians(ang)
        kx, ky = cx + 26 * s * math.cos(t), cy + 26 * s * math.sin(t)
        key(kx, ky, 0.55 * s, color if i % 2 == 0 else shade(color, .25), angle=ang, teeth=((i % 2), 1, (i + 1) % 2, 1))
