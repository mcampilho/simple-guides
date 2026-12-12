"""Logística: contentores, navio, camião, caixas, saco a vácuo, concentrado, máquina de embalar."""
import math

from nucleo.svg import a, text
from .biologia import tint, shade


def shipping_container(x, y, w, h, color, label=None, label_size=None, ribs=True, label_color="#fff", op=1.0):
    """Contentor marítimo visto de lado. (x, y) = canto superior esquerdo."""
    o = f' opacity="{op}"' if op != 1 else ""
    a(f'<g{o}>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{color}" stroke="{shade(color, .3)}" stroke-width="1.6"/>')
    rail = max(3, h * 0.08)
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{rail:.1f}" fill="{shade(color, .25)}"/>')
    a(f'<rect x="{x:.1f}" y="{y+h-rail:.1f}" width="{w:.1f}" height="{rail:.1f}" fill="{shade(color, .25)}"/>')
    if ribs:
        n = max(4, int(w / 11))
        for k in range(1, n):
            xx = x + k * w / n
            a(f'<line x1="{xx:.1f}" y1="{y+rail+1:.1f}" x2="{xx:.1f}" y2="{y+h-rail-1:.1f}" stroke="{shade(color, .15)}" stroke-width="1.2" opacity="0.55"/>')
    for (cx, cy) in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
        a(f'<rect x="{cx-2.5:.1f}" y="{cy-2.5:.1f}" width="5" height="5" fill="{shade(color, .45)}"/>')
    if label:
        size = label_size or max(9, min(h * 0.42, 18))
        a(f'<rect x="{x+w/2 - (len(label)*size*0.32+10):.1f}" y="{y+h/2-size*0.72:.1f}" width="{len(label)*size*0.64+20:.1f}" height="{size*1.3:.1f}" rx="3" fill="{shade(color, .35)}" opacity="0.55"/>')
        text(x + w / 2, y + h / 2 + size * 0.36, label, size, 800, label_color, "middle", raw=True)
    a('</g>')


def ship(x, wl, length, hull="#334155", stacks=(), deck_h=None):
    """Navio porta-contentores virado à direita. wl = linha de água.

    stacks = lista de colunas; cada coluna é uma lista de (cor, rótulo) de baixo para cima.
    """
    hh = length * 0.06
    a(f'<path d="M{x:.1f},{wl-hh:.1f} L{x+length:.1f},{wl-hh:.1f} L{x+length-length*0.07:.1f},{wl+hh*0.55:.1f} L{x+length*0.05:.1f},{wl+hh*0.55:.1f} Z" fill="{hull}" stroke="{shade(hull, .3)}" stroke-width="2" stroke-linejoin="round"/>')
    a(f'<path d="M{x+length*0.05:.1f},{wl+hh*0.25:.1f} L{x+length-length*0.065:.1f},{wl+hh*0.25:.1f}" stroke="#b91c1c" stroke-width="{hh*0.22:.1f}"/>')
    # ponte de comando (popa, à esquerda)
    bw, bh = length * 0.08, hh * 2.6
    bx = x + length * 0.03
    a(f'<rect x="{bx:.1f}" y="{wl-hh-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="#f8fafc" stroke="{hull}" stroke-width="2"/>')
    for k in range(3):
        a(f'<rect x="{bx+bw*0.12:.1f}" y="{wl-hh-bh+bh*(0.12+k*0.26):.1f}" width="{bw*0.76:.1f}" height="{bh*0.11:.1f}" rx="1.5" fill="{hull}" opacity="0.7"/>')
    a(f'<rect x="{bx+bw*0.35:.1f}" y="{wl-hh-bh-hh*0.7:.1f}" width="{bw*0.3:.1f}" height="{hh*0.7:.1f}" fill="{hull}"/>')
    # contentores
    if stacks:
        x0 = bx + bw + length * 0.02
        avail = x + length * 0.93 - x0
        cw = avail / len(stacks)
        ch = deck_h or cw * 0.28
        for i, col in enumerate(stacks):
            for j, (c, lab) in enumerate(col):
                shipping_container(x0 + i * cw + 1.5, wl - hh - (j + 1) * ch, cw - 3, ch - 1.5, c, lab)
    # água
    for k in range(int(length / 60) + 2):
        xx = x - 30 + k * 60
        a(f'<path d="M{xx:.1f},{wl+hh*0.75:.1f} q15,-7 30,0 t30,0" stroke="#60a5fa" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="0.7"/>')


