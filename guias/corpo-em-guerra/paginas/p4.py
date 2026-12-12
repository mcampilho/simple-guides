"""Parte 4: infiltração e alarme (dias 0 a 2)."""
from nucleo import *
from ilustracoes import *
from ..local import *

STEPS = [
    ("Desembarque", "O vírus chega em gotículas e aerossóis e cai no muco. Os cílios varrem o muco para a garganta, onde é engolido, e muitos invasores vão com ele."),
    ("Infiltração", "Alguns atravessam o muco e entram nas células pela fechadura certa. Começam logo a fabricar cópias. Na COVID-19, o vírus já se deteta na garganta cerca de 40 horas depois."),
    ("A sirene toca", "A célula infetada deteta material genético estranho e lança interferões. As vizinhas erguem um escudo antiviral, o que torna mais difícil a entrada e a multiplicação do vírus."),
    ("Primeiros reforços", "O alarme chama as primeiras tropas do sangue. O SARS-CoV-2 consegue abafar e atrasar a sirene: multiplica-se mais tempo sem dar sinal."),
]


def build(path):
    begin()
    header(4, "Infiltração e alarme", "O inimigo entra sem se fazer notar, mas as células da fronteira dão o alarme", PINK)
    day_badge("Dias 0 a 2", "Infiltração", RED)
    # cena
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "INTERIOR DO NARIZ E DA GARGANTA", 14, 800, MUTED, extra='letter-spacing="2"')
    ex, ey, n, cw = 80, 520, 10, 103
    epithelium(ex, ey, n * cw, 150, n, infected=(4,), shield=(2, 3, 5, 6))
    # invasores a chegar
    for k in range(9):
        a(f'<circle cx="{120 + k * 26}" cy="{236 + k * 20}" r="{6 - k * 0.4:.1f}" fill="{BLUE}" fill-opacity="0.25"/>')
    for (x, y, r) in ((260, 300, 22), (380, 380, 18), (520, 250, 20), (210, 492, 13), (700, 330, 15)):
        virus(x, y, r, RED, face=r >= 18)
    text(560, 300, "vírus a chegar", 15, 700, RED, style="italic")
    # preso no muco e varrido
    arrow(820, 454, 1100, 454, SLATE, 2.5)
    text(960, 440, "os cílios varrem o muco", 14, 700, SLATE, "middle", "italic")
    # célula infetada com cópias
    icx = ex + 4 * cw + cw / 2
    for k in range(6):
        virus(icx - 26 + (k % 3) * 26, ey + 40 + (k // 3) * 34, 7, RED)
    virus(icx, ey - 18, 12, RED)
    # sirene e interferões
    siren(icx, ey - 74, 1.5, PINK)
    for k in range(3):
        r = 80 + k * 62
        a(f'<path d="M{icx - r:.0f},{ey - 10} A{r},{r*0.5:.0f} 0 0 1 {icx + r:.0f},{ey - 10}" fill="none" stroke="{PINK}" stroke-width="2.4" stroke-dasharray="3 9" stroke-linecap="round" opacity="{0.9 - k * 0.25:.2f}"/>')
    text(icx + 150, ey - 96, "interferões", 15, 800, PINK)
    text(ex + 2.5 * cw, ey + 182, "escudo antiviral", 14, 700, VIOLET, "middle")
    text(ex + 6 * cw, ey + 182, "escudo antiviral", 14, 700, VIOLET, "middle")
    text(icx, ey + 182, "infetada", 14, 700, RED, "middle")
    # vaso sanguíneo com reforços
    vy = 724
    a(f'<rect x="60" y="{vy}" width="1070" height="62" rx="31" fill="{RED}" fill-opacity="0.08" stroke="{RED}" stroke-opacity="0.35" stroke-width="2"/>')
    for k in range(7):
        a(f'<ellipse cx="{120 + k * 140}" cy="{vy + 31}" rx="15" ry="9" fill="{RED}" fill-opacity="0.35"/>')
    soldier("neutrofilo", 566, vy + 32, 21, look=1)
    soldier("macrofago", 650, vy + 32, 22, look=1)
    arrow(700, vy - 4, 880, ey + 158, ORANGE, 2.5)
    text(1110, vy + 38, "vaso sanguíneo", 14, 700, RED, "end", "italic")
    # números
    for (k, x, y) in ((1, 200, 236), (2, icx + 70, ey + 30), (3, icx - 60, ey - 100), (4, 506, vy + 31)):
        badge(x, y, k, INK, 16, 17)
    # passos
    y = 178
    for i, (t, d) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, PINK if i == 2 else (RED if i < 2 else ORANGE), 15.5)
    card(1180, 650, 700, 160, RED)
    text(1210, 688, "Porque ainda não sentimos nada?", 18, 800, RED)
    para(1210, 718, "Há poucos vírus e poucas tropas no terreno. O barulho da batalha, que é o que provoca a maioria dos sintomas, ainda mal começou.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("ok", "Nas primeiras horas, nada", 0),
        ("garganta", "Garganta a arranhar", 1),
        ("espirro", "Primeiros espirros", 1),
        ("cabeca", "Ligeira dor de cabeça", 1),
        ("cansaco", "Sensação de estar a chocar algo", 1),
    ], PINK, note="Já pode contagiar: na gripe, a libertação de vírus começa cerca de um dia antes dos sintomas.")
    footer(4, "Fontes: Iwasaki e Pillai 2014; Killingley et al. 2022; Carrat et al. 2008; Eccles 2005")
    end(path)
