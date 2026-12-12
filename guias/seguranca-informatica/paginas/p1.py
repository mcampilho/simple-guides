"""Parte 1: a casa e o que queremos proteger."""
from nucleo import *
from ilustracoes import *
from ..local import *

GOALS = [("Confidencialidade", "Só quem deve consegue ver. Na casa: cortinas corridas e um cofre.", SYM, "curtain",
          "Ninguém lê as suas mensagens pelo caminho."),
         ("Integridade", "Ninguém altera nada sem se notar. Na casa: um selo numerado na porta.", HASH, "seal",
          "Ninguém troca o IBAN numa fatura enviada por email."),
         ("Autenticidade", "Sabemos quem está do outro lado. Na casa: o cartão de identificação.", AUTH, "id",
          "O site do banco é mesmo o do banco."),
         ("Disponibilidade", "Quem tem direito consegue entrar quando precisa. Na casa: a porta não está bloqueada.", CERT, "door",
          "O site não vai abaixo com milhões de pedidos falsos.")]

MAP = [("Fechadura e chave", "Cifra e chave", SYM),
       ("Caixa do correio", "Chave pública e privada", ASYM),
       ("Selo de lacre", "Assinatura digital", SIGN),
       ("Alvará na parede", "Certificado", CERT),
       ("Selo numerado", "Hash", HASH),
       ("Receção e cartão de acesso", "Autenticação e autorização", AUTH),
       ("Número da porta", "Porta de rede (80, 443, 22…)", SLATE),
       ("Sala fechada ou janela aberta", "HTTPS ou HTTP", TLS)]


def build(path):
    begin()
    header(1, "A casa e o que protegemos", "Pensar num computador como uma casa ou uma loja ajuda a perceber para que serve cada peça", SLATE)
    # cena
    scene(40, 160, 900, 520)
    text(70, 200, "A SUA CASA DIGITAL", 14, 800, MUTED, extra='letter-spacing="2"')
    para(70, 226, "Dentro estão as suas contas, ficheiros, fotografias e conversas.", 360, 14.5, 500, INK, 1.4)
    dwelling(490, 638, 300, 230, "#b45309", lock=SYM)
    # cofre lá dentro (janela com cortina)
    window(364, 454, 60, 54, curtain=tint(SYM, .3))
    wax_seal(452, 524, 16, RED)
    person(740, 638, 1.15, AUTH)
    id_card(810, 560, 0.6, AUTH)
    # chamadas
    for (tx, ty, lx, ly, t, c) in ((300, 330, 380, 462, "cortina: ninguém espreita", SYM),
                                   (300, 610, 445, 528, "selo: ninguém mexe sem se notar", HASH),
                                   (780, 300, 515, 560, "fechadura: só entra quem tem a chave", SYM),
                                   (790, 470, 755, 540, "quem bate à porta mostra quem é", AUTH)):
        line(lx, ly, tx, ty + 6, c, 1.6, "4 4")
        rect(tx - tw(t, 13, 700) / 2 - 10, ty - 12, tw(t, 13, 700) + 20, 26, "#fff", c, 1.6, 13)
        text(tx, ty + 6, t, 13, 700, shade(c, .2), "middle")
    # quatro objetivos
    x0, y0, w, h = 960, 160, 450, 252
    for i, (t, d, c, icon, ex) in enumerate(GOALS):
        x, y = x0 + (i % 2) * (w + 20), y0 + (i // 2) * (h + 16)
        card(x, y, w, h, c)
        cx, cy = x + 70, y + 86
        a(f'<circle cx="{cx}" cy="{cy}" r="46" fill="{tint(c, .88)}"/>')
        if icon == "curtain":
            window(cx - 26, cy - 24, 52, 48, curtain=tint(c, .3))
        elif icon == "seal":
            wax_seal(cx, cy, 28, c, "#")
        elif icon == "id":
            id_card(cx, cy, 0.7, c)
        else:
            door(cx - 18, cy - 32, 36, 62, WOOD, open=True)
        text(x + 134, y + 78, t, 20, 800, c)
        para(x + 134, y + 106, d, w - 160, 14.5, 400, INK, 1.42)
        rect(x + 28, y + h - 82, w - 56, 62, tint(c, .9), None, 0, 10)
        text(x + 44, y + h - 56, "NO COMPUTADOR", 11.5, 800, shade(c, .2), extra='letter-spacing="1.2"')
        text(x + 44, y + h - 34, ex, 14, 600, INK)
    para(980, 712, "Quase tudo o que se segue serve um destes quatro objetivos.", 900, 15.5, 700, INK, 1.4)
    # mapa de analogias
    y = 740
    section(40, y + 20, "O MAPA DESTE GUIA", MUTED)
    cw, ch = 445, 110
    for i, (h_, r_, c) in enumerate(MAP):
        x, yy = 40 + (i % 4) * (cw + 20), y + 40 + (i // 4) * (ch + 14)
        rect(x, yy, cw, ch, "#fff", tint(c, .5), 2, 14)
        a(f'<rect x="{x}" y="{yy}" width="8" height="{ch}" rx="4" fill="{c}"/>')
        text(x + 26, yy + 40, h_, 17, 800, shade(c, .15))
        text(x + 26, yy + 64, "↓", 15, 800, MUTED, raw=True)
        text(x + 26, yy + 90, r_, 15.5, 600, INK)
    footer(1, "As analogias simplificam: cada parte explica também o que acontece de facto no computador.")
    end(path)
