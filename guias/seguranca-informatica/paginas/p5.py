"""Parte 5: certificados (alvarás) e a cadeia de confiança."""
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(5, "Alvarás: os certificados", "Como o browser sabe que está a falar com o banco verdadeiro e não com um impostor", CERT)
    scene(40, 160, 1100, 470)
    shop(400, 588, 380, 300, TLS, sign="banco.pt", sign_size=24, lock=SAFE)
    permit(282, 420, 100, 78, CERT)
    line(150, 470, 232, 430, CERT, 1.6)
    rect(56, 470, 150, 44, "#fff", CERT, 1.8, 12)
    text(131, 498, "alvará na parede", 13.5, 800, shade(CERT, .2), "middle")
    person(680, 588, 1.05, SLATE)
    # balão do cliente
    rect(720, 210, 390, 150, "#fff", SLATE, 1.8, 16)
    text(742, 244, "Antes de entrar, o cliente vê:", 15, 800, INK)
    bullets(742, 272, ["o nome no alvará é o desta loja?", "ainda está dentro da validade?", "foi passado por uma entidade em quem confio?"], 350, 14, INK, CERT)
    para(70, 200, "Qualquer pessoa pode pintar «Banco» na fachada. O alvará é que prova quem é o dono.", 380, 14.5, 600, INK, 1.4)
    # o que está num certificado
    x = 1160
    card(x, 160, 720, 470, CERT)
    text(x + 28, 200, "O que está num certificado", 19, 800, CERT)
    fields = [("Nome do site", "banco.pt", SLATE),
              ("Chave pública do site", "a «ranhura» da parte 3", ASYM),
              ("Quem o emitiu", "uma autoridade de certificação", CERT),
              ("Validade", "de … até …", AUTH),
              ("Assinatura do emissor", "o selo da parte 4", SIGN)]
    yy = 226
    for t, v, c in fields:
        rect(x + 28, yy, 664, 56, tint(c, .9), None, 0, 10)
        a(f'<rect x="{x+28}" y="{yy}" width="6" height="56" rx="3" fill="{c}"/>')
        text(x + 50, yy + 35, t, 15.5, 800, shade(c, .2))
        text(x + 672, yy + 35, v, 14.5, 600, INK, "end")
        yy += 64
    para(x + 28, yy + 22, "Se alguém alterar uma letra que seja, a assinatura do emissor deixa de bater certo.", 664, 14.5, 700, INK, 1.42)
    # cadeia de confiança
    y = 650
    card(40, y, 900, 370, CERT)
    text(68, y + 40, "A cadeia de confiança", 19, 800, CERT)
    para(68, y + 66, "O browser sobe a cadeia até encontrar uma raiz em que confia.", 840, 14, 600, MUTED, 1.35)
    chain = [("Autoridade raiz", "vem já instalada no sistema e no browser", "como o Estado", shade(CERT, .25)),
             ("Autoridade intermédia", "assinada pela raiz", "como a câmara municipal", CERT),
             ("Certificado do site", "assinado pela intermédia", "como o alvará da loja", tint(CERT, .25))]
    for i, (t, sub, an, c) in enumerate(chain):
        cy = y + 88 + i * 92
        rect(68, cy, 520, 74, tint(c, .85), c, 2, 14)
        permit(108, cy + 37, 48, 40, c)
        text(150, cy + 32, t, 16.5, 800, shade(c, .25))
        text(150, cy + 56, sub, 13.5, 600, INK)
        text(608, cy + 44, an, 14.5, 700, MUTED)
        if i < 2:
            text(328, cy + 90, "↓", 18, 800, CERT, "middle", raw=True)
    # validade cada vez mais curta
    x = 960
    card(x, y, 450, 370, AUTH)
    text(x + 28, y + 40, "Alvarás cada vez mais curtos", 19, 800, AUTH)
    para(x + 28, y + 68, "Validade máxima dos certificados de sites, decidida pelos browsers e autoridades:", 394, 14, 400, INK, 1.4)
    bars = [("até mar 2026", 398), ("desde mar 2026", 200), ("mar 2027", 100), ("mar 2029", 47)]
    for i, (t, d) in enumerate(bars):
        by = y + 140 + i * 50
        text(x + 28, by + 22, t, 13.5, 700, INK)
        bw = 170 * d / 398
        rect(x + 160, by + 4, bw, 26, AUTH if i else tint(AUTH, .5), None, 0, 6)
        text(x + 168 + bw, by + 23, f"{d} {T('dias')}", 13.5, 800, shade(AUTH, .2), raw=True)
    para(x + 28, y + 352 - 20, "Por isso a renovação já é automática.", 394, 13.5, 600, MUTED, 1.35)
    # o cadeado
    info(1430, y, 450, 370, ATTACK, "O que o cadeado não diz",
         "O cadeado garante que a ligação está cifrada e que o alvará é mesmo deste endereço. Não garante que a loja é honesta: um site falso também pode ter certificado, se o endereço for dele (banco-pt-seguro.com, por exemplo).", 14.5)
    bx, by = 1458, y + 250
    rect(bx, by, 394, 48, "#f1f5f9", "#cbd5e1", 1.6, 24)
    padlock(bx + 28, by + 26, 0.42, SAFE)
    mono(bx + 52, by + 31, T("banco-pt-seguro.com"), 16, shade(ATTACK, .1))
    para(bx, by + 78, "Tem cadeado, mas não é o endereço do banco.", 394, 13.5, 700, shade(ATTACK, .15), 1.35)
    footer(5, "Se o browser avisar que o certificado é inválido ou de outro nome, é como um alvará caducado ou de outra loja: não entrar.")
    end(path)
