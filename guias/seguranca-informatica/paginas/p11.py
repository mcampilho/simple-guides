"""Parte 11: ataques comuns."""
from nucleo import *
from ilustracoes import *
from ..local import *


def hook(cx, cy, s=1.0, color=SLATE):
    a(f'<line x1="{cx:.1f}" y1="{cy-60*s:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{color}" stroke-width="{2*s:.1f}"/>')
    a(f'<path d="M{cx:.1f},{cy:.1f} V{cy+16*s:.1f} A{9*s:.1f},{9*s:.1f} 0 1 1 {cx-18*s:.1f},{cy+16*s:.1f} L{cx-14*s:.1f},{cy+10*s:.1f}" fill="none" stroke="{color}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')


def gift(cx, cy, s=1.0, color=PURPLE):
    w, h = 80 * s, 60 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{4*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x-4*s:.1f}" y="{y-12*s:.1f}" width="{w+8*s:.1f}" height="{16*s:.1f}" rx="{3*s:.1f}" fill="{shade(color, .15)}" transform="rotate(-8 {x:.1f} {y:.1f})"/>')
    a(f'<rect x="{cx-6*s:.1f}" y="{y:.1f}" width="{12*s:.1f}" height="{h:.1f}" fill="#fcd34d"/>')
    a(f'<rect x="{x+10*s:.1f}" y="{y+2*s:.1f}" width="{26*s:.1f}" height="{12*s:.1f}" rx="{6*s:.1f}" fill="#111827"/>')
    for ex in (x + 17 * s, x + 29 * s):
        a(f'<circle cx="{ex:.1f}" cy="{y+8*s:.1f}" r="{3*s:.1f}" fill="#fff"/>')
        a(f'<circle cx="{ex+1*s:.1f}" cy="{y+8*s:.1f}" r="{1.4*s:.1f}" fill="#111827"/>')


def note(cx, cy, s=1.0):
    a(f'<rect x="{cx-26*s:.1f}" y="{cy-32*s:.1f}" width="{52*s:.1f}" height="{64*s:.1f}" rx="3" fill="#fff7ed" stroke="{ATTACK}" stroke-width="2" transform="rotate(6 {cx:.1f} {cy:.1f})"/>')
    text(cx, cy + 12 * s, "€€€", 18 * s, 900, ATTACK, "middle", raw=True)


def clipboard(cx, cy, s=1.0):
    a(f'<rect x="{cx-16*s:.1f}" y="{cy-20*s:.1f}" width="{32*s:.1f}" height="{42*s:.1f}" rx="3" fill="#fff" stroke="{SLATE}" stroke-width="2"/>')
    a(f'<rect x="{cx-8*s:.1f}" y="{cy-24*s:.1f}" width="{16*s:.1f}" height="{8*s:.1f}" rx="2" fill="{SLATE}"/>')
    for k in range(3):
        a(f'<rect x="{cx-10*s:.1f}" y="{cy-8*s+k*9*s:.1f}" width="{20*s:.1f}" height="{3*s:.1f}" rx="1" fill="#cbd5e1"/>')


def car(cx, by, s=1.0, color=BLUE):
    a(f'<path d="M{cx-44*s:.1f},{by-12*s:.1f} V{by-30*s:.1f} L{cx-26*s:.1f},{by-32*s:.1f} L{cx-14*s:.1f},{by-50*s:.1f} H{cx+20*s:.1f} L{cx+32*s:.1f},{by-32*s:.1f} L{cx+44*s:.1f},{by-30*s:.1f} V{by-12*s:.1f} Z" fill="{color}"/>')
    a(f'<rect x="{cx-10*s:.1f}" y="{by-46*s:.1f}" width="{26*s:.1f}" height="{12*s:.1f}" rx="2" fill="#bae6fd"/>')
    for wx in (cx - 24 * s, cx + 24 * s):
        a(f'<circle cx="{wx:.1f}" cy="{by-10*s:.1f}" r="{9*s:.1f}" fill="#1f2937"/>')


