"""Parte 12: boas práticas e fontes."""
from nucleo import *
from ilustracoes import *
from ..local import *

TIPS = [
    ("Atualizações automáticas", "Sistema, browser e apps: a maioria dos ataques usa falhas já corrigidas.", BLUE),
    ("Gestor de palavras-passe", "Uma palavra-passe longa e diferente por serviço, sem ter de as decorar.", HASH),
    ("Segundo fator ou passkeys", "Primeiro no e-mail e no banco: são as contas que abrem as outras.", AUTH),
    ("Cópias de segurança", "Regulares, e pelo menos uma guardada fora do computador.", TEAL),
    ("Olhar para o endereço", "Antes de escrever dados, confirmar o nome do site. Desconfiar da pressa.", ATTACK),
    ("Avisos de certificado", "Se o browser avisa que a ligação não é segura, não avançar.", CERT),
    ("Wi-Fi de casa", "Cifra WPA2 ou WPA3 e uma palavra-passe própria no router, não a de fábrica.", PURPLE),
    ("Só de fontes oficiais", "Apps e programas das lojas e sites dos fabricantes; anexos inesperados, não.", OCHRE),
    ("Disco cifrado e ecrã bloqueado", "Se o portátil ou o telemóvel se perder, os dados ficam fechados.", SYM),
    ("O e-mail é a chave-mestra", "Quem o controla pode repor as palavras-passe de quase tudo.", RED),
]

SOURCES = [
    ("NIST SP 800-63B, rev. 4 (2025)", "regras de palavras-passe e autenticação", "pages.nist.gov/800-63-4"),
    ("CA/Browser Forum, votação SC081v3", "validade cada vez mais curta dos certificados", "cabforum.org"),
    ("RFC 8446", "a versão 1.3 do TLS", "rfc-editor.org/rfc/rfc8446"),
    ("OWASP", "guardar palavras-passe; riscos mais comuns", "owasp.org"),
    ("FIDO Alliance", "passkeys", "fidoalliance.org/passkeys"),
    ("SHAttered (2017)", "a primeira colisão de SHA-1", "shattered.io"),
    ("Equipa BLAKE3", "a função de hash BLAKE3", "github.com/BLAKE3-team/BLAKE3"),
    ("Let's Encrypt", "certificados gratuitos e automáticos", "letsencrypt.org"),
    ("CNCS e ENISA", "conselhos para o público em Portugal e na UE", "cncs.gov.pt · enisa.europa.eu"),
]


def build(path):
    begin()
    header(12, "Boas práticas e fontes", "Dez hábitos que fecham quase todas as portas, e onde aprender mais", SAFE)
    card(40, 160, 1180, 860, SAFE)
    text(68, 200, "A lista da casa segura", 19, 800, SAFE)
    for i, (t, body, c) in enumerate(TIPS):
        col, row = i % 2, i // 2
        x, y = 68 + col * 576, 236 + row * 154
        rect(x, y, 552, 138, tint(c, .93), None, 0, 14)
        a(f'<rect x="{x+20}" y="{y+34}" width="34" height="34" rx="8" fill="#fff" stroke="{c}" stroke-width="2.6"/>')
        text(x + 37, y + 60, "✓", 22, 900, c, "middle", raw=True)
        yy = para(x + 72, y + 56, t, 460, 17, 800, shade(c, .2), 1.25)
        para(x + 72, yy + 6, body, 460, 14.5, 400, INK, 1.4)

    info(1240, 160, 640, 300, ATTACK, "Se algo correr mal",
         "Mudar a palavra-passe da conta afetada e de todas as que a usavam; ativar o segundo fator; avisar o banco se houver dados de pagamento. Em Portugal, incidentes podem ser comunicados ao CERT.PT (CNCS); burlas, à PSP, GNR ou PJ.", 14.5)

    door(1290, 354, 56, 100, WOOD, open=True)
    padlock(1318, 346, 0.6, ATTACK, open=True)
    line(1370, 406, 1440, 406, MUTED, 2.2, arrow=True)
    door(1460, 354, 56, 100, WOOD, lock=SAFE)
    clabel(1700, 354, 100, "trocar a fechadura e avisar quem precisa de saber", 250, 14.5, shade(SAFE, .2), 700)
    card(1240, 480, 640, 540, SLATE)
    text(1268, 520, "Fontes e para saber mais", 19, 800, INK)
    y = 556
    for name, what, url in SOURCES:
        text(1268, y, name, 14.5, 800, INK)
        text(1268, y + 20, what, 13, 400, MUTED)
        text(1852, y + 20, T(url) if "cncs" in url else url, 12.5, 600, shade(BLUE, .1), "end", raw=True)
        y += 50
    footer(12, "Nenhuma fechadura é perfeita: o objetivo é ser uma casa mais difícil do que a do vizinho, e saber o que fazer se alguém entrar.")
    end(path)