def _wheel(cx, cy, r):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#1f2937"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.45:.1f}" fill="#94a3b8"/>')


def truck(x, gy, s=1.0, cab="#2563eb", box="#ea580c", label=None, length=None):
    """Camião com contentor, virado à direita. x = traseira, gy = chão."""
    L = (length or 200) * s
    ch = 62 * s
    cabw = 58 * s
    wr = 11 * s
    # chassis
    a(f'<rect x="{x:.1f}" y="{gy-wr*1.6:.1f}" width="{L+cabw:.1f}" height="{6*s:.1f}" rx="2" fill="#334155"/>')
    shipping_container(x, gy - wr * 1.6 - ch, L, ch, box, label, label_size=max(9, 15 * s))
    # cabina
    cx0 = x + L + 4 * s
    a(f'<path d="M{cx0:.1f},{gy-wr*1.4:.1f} L{cx0:.1f},{gy-wr*1.6-ch*0.95:.1f} L{cx0+cabw*0.62:.1f},{gy-wr*1.6-ch*0.95:.1f} L{cx0+cabw:.1f},{gy-wr*1.6-ch*0.45:.1f} L{cx0+cabw:.1f},{gy-wr*1.4:.1f} Z" fill="{cab}" stroke="{shade(cab, .3)}" stroke-width="1.6" stroke-linejoin="round"/>')
    a(f'<path d="M{cx0+cabw*0.55:.1f},{gy-wr*1.6-ch*0.85:.1f} L{cx0+cabw*0.66:.1f},{gy-wr*1.6-ch*0.85:.1f} L{cx0+cabw*0.9:.1f},{gy-wr*1.6-ch*0.48:.1f} L{cx0+cabw*0.55:.1f},{gy-wr*1.6-ch*0.48:.1f} Z" fill="#e0f2fe"/>')
    a(f'<circle cx="{cx0+cabw-3*s:.1f}" cy="{gy-wr*1.6-ch*0.2:.1f}" r="{3*s:.1f}" fill="#fde68a"/>')
    for wx in (x + L * 0.14, x + L * 0.3, x + L * 0.86, cx0 + cabw * 0.62):
        _wheel(wx, gy - wr, wr)


def parcel(cx, cy, w, h, color="#b45309"):
    """Caixa de cartão com fita."""
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{tint(color, .55)}" stroke="{color}" stroke-width="2"/>')
    a(f'<rect x="{cx-w*0.09:.1f}" y="{cy-h/2:.1f}" width="{w*0.18:.1f}" height="{h:.1f}" fill="{tint(color, .25)}" opacity="0.8"/>')


def vacuum_bag(cx, cy, w, h, color="#0e7490"):
    """Saco a vácuo: forma justa, vincos e válvula."""
    x, y = cx - w / 2, cy - h / 2
    a(f'<path d="M{x+8:.1f},{y:.1f} L{x+w-8:.1f},{y:.1f} Q{x+w:.1f},{y:.1f} {x+w-3:.1f},{y+10:.1f} L{x+w-6:.1f},{y+h/2:.1f} L{x+w-3:.1f},{y+h-10:.1f} Q{x+w:.1f},{y+h:.1f} {x+w-8:.1f},{y+h:.1f} L{x+8:.1f},{y+h:.1f} Q{x:.1f},{y+h:.1f} {x+3:.1f},{y+h-10:.1f} L{x+6:.1f},{y+h/2:.1f} L{x+3:.1f},{y+10:.1f} Q{x:.1f},{y:.1f} {x+8:.1f},{y:.1f} Z" fill="{tint(color, .8)}" stroke="{color}" stroke-width="2.2"/>')
    for k in range(4):
        xx = x + w * (0.2 + 0.2 * k)
        a(f'<path d="M{xx:.1f},{y+6:.1f} q-4,{h*0.25:.1f} 2,{h*0.45:.1f} t-2,{h*0.45:.1f}" stroke="{color}" stroke-width="1.2" fill="none" opacity="0.45"/>')
    a(f'<circle cx="{x+w*0.82:.1f}" cy="{y+h*0.22:.1f}" r="{min(w, h)*0.09:.1f}" fill="#fff" stroke="{color}" stroke-width="2"/>')
    a(f'<circle cx="{x+w*0.82:.1f}" cy="{y+h*0.22:.1f}" r="{min(w, h)*0.035:.1f}" fill="{color}"/>')


