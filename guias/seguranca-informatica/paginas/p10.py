"""Parte 10: protocolos com e sem fechadura."""
from nucleo import *
from ilustracoes import *
from ..local import *
from nucleo.svg import real_width


def proto(x, y, w, h, name, port, body, ok):
    c = SAFE if ok else ATTACK
    rect(x, y, w, h, tint(c, .93), tint(c, .5), 1.6, 14)
    if ok:
        padlock(x + 30, y + 34, 0.5, c)
    else:
        a(f'<g opacity="0.9">')
        padlock(x + 30, y + 34, 0.5, c, open=True)
        a('</g>')
    text(x + 58, y + 40, name, 19, 900, shade(c, .2), raw=True)
    pw = real_width(name, 19, 900)
    lab = T("porta") + f" {port}"
    a(f'<rect x="{x+66+pw:.1f}" y="{y+22}" width="{real_width(lab, 13, 800)+20:.1f}" height="24" rx="12" fill="#fff" stroke="{tint(c, .4)}" stroke-width="1.4"/>')
    text(x + 76 + pw, y + 39, lab, 13, 800, shade(c, .2), raw=True)
    para(x + 20, y + 74, body, w - 40, 14, 400, INK, 1.38)


def build(path):
    begin()
    header(10, "Protocolos com e sem fechadura", "HTTP e HTTPS, FTP, FTPS e SFTP, Telnet e SSH: o que muda é haver fechadura", TLS)
    scene(40, 160, 1840, 320)
    para(70, 204, "O endereço de um servidor é como a morada de um prédio; a porta é o número da porta lá dentro. Cada serviço atende numa porta conhecida.", 560, 15.5, 600, INK, 1.42)
    para(70, 330, "Sem fechadura, quem estiver no caminho lê e pode alterar tudo, incluindo palavras-passe. Com fechadura, vê apenas que há conversa.", 560, 15, 700, shade(TLS, .2), 1.42)
    bx, bw = 700, 1150
    a(f'<rect x="{bx}" y="200" width="{bw}" height="240" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/>')
    a(f'<rect x="{bx-10}" y="190" width="{bw+20}" height="18" rx="6" fill="#94a3b8"/>')
    doors = [(80, "HTTP", False), (443, "HTTPS", True), (21, "FTP", False), (22, "SSH · SFTP", True), (23, "Telnet", False)]
    for i, (n, name, ok) in enumerate(doors):
        dx = bx + 70 + i * 220
        c = SAFE if ok else ATTACK
        door(dx, 270, 84, 168, WOOD, open=not ok, number=n, lock=SAFE if ok else None)
        text(dx + 42, 470, name, 15, 800, shade(c, .2), "middle", raw=True)
        if not ok:
            envelope(dx + 130, 330, 44, 30, "#fff", tint(ATTACK, .3))
            a(f'<circle cx="{dx+150}" cy="378" r="11" fill="{tint(ATTACK, .45)}"/>')
            a(f'<path d="M{dx+136},{410} Q{dx+150},{388} {dx+164},{410} Z" fill="{tint(ATTACK, .45)}"/>')

    # tabela
    y = 500
    card(40, y, 1840, 520, TLS)
    text(68, y + 40, "Os pares mais comuns", 19, 800, TLS)
    text(560, y + 40, "SEM FECHADURA", 13, 800, shade(ATTACK, .2), "middle", extra='letter-spacing="1.5"')
    text(1365, y + 40, "COM FECHADURA", 13, 800, shade(SAFE, .2), "middle", extra='letter-spacing="1.5"')
    rows = [
        ("Páginas web", [("HTTP", 80, "As páginas e o que escreve nos formulários viajam à vista de todos.", False)],
         [("HTTPS", 443, "O mesmo HTTP, mas dentro de uma ligação TLS (parte 9). É o cadeado do browser. Hoje é o normal: os browsers avisam quando um site não o usa.", True)]),
        ("Ficheiros", [("FTP", 21, "Os ficheiros e a palavra-passe passam em claro. Ainda aparece em alojamentos antigos: evitar.", False)],
         [("FTPS", "21 · 990", "O FTP de sempre com TLS por cima, como no HTTPS; o servidor apresenta um certificado.", True),
          ("SFTP", 22, "Apesar do nome, não é FTP: é outro protocolo, que corre dentro do SSH.", True)]),
        ("Terminal remoto", [("Telnet", 23, "Cada comando e a palavra-passe seguem em claro. Hoje só resta em equipamento antigo.", False)],
         [("SSH", 22, "Terminal cifrado; entra com palavra-passe ou com um par de chaves (parte 3). Na primeira ligação mostra a «impressão digital» do servidor: convém confirmá-la.", True)]),
    ]
    for i, (cat, bad, good) in enumerate(rows):
        ry = y + 62 + i * 148
        text(68, ry + 72, cat, 17, 800, INK)
        x = 250
        for nm, pt, body, ok in bad:
            proto(x, ry, 560, 134, nm, pt, body, ok)
        text(838, ry + 76, "→", 26, 800, MUTED, "middle", raw=True)
        gw = (1850 - 870 - 16 * (len(good) - 1)) / len(good)
        for k, (nm, pt, body, ok) in enumerate(good):
            proto(870 + k * (gw + 16), ry, gw, 134, nm, pt, body, ok)

    footer(10, "Outros com fechadura: e-mail com TLS (IMAPS 993, SMTPS 465), DNS sobre HTTPS e as VPN. O número da porta é convenção; o que protege é a cifra.")
    end(path)
