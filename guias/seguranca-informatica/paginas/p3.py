"""Parte 3: chaves pública e privada (a caixa do correio)."""
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(3, "A caixa do correio: chaves pública e privada", "Uma ranhura por onde todos podem pôr cartas e uma chave que só o dono tem", ASYM)
    scene(40, 160, 1100, 520)
    dwelling(1000, 638, 230, 190, "#0f766e")
    # caixa do correio num poste
    a(f'<rect x="652" y="560" width="12" height="78" fill="#64748b"/>')
    mailbox(658, 500, 1.15, ASYM, letter=True)
    person(800, 638, 1.05, VIOLET)
    key(800, 540, 0.8, ATTACK, angle=-20)
    text(800, 506, "Bruno", 16, 800, VIOLET, "middle")
    for i, (px, c) in enumerate(((220, BLUE), (330, GREEN), (440, AMBER))):
        person(px, 638, 0.85, c)
        envelope(px + 24, 560, 40, 26, "#fff")
    line(470, 560, 600, 470, MUTED, 2, "6 6", arrow=True)
    # balões
    rect(70, 190, 470, 110, "#fff", ASYM, 1.8, 14)
    text(92, 222, "Ranhura = chave pública", 17, 800, ASYM)
    para(92, 248, "Toda a gente a pode usar para pôr lá uma carta. Pode estar afixada à porta, à vista de todos.", 430, 14, 500, INK, 1.38)
    rect(600, 190, 500, 110, "#fff", ATTACK, 1.8, 14)
    text(622, 222, "Chave da caixa = chave privada", 17, 800, shade(ATTACK, .1))
    para(622, 248, "Só o Bruno a tem. Ninguém mais consegue tirar as cartas lá de dentro, nem quem as lá pôs.", 460, 14, 500, INK, 1.38)
    # ao lado: o par de chaves
    x = 1160
    card(x, 160, 720, 520, ASYM)
    text(x + 28, 200, "No computador: um par de chaves", 19, 800, ASYM)
    yy = para(x + 28, 230, "As duas chaves são criadas juntas, por matemática, e funcionam como par: o que uma tranca, só a outra abre.", 664, 14.5, 400, INK, 1.42)
    for i, (t, sub, c, ic) in enumerate((("Chave pública", "Partilha-se à vontade: vai no certificado do site ou no seu perfil.", ASYM, "slot"),
                                         ("Chave privada", "Nunca sai do seu dispositivo ou do servidor. Quem a tiver pode fazer-se passar por si.", ATTACK, "key"))):
        by = yy + 20 + i * 120
        rect(x + 28, by, 664, 104, tint(c, .9), None, 0, 12)
        if ic == "slot":
            mailbox(x + 80, by + 52, 0.55, c)
        else:
            key(x + 66, by + 52, 1.0, c)
        text(x + 140, by + 40, t, 18, 800, shade(c, .15))
        para(x + 140, by + 66, sub, 530, 14, 500, INK, 1.38)
    para(x + 28, yy + 262, "Os métodos mais conhecidos chamam-se RSA e curvas elípticas. É muito fácil calcular a chave pública a partir da privada; o contrário é, na prática, impossível.", 664, 14.5, 400, INK, 1.42)
    text(x + 28, 618, "ONDE APARECE", 12.5, 800, shade(ASYM, .2), extra='letter-spacing="1.5"')
    px = x + 28
    for t in ("HTTPS", "SSH", "WhatsApp e Signal", "Cartão de Cidadão"):
        wk = tw(T(t), 14, 700) + 26
        rect(px, 632, wk, 32, tint(ASYM, .88), None, 0, 16)
        text(px + wk / 2, 653, t, 14, 700, shade(ASYM, .25), "middle")
        px += wk + 10
    # em baixo: método híbrido
    y = 700
    card(40, y, 1340, 320, SYM)
    text(68, y + 40, "Na prática, as duas fechaduras trabalham juntas", 19, 800, SYM)
    para(68, y + 68, "O par de chaves é seguro mas lento. Por isso só é usado no início, para combinar uma chave simétrica; depois, tudo segue na fechadura rápida da parte 2.", 1280, 14.5, 400, INK, 1.42)
    steps = [("1", "A Ana mete uma cópia de uma chave nova na caixa do correio do Bruno.", "mail"),
             ("2", "Só o Bruno a consegue tirar, com a chave privada.", "priv"),
             ("3", "Agora os dois têm a mesma chave e trocam caixas trancadas, depressa.", "chest")]
    for i, (n, t, ic) in enumerate(steps):
        sx = 68 + i * 440
        rect(sx, y + 120, 410, 176, "#f8fafc", tint(SYM, .5), 1.6, 14)
        badge(sx + 30, y + 150, n, SYM, 18, 19)
        para(sx + 62, y + 156, t, 330, 14.5, 600, INK, 1.38)
        cx, cy = sx + 205, y + 252
        if ic == "mail":
            mailbox(cx - 50, cy - 4, 0.6, ASYM)
            key(cx + 30, cy, 1.0, SYM)
        elif ic == "priv":
            mailbox(cx - 50, cy - 4, 0.6, ASYM, open=True)
            key(cx + 30, cy, 1.0, ATTACK)
        else:
            chest(cx, cy, 1.0, "#92400e", SYM)
        if i < 2:
            text(sx + 425, y + 214, "→", 22, 800, SYM, "middle", raw=True)
    info(1400, y, 480, 320, SIGN, "E ao contrário?",
         "Se o dono usar a chave privada para marcar algo, qualquer pessoa pode confirmar a marca com a chave pública. É assim que funcionam as assinaturas digitais, na parte seguinte.", 14.5)
    wax_seal(1640, y + 250, 40, SIGN, "B")
    footer(3, "Hoje, o HTTPS combina a chave simétrica com um método aparentado, chamado Diffie-Hellman (parte 9).")
    end(path)
