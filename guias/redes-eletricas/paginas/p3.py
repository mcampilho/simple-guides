"""Parte 3: corrente contínua e alternada."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def wave(x, y, w, amp, color, cycles=2, phase=0.0, sw=3.5):
    pts = [f"{x+i/160*w:.1f},{y-amp*math.sin(2*math.pi*(cycles*i/160+phase)):.1f}" for i in range(161)]
    a(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')


def axes(x, y, w, h_up, h_down, label_t="tempo"):
    a(f'<path d="M{x} {y-h_up} V{y+h_down}" stroke="#94a3b8" stroke-width="2"/>')
    a(f'<path d="M{x} {y} H{x+w}" stroke="#94a3b8" stroke-width="2" marker-end="url(#ah-94a3b8)"/>')
    text(x + w, y + 22, label_t, 12.5, 600, MUTED, "end")


def conv_row(x, y, w, left, lcol, mid, midcol, right, rcol, art_l, art_r):
    """Fonte -> conversor -> destino, com a natureza da corrente em cada ligação."""
    bx = [x + 10, x + w / 2 - 70, x + w - 130]
    for b in bx:
        rect(b, y, 120, 96, "#f8fafc", LINE, 2, 12)
    art_l(bx[0] + 60, y + 52)
    clabel(bx[1] + 60, y, 96, mid, 100, 17, midcol, 800)
    art_r(bx[2] + 60, y + 52)
    for xa, xb, c, lab in ((bx[0] + 120, bx[1], lcol, left), (bx[1] + 120, bx[2], rcol, right)):
        arrow(xa + 6, y + 48, xb - 6, y + 48, c, 3)
        text((xa + xb) / 2, y + 36, lab, 15, 800, c, "middle")


def build(path):
    begin()
    header(3, "Corrente contínua e alternada", "Os geradores dão corrente alternada; as pilhas e os painéis solares dão contínua", ACC)
    # --- painel principal: duas ondas
    card(40, 160, 1130, 370, ACC)
    # contínua
    text(78, 202, "Contínua (CC ou DC)", 20, 800, DCC)
    text(78, 226, "a tensão mantém-se, sempre no mesmo sentido", 14.5, 500, MUTED)
    axes(90, 400, 450, 150, 20)
    a(f'<path d="M90 300 H530" stroke="{DCC}" stroke-width="4"/>')
    text(540, 296, "12 V", 15, 800, DCC)
    battery(150, 262, 0.9, DCC)
    text(90, 440, "pilhas, baterias, painéis solares, carregadores", 13.5, 600, MUTED)
    # alternada
    text(620, 202, "Alternada (CA ou AC)", 20, 800, ACC)
    text(620, 226, "a tensão sobe, desce e inverte-se, sem parar", 14.5, 500, MUTED)
    axes(630, 340, 470, 120, 100)
    wave(630, 340, 420, 92, ACC, 2)
    a(f'<path d="M630 248 H1090 M630 432 H1090" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5 5"/>')
    text(1100, 253, "+325 V", 13, 800, ACC)
    text(1100, 437, "−325 V", 13, 800, ACC)
    a(f'<path d="M630 456 V466 H850 V456" fill="none" stroke="{INK}" stroke-width="2"/>')
    text(740, 487, "1 ciclo = 20 ms", 14, 800, INK, "middle")
    text(1100, 487, "50 ciclos por segundo = 50 Hz", 14, 800, ACC, "end")
    generator_symbol(1130, 202, 17, ACC)
    text(78, 518, "Na analogia da água: a contínua é um rio; a alternada é a água a ir e vir num tubo.", 13.5, 600, shade(WATER, .2))
    # --- porquê alternada
    card(1190, 160, 690, 370, ACC)
    text(1218, 198, "Porque é que a rede é alternada?", 18.5, 800, ACC)
    y = 224
    y = step(1, 1218, y, 640, "O gerador já a produz", "Um rotor a girar dá, por natureza, uma onda que sobe e desce. Não é preciso nada para a converter.", ACC)
    y = step(2, 1218, y, 640, "O transformador só funciona com corrente que varia", "Permite subir e baixar a tensão sem peças em movimento e com mais de 99 % de rendimento (página 6).", ACC)
    step(3, 1218, y, 640, "É mais fácil de interromper", "A corrente passa por zero 100 vezes por segundo, o que ajuda os disjuntores a cortar o arco elétrico.", ACC)
    # --- linha de baixo
    y0, h0, w0 = 550, 480, 600
    # trifásico
    x = 40
    card(x, y0, w0, h0, TEAL)
    text(x + 28, y0 + 38, "Trifásico: três ondas desfasadas", 18.5, 800, TEAL)
    axes(x + 40, y0 + 180, 520, 85, 85)
    for k, c in enumerate((RED, AMBER, BLUE)):
        wave(x + 40, y0 + 180, 460, 70, c, 2, -k / 3, 3)
    para(x + 28, y0 + 316, "A rede usa três fios (fases) com ondas desfasadas um terço de volta. A potência chega sem pulsar e os motores arrancam melhor.", w0 - 56, 14.5, 400, INK, 1.42)
    rect(x + 28, y0 + 392, w0 - 56, 62, tint(TEAL, .9), None, 0, 10)
    text(x + 44, y0 + 418, "Em casa: 1 fase = 230 V", 15, 800, shade(TEAL, .2))
    text(x + 44, y0 + 442, "Entre duas fases: 400 V (trifásico)", 15, 800, shade(TEAL, .2))
    # conversões
    x = 660
    card(x, y0, w0, h0, AMBER)
    text(x + 28, y0 + 38, "Passar de uma para a outra", 18.5, 800, AMBER)

    def art_sol(cx, cy):
        solar_array(cx, cy + 18, 84, 32, rows=1, cols=2)

    def art_casa(cx, cy):
        dwelling(cx, cy + 30, 66, 54, "#b45309")

    def art_tomada(cx, cy):
        smartplug(cx, cy, INK, 0.9)

    def art_tel(cx, cy):
        phone(cx, cy, INK, 0.9)
    conv_row(x + 24, y0 + 72, w0 - 48, "CC", DCC, "Inversor", ACC, "CA", ACC, art_sol, art_casa)
    conv_row(x + 24, y0 + 214, w0 - 48, "CA", ACC, "Retificador", DCC, "CC", DCC, art_tomada, art_tel)
    para(x + 28, y0 + 350, "O inversor de um painel solar transforma CC em CA. O carregador do telemóvel faz o contrário: retifica a CA da tomada e baixa a tensão.", w0 - 56, 14.5, 400, INK, 1.42)
    # história e HVDC
    x = 1280
    card(x, y0, w0, h0, MAT)
    text(x + 28, y0 + 38, "A guerra das correntes", 18.5, 800, MAT)
    yy = y0 + 64
    for yr, t in (("1882", "Edison liga a primeira rede em corrente contínua, em Nova Iorque."),
                  ("1888", "Tesla e Westinghouse apostam na alternada e nos transformadores."),
                  ("1895", "Niagara escolhe a alternada: ganhou, por poder subir a tensão.")):
        wy = pill(x + 70, yy + 12, yr, MAT, "#fff", 14, 800, 12)
        yy = para(x + 128, yy + 18, t, w0 - 156, 14.5, 400, INK, 1.4) + 14
    rect(x + 28, y0 + 270, w0 - 56, 150, tint(MAT, .92), None, 0, 12)
    text(x + 44, y0 + 300, "A contínua voltou em alta tensão (HVDC)", 15.5, 800, shade(MAT, .2))
    para(x + 44, y0 + 326, "Em cabos submarinos e linhas de milhares de km, a contínua perde menos. Também liga redes que têm frequências diferentes. Exige conversores nas pontas, caros.", w0 - 88, 14, 400, INK, 1.4)
    footer(3, "O valor de 230 V é o valor eficaz (equivalente em CC); a onda atinge cerca de 325 V no pico.")
    end(path)
