"""Parte 9: o aperto de mão do TLS."""
from nucleo import *
from ilustracoes import *
from ..local import *

YEL, RED_, BLU = "#facc15", "#dc2626", "#2563eb"
ORA, GRN, BRW = "#f97316", "#16a34a", "#7c4a1e"


def pot(cx, cy, color, s=1.0, label=None):
    """Lata de tinta."""
    w, h = 44 * s, 40 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5*s:.1f}" fill="{color}"/>')
    a(f'<ellipse cx="{cx:.1f}" cy="{y:.1f}" rx="{w/2:.1f}" ry="{7*s:.1f}" fill="{shade(color, .2)}"/>')
    a(f'<path d="M{x+4*s:.1f},{y:.1f} Q{cx:.1f},{y-26*s:.1f} {x+w-4*s:.1f},{y:.1f}" fill="none" stroke="#64748b" stroke-width="{2*s:.1f}"/>')
    if label:
        text(cx, cy + h / 2 + 18, label, 12.5, 700, MUTED, "middle")


def msg_box(x, y, w, h, color, title, body, n):
    rect(x, y, w, h, tint(color, .92), color, 1.8, 14)
    badge(x - 2, y + 4, n, color, 17, 17)
    yy = para(x + 30, y + 30, title, w - 50, 16, 800, shade(color, .2), 1.25)
    para(x + 30, yy + 4, body, w - 50, 14, 400, INK, 1.38)


