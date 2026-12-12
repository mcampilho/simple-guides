"""Parte 2: criptografia simétrica (a mesma chave tranca e abre)."""
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(2, "Fechaduras simétricas", "A mesma chave tranca e abre: rápido e seguro, desde que só as pessoas certas tenham uma cópia", SYM)
    scene(40, 160, 1840, 400)
    # Ana e Bruno
    dwelling(250, 518, 200, 150, "#b45309")
    person(410, 518, 1.0, BLUE)
    key(410, 420, 0.9, SYM)
    text(410, 395, "Ana", 17, 800, BLUE, "middle")
    dwelling(1670, 518, 200, 150, "#0f766e")
    person(1510, 518, 1.0, VIOLET)
    key(1470, 420, 0.9, SYM)
    text(1510, 395, "Bruno", 17, 800, VIOLET, "middle")
    # estafeta com a caixa
    line(470, 470, 1440, 470, MUTED, 2, "8 8")
    chest(960, 452, 1.1, "#92400e", SYM)
    person(870, 518, 0.9, SLATE)
    text(960, 518 + 28, "a caixa viaja trancada", 14, 700, MUTED, "middle")
    # intruso
    person(1110, 330, 0.85, ATTACK, hat="#1e293b")
    rect(1150, 230, 330, 64, "#fff", ATTACK, 1.8, 14)
    para(1166, 256, "Vê a caixa a passar, mas sem a chave não a consegue abrir.", 300, 13.5, 700, shade(ATTACK, .15), 1.3)
    rect(80, 190, 480, 80, "#fff", SYM, 1.8, 14)
    para(100, 220, "A Ana e o Bruno têm cópias da mesma chave. Ela tranca a caixa; ele abre-a com a cópia dele.", 520, 15, 600, INK, 1.4)
    # no computador
    y = 580
    card(40, y, 900, 440, SYM)
    text(68, y + 40, "No computador: cifrar e decifrar", 19, 800, SYM)
    msg = T("Olá Bruno, o código é 4721")
    ct = AES_DEMO.get(msg, AES_DEMO["Olá Bruno, o código é 4721"])
    rows = [("MENSAGEM", msg, False, INK), ("CIFRADA COM A CHAVE", ct[:44] + "…", True, SYM), ("DECIFRADA COM A MESMA CHAVE", msg, False, INK)]
    yy = y + 80
    for i, (lab, val, is_hex, col) in enumerate(rows):
        rect(68, yy, 844, 72, tint(SYM, .92) if is_hex else "#f8fafc", tint(SYM, .5), 1.6, 12)
        text(88, yy + 26, lab, 12, 800, shade(SYM, .2), extra='letter-spacing="1.2"')
        if is_hex:
            mono(88, yy + 54, val, 17, shade(SYM, .3))
        else:
            text(88, yy + 54, val, 18, 700, INK, raw=True)
        if i < 2:
            key(470, yy + 92, 0.55, SYM, angle=90)
            text(500, yy + 97, "AES" if i == 0 else "AES", 13, 800, SYM, raw=True)
        yy += 114
    para(68, y + 412, "Exemplo real com AES, o algoritmo simétrico mais usado. Sem a chave, o texto cifrado parece ruído.", 844, 13, 500, MUTED, 1.35)
    # cartões
    x = 960
    info(x, y, 450, 210, SYM, "Rápida e usada em todo o lado",
         "Cifra o disco do portátil e do telemóvel, o Wi-Fi de casa e, depois de combinada a chave, quase toda a comunicação na internet.", 14.5)
    laptop(x + 80, y + 166, SYM, 1.5)
    phone(x + 190, y + 166, SYM, 1.5)
    wifi(x + 290, y + 186, SYM, 1.4)
    info(x + 470, y, 450, 210, SYM, "O segredo está na chave",
         "O desenho do AES é público e foi estudado por milhares de especialistas. A segurança vem só de ninguém conhecer a chave.", 14.5)
    for k, (t, c) in enumerate((("desenho: público", SAFE), ("chave: secreta", ATTACK))):
        wk = tw(T(t), 14, 800) + 28
        xx = x + 498 + k * 200
        rect(xx, y + 150, wk, 32, tint(c, .88), c, 1.6, 16)
        text(xx + wk / 2, y + 171, t, 14, 800, shade(c, .2), "middle")
    card(x, y + 230, 920, 210, ATTACK)
    text(x + 28, y + 268, "O problema: como entregar a cópia da chave?", 19, 800, ATTACK)
    para(x + 28, y + 296, "Se a Ana enviar a cópia pelo mesmo estafeta, quem a intercetar fica a poder abrir todas as caixas. Na internet falamos com sites que nunca vimos: não há como trocar chaves em pessoa. A solução está na parte seguinte.", 600, 14.5, 400, INK, 1.42)
    key(x + 760, y + 340, 1.3, SYM)
    a(f'<line x1="{x+720}" y1="{y+300}" x2="{x+850}" y2="{y+390}" stroke="{ATTACK}" stroke-width="6" stroke-linecap="round"/>')
    a(f'<line x1="{x+850}" y1="{y+300}" x2="{x+720}" y2="{y+390}" stroke="{ATTACK}" stroke-width="6" stroke-linecap="round"/>')
    footer(2, "O número de chaves possíveis é tão grande que experimentá-las todas levaria muito mais do que a idade do Universo.")
    end(path)