def concentrate(cx, cy, s=1.0, color="#ea580c"):
    """Lata de sumo concentrado (com perdas): 1 lata = várias garrafas."""
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-18" y="-26" width="36" height="52" rx="5" fill="{tint(color, .6)}" stroke="{color}" stroke-width="2.2"/>')
    a(f'<ellipse cx="0" cy="-26" rx="18" ry="5" fill="{tint(color, .3)}" stroke="{color}" stroke-width="2"/>')
    a(f'<rect x="-18" y="-8" width="36" height="18" fill="{color}"/>')
    a(f'<circle cx="0" cy="1" r="6" fill="#fde68a"/>')
    a('</g>')


def gear(cx, cy, r, color):
    pts = []
    for k in range(16):
        ang = 2 * math.pi * k / 16
        rr = r if k % 2 == 0 else r * 0.78
        pts.append(f"{cx+rr*math.cos(ang):.1f},{cy+rr*math.sin(ang):.1f}")
    a(f'<polygon points="{" ".join(pts)}" fill="{color}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.35:.1f}" fill="#fff"/>')


def machine(cx, by, w, h, color, label=None):
    """Máquina de embalar sobre tapete rolante. by = base."""
    x, y = cx - w / 2, by - h
    a(f'<rect x="{x-w*0.35:.1f}" y="{by-8:.1f}" width="{w*1.7:.1f}" height="10" rx="5" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1.5"/>')
    for k in range(9):
        a(f'<circle cx="{x-w*0.3+k*w*1.6/8:.1f}" cy="{by-3:.1f}" r="2.5" fill="#94a3b8"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h-8:.1f}" rx="10" fill="{tint(color, .85)}" stroke="{color}" stroke-width="2.5"/>')
    a(f'<rect x="{x+w*0.2:.1f}" y="{by-8-h*0.32:.1f}" width="{w*0.6:.1f}" height="{h*0.32:.1f}" rx="4" fill="{shade(color, .5)}" opacity="0.8"/>')
    gear(x + w * 0.3, y + h * 0.28, h * 0.13, color)
    gear(x + w * 0.55, y + h * 0.22, h * 0.09, tint(color, .3))
    a(f'<circle cx="{x+w*0.8:.1f}" cy="{y+h*0.2:.1f}" r="{h*0.05:.1f}" fill="#22c55e"/>')
    if label:
        text(cx, y - 10, label, 16, 800, color, "middle")


def manifest(cx, cy, s=1.0, color="#475569"):
    """Prancheta com a lista de carga (metadados)."""
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-20" y="-26" width="40" height="52" rx="4" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<rect x="-9" y="-30" width="18" height="8" rx="2" fill="{color}"/>')
    for k in range(5):
        a(f'<line x1="-12" y1="{-12+k*8}" x2="{12 - (k % 2) * 6}" y2="{-12+k*8}" stroke="{color}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>')
    a('</g>')


def waves(x1, x2, y, color="#60a5fa"):
    for k in range(int((x2 - x1) / 60) + 1):
        xx = x1 + k * 60
        a(f'<path d="M{xx:.1f},{y:.1f} q15,-7 30,0 t30,0" stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="0.7"/>')


def road(x1, x2, y, color="#64748b"):
    a(f'<rect x="{x1:.1f}" y="{y:.1f}" width="{x2-x1:.1f}" height="16" fill="{color}" opacity="0.25"/>')
    for k in range(int((x2 - x1) / 50)):
        a(f'<line x1="{x1+10+k*50:.1f}" y1="{y+8:.1f}" x2="{x1+34+k*50:.1f}" y2="{y+8:.1f}" stroke="#fff" stroke-width="2.5"/>')
