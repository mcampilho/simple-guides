"""Parte 8: autenticação e autorização."""
from nucleo import *
from ilustracoes import *
from ..local import *


def fingerprint(cx, cy, s=1.0, color=AUTH):
    for k in range(5):
        r = (6 + 7 * k) * s
        a(f'<path d="M{cx-r:.1f},{cy+r*0.3:.1f} A{r:.1f},{r*1.15:.1f} 0 1 1 {cx+r:.1f},{cy+r*0.3:.1f}" fill="none" stroke="{color}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')


def bubble(cx, cy, w, h, t, color=AUTH):
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<path d="M{cx-8:.1f},{cy+h/2-1:.1f} L{cx-14:.1f},{cy+h/2+14:.1f} L{cx+6:.1f},{cy+h/2-1:.1f} Z" fill="#fff" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/>')
    a(f'<rect x="{cx-10:.1f}" y="{cy+h/2-3:.1f}" width="18" height="5" fill="#fff"/>')
    text(cx, cy + 7, t, 20, 900, shade(color, .2), "middle", raw=True)


def mark(cx, cy, ok):
    c = SAFE if ok else ATTACK
    a(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{c}"/>')
    text(cx, cy + 6, "✓" if ok else "✗", 17, 900, "#fff", "middle", raw=True)


def build(path):
    begin()
    header(8, "Autenticação e autorização", "Primeiro provar quem é; depois decidir o que pode fazer", AUTH)
    scene(40, 160, 1840, 360)

    # 1. receção
    section(70, 205, "1 · AUTENTICAÇÃO", shade(AUTH, .2))
    para(70, 234, "Quem é você? A receção confere o documento antes de dar acesso.", 460, 15, 600, INK, 1.4)
    person(250, 396, 1.2, SLATE)
    rect(150, 400, 220, 78, WOOD, None, 0, 6)
    rect(140, 392, 240, 14, shade(WOOD, .2), None, 0, 4)
    text(260, 450, "RECEÇÃO", 13, 800, "#fde68a", "middle", extra='letter-spacing="2"')
    person(500, 478, 1.25, AUTH)
    id_card(420, 372, 0.75, AUTH)

    # 2. cartão
    line(570, 380, 650, 380, MUTED, 2.2, "7 6", arrow=True)
    section(680, 205, "2 · RECEBE UM CARTÃO", shade(AUTH, .2))
    para(680, 234, "O cartão lembra que já se identificou, sem ter de mostrar o documento a cada porta. No computador chama-se sessão.", 420, 15, 600, INK, 1.4)
    key_card(860, 395, 1.6, AUTH, T("PISO 2"))
    line(1000, 380, 1080, 380, MUTED, 2.2, "7 6", arrow=True)

    # 3. portas
    section(1110, 205, "3 · AUTORIZAÇÃO", shade(AUTH, .2))
    para(1110, 234, "O que pode fazer? Cada porta decide se aquele cartão a abre.", 330, 15, 600, INK, 1.4)
    bx, bw = 1470, 380
    a(f'<rect x="{bx}" y="196" width="{bw}" height="282" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/>')
    floors = [("Piso 3 · cofre", False), ("Piso 2 · o seu quarto", True), ("Piso 1 · ginásio", True)]
    for i, (lab, ok) in enumerate(floors):
        fy = 200 + i * 92
        if i:
            a(f'<line x1="{bx}" y1="{fy-2}" x2="{bx+bw}" y2="{fy-2}" stroke="#cbd5e1" stroke-width="2.5"/>')
        door(bx + 24, fy + 18, 42, 66, WOOD if ok else SLATE, lock=None if ok else ATTACK)
        text(bx + 86, fy + 56, lab, 15, 700, INK)
        mark(bx + bw - 34, fy + 50, ok)
    para(1110, 360, "Estar autenticado não dá acesso a tudo: o cartão do hóspede não abre o cofre.", 330, 14, 700, shade(AUTH, .2), 1.35)

    # cartões em baixo
    y = 540
    card(40, y, 900, 480, AUTH)
    text(68, y + 40, "Três tipos de prova", 19, 800, AUTH)
    kinds = [("Algo que sabe", "palavra-passe, PIN", "sabe"), ("Algo que tem", "telemóvel, chave física, cartão", "tem"),
             ("Algo que é", "impressão digital, rosto", "é")]
    for i, (t, ex, k) in enumerate(kinds):
        cx = 68 + i * 290
        rect(cx, y + 64, 270, 190, tint(AUTH, .92), None, 0, 14)
        if k == "sabe":
            bubble(cx + 135, y + 116, 110, 46, "• • • •")
        elif k == "tem":
            phone(cx + 100, y + 122, AUTH, 1.3)
            key(cx + 170, y + 124, 0.9, AMBER)
        else:
            fingerprint(cx + 135, y + 122, 1.05)
        text(cx + 135, y + 198, t, 16.5, 800, shade(AUTH, .2), "middle")
        clabel(cx + 135, y + 206, 40, ex, 240, 13.5, MUTED, 600)
    yy = para(68, y + 290, "Autenticação de dois fatores (2FA): juntar duas provas de tipos diferentes. Quem descobrir a palavra-passe continua sem o telemóvel.", 840, 15, 600, INK, 1.4)
    rect(68, yy + 6, 840, 128, "#f8fafc", None, 0, 12)
    section(88, yy + 34, "NEM TODOS OS SEGUNDOS FATORES VALEM O MESMO", MUTED)
    rows = [("Código por SMS", "o mais fraco: o número pode ser desviado (troca de cartão SIM)", ATTACK),
            ("App autenticadora", "melhor: o código é gerado no próprio telemóvel", AMBER),
            ("Chave física ou passkey", "o mais forte: não se deixa enganar por sites falsos", SAFE)]
    for i, (t, d, c) in enumerate(rows):
        ry = yy + 62 + i * 26
        a(f'<circle cx="96" cy="{ry-5}" r="6" fill="{c}"/>')
        text(112, ry, t, 14, 800, shade(c, .15))
        text(112 + 200, ry, d, 13.5, 500, INK)

    # passkeys
    x = 960
    info(x, y, 450, 480, AUTH, "Chaves de acesso (passkeys)",
         "Uma chave que só roda na fechadura verdadeira: levada a uma loja falsa, não abre nada. Por isso resiste ao phishing (parte 11). Usa o par de chaves da parte 3: a privada fica no telemóvel ou no computador e o site guarda só a pública. Desbloqueia-se com o dedo, o rosto ou um PIN.", 14.5)
    door(x + 60, y + 300, 60, 104, WOOD, lock=SAFE)
    key(x + 160, y + 352, 1.1, SAFE)
    mark(x + 214, y + 318, True)
    shop(x + 340, y + 404, 140, 110, ATTACK, sign="b4nco", sign_size=14, lock=SLATE)
    mark(x + 414, y + 300, False)
    clabel(x + 130, y + 412, 50, "porta verdadeira: abre", 200, 13.5, shade(SAFE, .2), 700)
    clabel(x + 340, y + 412, 50, "loja falsa: não abre", 190, 13.5, shade(ATTACK, .2), 700)

    # sessões e privilégio
    x = 1430
    card(x, y, 450, 480, AUTH)
    yy = para(x + 28, y + 38, "Sessões e privilégios", 420, 18.5, 800, AUTH, 1.25)
    yy = para(x + 28, yy + 8, "A sessão é como a pulseira do hotel: vale até ao fim da estadia. Por isso convém terminar sessão em computadores partilhados.", 394, 14.5, 400, INK, 1.42)
    a(f'<rect x="{x+60}" y="{yy+14}" width="150" height="26" rx="13" fill="{AUTH}"/>')
    a(f'<rect x="{x+182}" y="{yy+18}" width="18" height="18" rx="4" fill="#fde68a"/>')
    yy = para(x + 28, yy + 78, "Menor privilégio: cada pessoa e cada programa recebe só as chaves de que precisa. A chave da limpeza abre os quartos, mas não o cofre.", 394, 14.5, 400, INK, 1.42)
    ring_of_keys(x + 120, yy + 40, 1.3, AMBER, 4)
    padlock(x + 300, yy + 50, 0.9, ATTACK)
    mark(x + 340, yy + 24, False)

    footer(8, "Autenticação: «quem é você?». Autorização: «o que pode fazer?». Em inglês abreviam-se authn e authz.")
    end(path)