def build(path):
    begin()
    header(9, "O aperto de mão do TLS", "O que acontece nos milissegundos antes de aparecer o cadeado no browser", TLS)

    # diagrama de sequência
    card(40, 160, 1120, 860, TLS)
    text(68, 200, "Cliente e servidor combinam uma fechadura nova", 19, 800, TLS)
    cxl, cxr = 210, 990
    laptop(cxl, 292, TLS, 3.0)
    text(cxl, 334, "O seu browser", 15, 800, INK, "middle")
    shop(cxr, 306, 170, 100, TLS, sign="banco.pt", sign_size=15)
    text(cxr, 334, "O servidor do banco", 15, 800, INK, "middle")
    for cx in (cxl, cxr):
        a(f'<line x1="{cx}" y1="350" x2="{cx}" y2="1000" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')

    msg_box(300, 362, 600, 104, TLS, "«Olá! Conheço estas fechaduras»",
            "O browser diz que versões e cifras sabe usar e envia já a sua metade da mistura secreta.", 1)
    line(cxl, 482, cxr - 6, 482, TLS, 2.6, arrow=True)
    msg_box(290, 500, 640, 126, TLS, "«Olá! Fica esta. Aqui está o meu alvará»",
            "O servidor escolhe a fechadura, envia o certificado (parte 5), a sua metade da mistura e uma assinatura feita com a chave privada (parte 4).", 2)
    line(cxr, 642, cxl + 6, 642, TLS, 2.6, arrow=True)
    msg_box(80, 664, 520, 126, CERT, "O browser confere o alvará",
            "Nome certo? Dentro da validade? Cadeia até uma raiz de confiança? A assinatura bate com a chave pública do certificado?", 3)
    rect(140, 810, 920, 82, tint(ASYM, .9), ASYM, 1.8, 14)
    badge(138, 814, 4, ASYM, 17, 17)
    para(170, 840, "Cada lado junta a sua parte secreta à metade que recebeu: os dois chegam à mesma chave, que nunca passou pela rede.", 870, 15, 700, shade(ASYM, .2), 1.35)
    # conversa cifrada
    a(f'<rect x="{cxl}" y="928" width="{cxr-cxl}" height="44" rx="22" fill="{SYM}"/>')
    badge(cxl - 30, 932, 5, SYM, 17, 17)
    padlock(cxl + 50, 954, 0.55, "#ffffff")
    text((cxl + cxr) / 2 + 20, 957, "Conversa cifrada com essa chave simétrica (parte 2)", 16, 800, "#fff", "middle")

    # mistura de tintas
    x = 1180
    card(x, 160, 700, 500, ASYM)
    text(x + 28, 200, "O truque da mistura de tintas", 19, 800, ASYM)
    para(x + 28, 228, "Como combinar um segredo à vista de todos (o método de Diffie-Hellman). Misturar tintas é fácil; separá-las outra vez é impossível.", 644, 14.5, 400, INK, 1.4)
    cA, cM, cB = x + 130, x + 350, x + 570
    text(cA, 318, "Ana", 16, 800, RED_, "middle")
    text(cM, 318, "À VISTA DE TODOS", 12.5, 800, MUTED, "middle", extra='letter-spacing="1.5"')
    text(cB, 318, "Bruno", 16, 800, BLU, "middle")
    # linha 1
    pot(cM, 372, YEL, 1.0, "cor comum")
    pot(cA - 30, 372, RED_, 0.9)
    pot(cA + 30, 372, YEL, 0.9)
    pot(cB - 30, 372, YEL, 0.9)
    pot(cB + 30, 372, BLU, 0.9)
    text(cA, 410, "+ a sua cor secreta", 12.5, 700, MUTED, "middle")
    text(cB, 410, "+ a sua cor secreta", 12.5, 700, MUTED, "middle")
    # linha 2: trocam
    pot(cA, 468, ORA, 1.0)
    pot(cB, 468, GRN, 1.0)
    line(cA + 34, 462, cB - 36, 490, MUTED, 2, arrow=True)
    line(cB - 34, 462, cA + 36, 490, MUTED, 2, arrow=True)
    text(cM, 456, "trocam as misturas", 13, 700, MUTED, "middle")
    # linha 3: resultado
    pot(cA - 30, 548, GRN, 0.9)
    pot(cA + 30, 548, RED_, 0.9)
    pot(cB - 30, 548, ORA, 0.9)
    pot(cB + 30, 548, BLU, 0.9)
    text(cA + 80, 556, "=", 22, 800, INK, "middle", raw=True)
    text(cB - 80, 556, "=", 22, 800, INK, "middle", raw=True)
    pot(cA + 125, 548, BRW, 1.0)
    pot(cB - 125, 548, BRW, 1.0)
    text(cM, 556, "a mesma cor!", 15, 800, shade(ASYM, .2), "middle")
    para(x + 28, 614, "Um espião vê o amarelo, o laranja e o verde, mas não consegue chegar ao castanho.", 644, 14, 700, MUTED, 1.35)

    # cartões finais
    info(x, 680, 340, 340, TLS, "Rápido",
         "Na versão atual (TLS 1.3) basta uma ida e volta antes de começar a conversa cifrada. Nas visitas seguintes, às vezes nem isso.", 14.5)
    info(x + 360, 680, 340, 340, TLS, "Sigilo para o futuro",
         "Cada ligação usa uma mistura nova, que depois se deita fora. Se um dia roubarem a chave privada do servidor, as conversas antigas continuam fechadas.", 14.5)
    # ilustração: uma ida e volta
    laptop(x + 70, 930, TLS, 1.8)
    shop(x + 270, 948, 80, 64, TLS)
    a(f'<path d="M{x+110},{900} Q{x+170},{860} {x+228},{900}" fill="none" stroke="{TLS}" stroke-width="2.6" marker-end="url(#ah-{TLS[1:]})"/>')
    a(f'<path d="M{x+228},{960} Q{x+170},{1000} {x+112},{960}" fill="none" stroke="{TLS}" stroke-width="2.6" marker-end="url(#ah-{TLS[1:]})"/>')
    # ilustração: uma chave por ligação
    xx = x + 360
    for i, (c, lab) in enumerate(((AMBER, "ontem"), (SYM, "há pouco"), (ASYM, "agora"))):
        kx = xx + 70 + i * 100
        key(kx - 22, 920, 0.95, c)
        text(kx, 970, lab, 13, 700, MUTED, "middle")
        if i < 2:
            a(f'<line x1="{kx-34}" y1="902" x2="{kx+30}" y2="940" stroke="{ATTACK}" stroke-width="3" opacity="0.7"/>')
    footer(9, "TLS (Transport Layer Security) é o «S» de HTTPS, FTPS e de muitos outros protocolos seguros (parte 10). Descrição: RFC 8446.")
    end(path)