def art(i, x, y, w, h):
    cx, by = x + w / 2, y + h - 10
    if i == 0:      # phishing
        envelope(cx - 70, y + h / 2 + 12, 90, 60, "#fff", SLATE)
        hook(cx - 70, y + h / 2 + 2, 1.0, SLATE)
        shop(cx + 90, by, 120, 90, ATTACK, sign="b4nco.pt", sign_size=13)
    elif i == 1:    # homem no meio
        person(cx - 130, by, 0.9, PURPLE)
        person(cx + 130, by, 0.9, TEAL)
        person(cx, by, 1.0, ATTACK, hat="#1e293b")
        envelope(cx - 70, by - 50, 46, 30)
        envelope(cx + 46, by - 60, 46, 30, "#fff7ed", ATTACK)
        line(cx - 44, by - 50, cx - 24, by - 50, MUTED, 2, arrow=True)
        line(cx + 72, by - 60, cx + 100, by - 60, MUTED, 2, arrow=True)
    elif i == 2:    # força bruta
        door(cx + 30, y + 14, 56, h - 22, WOOD, lock=SLATE)
        ring_of_keys(cx - 60, y + h / 2 - 12, 1.6, AMBER, 7)
    elif i == 3:    # reutilização
        key(cx - 150, y + h / 2, 1.0, AMBER)
        for k, dx in enumerate((-10, 70, 150)):
            line(cx - 84, y + h / 2, cx + dx - 34, y + h / 2 + (k - 1) * 22, MUTED, 1.6, "4 5", arrow=True)
        dwelling(cx - 10, by, 56, 46, BROWN)
        car(cx + 76, by, 0.8)
        shop(cx + 150, by, 56, 60, SLATE)
    elif i == 4:    # cavalo de Troia
        dwelling(cx + 80, by, 90, 70, BROWN)
        gift(cx - 50, by - 34, 1.1)
    elif i == 5:    # ransomware
        door(cx - 70, y + 14, 60, h - 22, WOOD)
        padlock(cx - 40, y + h / 2 + 10, 1.2, ATTACK)
        note(cx + 70, y + h / 2, 1.0)
    elif i == 6:    # engenharia social
        door(cx - 120, y + 14, 56, h - 22, WOOD)
        person(cx + 10, by, 1.05, AMBER, hat="#f59e0b")
        clipboard(cx + 60, by - 40, 1.0)
        a(f'<rect x="{cx-26}" y="{by-28}" width="70" height="16" rx="3" fill="#fff" opacity="0.9"/>')
        text(cx + 9, by - 16, "TÉCNICO", 10.5, 900, shade(AMBER, .3), "middle")
    else:           # DDoS
        shop(cx + 110, by, 110, 90, SAFE, sign="loja", sign_size=13)
        for k in range(9):
            px = cx - 150 + (k % 5) * 36 + (k // 5) * 16
            person(px, by - (k // 5) * 18 + 4, 0.62, tint(ATTACK, .15 + 0.08 * (k % 3)))


ATTACKS = [
    ("Phishing",
     "Uma carta com o logótipo do banco pede que vá «confirmar dados» a um balcão falso.",
     "E-mails, SMS e sites que imitam serviços reais para roubar palavras-passe ou dados do cartão.",
     "Desconfiar da pressa; entrar sempre pelo endereço que conhece; passkeys."),
    ("Homem no meio",
     "Um falso carteiro abre as cartas, lê-as, altera-as e volta a fechá-las.",
     "Alguém entre si e o site, por exemplo numa rede Wi-Fi falsa, lê ou altera o que passa.",
     "HTTPS e levar a sério os avisos de certificado (partes 5 e 9)."),
    ("Força bruta",
     "Experimentar uma a uma as chaves de um molho enorme até uma rodar.",
     "Programas que tentam milhões de palavras-passe, a começar pelas mais comuns.",
     "Palavras-passe longas, limite de tentativas, segundo fator."),
    ("Reutilizar palavras-passe",
     "A mesma chave abre a casa, o carro e o escritório: basta perdê-la uma vez.",
     "Palavras-passe roubadas num site são experimentadas em muitos outros.",
     "Uma diferente por serviço, guardadas num gestor."),
    ("Cavalo de Troia",
     "Um presente deixado à porta, com alguém escondido lá dentro.",
     "Programas e anexos que parecem úteis mas instalam algo malicioso.",
     "Instalar só de lojas e sites oficiais; manter tudo atualizado."),
    ("Ransomware",
     "Trocam-lhe a fechadura de casa e pedem dinheiro pela chave nova.",
     "Cifra os ficheiros do computador e exige um resgate para os devolver.",
     "Cópias de segurança guardadas fora do computador; atualizações."),
    ("Engenharia social",
     "Um falso técnico da luz pede para entrar e ver o contador.",
     "Telefonemas ou mensagens de falso apoio técnico, colega ou chefe, sempre com urgência.",
     "Confirmar por outro canal. Ninguém legítimo pede palavras-passe ou códigos."),
    ("Negação de serviço (DDoS)",
     "Uma multidão combinada tapa a porta da loja e os clientes não conseguem entrar.",
     "Milhares de computadores fazem pedidos ao mesmo tempo até o site deixar de responder.",
     "Cabe a quem gere o serviço: filtros e redes de distribuição."),
]


def build(path):
    begin()
    header(11, "Ataques comuns", "Os truques mais usados, o equivalente na casa e como se proteger", ATTACK)
    cw, ch, gap = 445, 422, 20
    for i, (name, house, real, prot) in enumerate(ATTACKS):
        x = 40 + (i % 4) * (cw + gap)
        y = 160 + (i // 4) * (ch + 18)
        card(x, y, cw, ch, ATTACK)
        rect(x + 16, y + 14, cw - 30, 122, "#fef2f2", None, 0, 12)
        art(i, x + 16, y + 14, cw - 30, 122)
        yy = para(x + 28, y + 168, name, cw - 50, 18.5, 800, ATTACK, 1.2)
        text(x + 28, yy + 12, "NA CASA", 11.5, 800, MUTED, extra='letter-spacing="1.5"')
        yy = para(x + 28, yy + 32, house, cw - 50, 13.5, 600, INK, 1.36)
        text(x + 28, yy + 8, "NO COMPUTADOR", 11.5, 800, MUTED, extra='letter-spacing="1.5"')
        para(x + 28, yy + 28, real, cw - 50, 13.5, 400, INK, 1.36)
        rect(x + 20, y + ch - 82, cw - 34, 68, tint(SAFE, .9), None, 0, 12)
        padlock(x + 44, y + ch - 46, 0.42, SAFE)
        para(x + 64, y + ch - 56, prot, cw - 94, 13.5, 700, shade(SAFE, .25), 1.32)
    footer(11, "Quase todos começam por enganar uma pessoa, não uma máquina: na dúvida, parar e confirmar por outro caminho.")
    end(path)
