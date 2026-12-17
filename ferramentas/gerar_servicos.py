"""
Desenhos de capa das páginas de serviço (um por serviço), usados também no carrossel da home.
Todos são ilustrações originais, com valores de exemplo, em prancha de 1400 x 700:
  - à esquerda (x < 1040) o desenho;  - à direita (x >= 1070) quadro de dados e carimbo.

Este arquivo só define os desenhos. Quem os coloca nas páginas é o gerar_paginas.py.
"""
import math
from desenho import Desenho, n

QX, QW = 1070, 300          # posição e largura da coluna da direita


# ----------------------------------------------------------------------------- partes comuns
def quadro(d, titulo, linhas, destaque=None, y=34):
    """Quadro de dados: título, pares (rótulo, valor) e uma linha final em destaque."""
    alt = 30 + 22 * len(linhas) + 12 + (34 if destaque else 0)
    d.ret(QX, y, QW, alt, "fino", d.frente, 'fill="none"'); d.linha(QX, y + 30, QX + QW, y + 30, "fino", d.frente)
    d.texto(QX + 14, y + 21, titulo)
    for k, (a, b) in enumerate(linhas):
        d.texto(QX + 14, y + 52 + 22 * k, a, "t p"); d.texto(QX + QW - 14, y + 52 + 22 * k, b, "t", "end")
    if destaque:
        d.linha(QX, y + alt - 34, QX + QW, y + alt - 34, "fino", d.frente)
        d.texto(QX + 14, y + alt - 12, destaque[0]); d.texto(QX + QW - 14, y + alt - 12, destaque[1], "t c", "end")
    return y + alt


def legenda(d, itens, y, passo=23):
    """Lista numerada que explica os balões do desenho."""
    for k, t in enumerate(itens):
        d.texto(QX, y + passo * k, str(k + 1)); d.texto(QX + 20, y + passo * k, t, "t p")


def carimbo(d, titulo, sub, y=590):
    """Carimbo no canto inferior direito, igual ao dos outros desenhos."""
    d.ret(QX, y, QW, 76, "fino", d.frente, 'fill="none"'); d.linha(QX, y + 32, QX + QW, y + 32, "fino", d.frente)
    d.linha(QX + 136, y + 32, QX + 136, y + 76, "fino", d.frente)
    d.texto(QX + 14, y + 22, titulo)
    d.texto(QX + 14, y + 50, sub[0], "t p"); d.texto(QX + 14, y + 67, sub[1], "t p")
    d.texto(QX + 148, y + 50, "ILUSTRAÇÃO", "t p"); d.texto(QX + 148, y + 67, "VALORES DE EXEMPLO", "t p")


def parafusos(d, pontos, r=3):
    for x, y in pontos:
        d.circ(x, y, r, "fino"); d.linha(x - r + 1, y, x + r - 1, y, "fino")


def volante(d, x, y, r):
    """Volante manual com três raios."""
    d.circ(x, y, r, "corpo"); d.circ(x, y, r - 4, "fino"); d.circ(x, y, r * .28, "fino")
    for a in (90, 210, 330):
        a = math.radians(a); d.linha(x + r * .28 * math.cos(a), y + r * .28 * math.sin(a), x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a), "fino")


# ============================================================================= 1. ADEQUAÇÃO NR-12: serra circular de bancada
def serra():
    d = Desenho(1400, 700)
    P = 600                                                            # piso
    # --- gabinete
    d.ret(150, 350, 470, 226, "corpo grosso"); d.ret(162, 576, 40, P - 576, "corpo"); d.ret(568, 576, 40, P - 576, "corpo")
    for x in (182, 588): d.linha(x - 28, P - 4, x + 28, P - 4)
    # --- motor e correia vistos pela porta de inspeção
    d.ret(190, 386, 236, 160, "fino", r=4)
    d.ret(206, 470, 78, 56, "corpo", r=6)
    for k in range(6): d.linha(214 + 12 * k, 474, 214 + 12 * k, 522, "fino")
    d.ret(222, 526, 46, 8, "fino")
    d.circ(318, 498, 17, "corpo"); d.circ(318, 498, 5); d.circ(370, 412, 13, "corpo"); d.circ(370, 412, 4)
    d.caminho("M303 490 L359 405 M333 507 L381 419", "fino")
    for x, y in ((190, 386), (426, 386), (190, 546), (426, 546)): d.circ(x, y, 4, "corpo fino")
    d.caminho("M432 452 h12 v28 h-12", "azul"); d.ret(440, 446, 16, 40, "corpo azul")       # chave de intertravamento
    # --- inclinação e altura do disco
    volante(d, 520, 510, 32); d.ret(548, 378, 52, 12, "fino", r=6); d.ret(548, 398, 52, 12, "fino", r=6)
    # --- disco (parte de cima e parte abaixo da mesa)
    cx, cy, r = 370, 346, 84
    dentes = []
    for k in range(72):
        a = math.radians(5 * k); rr = r if k % 2 else r - 7
        dentes.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.defs.append('<clipPath id="disco-acima"><rect x="250" y="230" width="260" height="98"/></clipPath>')
    d.bruto('<g clip-path="url(#disco-acima)"><path class="corpo" d="M%sZ"/><circle class="fino" cx="%d" cy="%d" r="46"/></g>' % (" L".join("%s %s" % (n(x), n(y)) for x, y in dentes), cx, cy))
    # --- mesa
    d.ret(110, 328, 560, 22, "corpo grosso"); d.linha(110, 336, 670, 336, "fino")
    d.ret(64, 331, 46, 14, "corpo"); d.ret(670, 331, 118, 14, "corpo"); d.linha(760, 345, 620, 440)  # mesa de saída e mão-francesa
    d.caminho("M112 340 h-40", "fino")
    # --- peça de madeira
    d.poli([(80, 306), (300, 306), (300, 328), (80, 328)], "corpo"); d.caminho("M90 313 q60 -6 120 2 t84 -1 M90 321 q70 5 140 -1 t60 2", "fino")
    # --- cutelo divisor e coifa
    d.caminho("M446 328 Q462 282 442 236 L454 232 Q478 282 462 328 Z", "corpo azul")
    d.caminho("M276 300 Q282 236 352 232 H470 V262 H452 L448 300 Z", "corpo azul"); d.linha(290, 290, 448, 290, "fino")
    d.circ(448, 244, 4, "azul"); d.ret(384, 206, 46, 28, "corpo azul"); d.caminho("M384 206 Q382 130 452 126 H700 M430 206 Q430 166 462 164 H700", "azul")
    for k in range(9): d.linha(478 + 24 * k, 126, 478 + 24 * k, 164, "fino")
    d.frente.append('<path class="fluxo" stroke="#245BDB" stroke-width="2" stroke-opacity=".6" d="M407 226 Q404 146 470 145 H694"/>')
    # --- empurrador
    d.caminho("M112 306 V290 H150 L176 262 q12 -12 22 -2 l-4 12 L170 306 Z", "corpo azul")
    # --- painel: emergência, liga/desliga, rearme
    d.ret(690, 380, 92, 150, "corpo azul"); d.ret(728, 530, 16, P - 530, "corpo"); d.linha(700, P - 4, 772, P - 4)
    d.circ(736, 418, 20); d.circ(736, 418, 13, "azul"); d.circ(714, 464, 8); d.circ(736, 464, 8); d.circ(758, 464, 8, "azul"); d.ret(708, 488, 56, 26, "fino")
    d.linha(40, P, 830, P, "grosso")
    # --- vista superior (zona do operador)
    X, Y = 862, 250
    d.texto(X, Y - 30, "PLANTA"); d.texto(X + 62, Y - 30, "sem escala", "t p")
    d.ret(X, Y, 160, 190, "corpo"); d.linha(X + 80, Y + 52, X + 80, Y + 136, "grosso"); d.ret(X + 70, Y + 40, 20, 104, "azul", r=8)
    d.ret(X + 112, Y - 8, 12, 206, "corpo"); d.ret(X + 14, Y - 44 + 44 - 12, 132, 12, "fino")
    d.caminho("M%d %d a52 52 0 0 0 104 0" % (X + 8, Y + 214), "cota"); d.texto(X + 60, Y + 292, "posição do operador", "t p", "middle")
    d.ret(X + 42, Y + 224, 36, 20, "fino", r=10); d.circ(X + 60, Y + 234, 8, "corpo fino")
    d.frente.append('<path class="fluxo" stroke="#245BDB" stroke-width="2" d="M%d %d V%d"/>' % (X + 62, Y + 210, Y + 10))
    # --- cotas e balões
    d.cota(64, 636, 788, 636, "2.400"); d.cota(30, 600, 30, 328, "900", ext=0)
    for k, (x, y, ax, ay) in enumerate(((300, 190, 320, 246), (520, 268, 464, 282), (140, 232, 172, 276), (500, 420, 456, 466), (820, 370, 752, 414), (610, 96, 590, 126))):
        d.balao(x, y, k + 1, ax, ay)
    quadro(d, "APRECIAÇÃO DE RISCOS", (("Corte no disco, antes", "ALTO"), ("Corte no disco, depois", "BAIXO"), ("Retrocesso da peça, antes", "ALTO"), ("Retrocesso, depois", "BAIXO")), ("Risco residual", "ACEITÁVEL"))
    d.texto(QX, 246, "DISPOSITIVOS")
    legenda(d, ("Coifa regulável sobre o disco", "Cutelo divisor contra retrocesso", "Empurrador para peças curtas", "Porta com intertravamento", "Emergência e rearme manual", "Exaustão de pó na coifa"), 274)
    carimbo(d, "ADEQUAÇÃO NR-12 · SERRA", ("ELEV. E PLANTA", "COTAS EM MM"))
    return d.svg("", oculto=True)


# ============================================================================= 2. PROJETO DE MÁQUINAS: mesa elevatória tipo tesoura
def mesa():
    d = Desenho(1400, 700)
    P, L, TOPO, BASE = 600, 560, 222, 552                              # piso, braço, articulações de cima e de baixo
    xe, larg = 170, math.sqrt(560 ** 2 - (552 - 222) ** 2)             # pino fixo e abertura horizontal dos braços
    xd = xe + larg
    # plataforma abaixada (posição recolhida, tracejada)
    d.bruto('<path class="fino" stroke-dasharray="10 7" fill="none" d="M120 470 H700 V500 H120 Z"/>', d.fundo)
    # base
    d.ret(120, 566, 580, 34, "corpo grosso"); d.linha(120, 576, 700, 576, "fino")
    for x in (150, 670): d.ret(x - 22, 594, 44, 6, "fino")
    d.ret(xd - 70, 560, 130, 6, "fino")                                # pista do rolete
    # braços: o de trás primeiro
    d.barra(xe, TOPO, xd, BASE, 34); d.barra(xe, TOPO, xd, BASE, 22, "fino")
    d.barra(xe, BASE, xd, TOPO, 34, "corpo grosso"); d.barra(xe, BASE, xd, TOPO, 22, "fino")
    mx, my = (xe + xd) / 2, (BASE + TOPO) / 2
    # cilindro hidráulico: da base até o braço
    ax, ay, bx, by = 300, 548, mx + 92, my - 68
    u = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / u, (by - ay) / u
    d.barra(ax + ux * 150, ay + uy * 150, bx, by, 12, "corpo azul"); d.barra(ax, ay, ax + ux * 158, ay + uy * 158, 30, "corpo azul")
    for t in (16, 144): d.linha(ax + ux * t - uy * 15, ay + uy * t + ux * 15, ax + ux * t + uy * 15, ay + uy * t - ux * 15, "azul")
    for x, y in ((ax, ay), (bx, by)): d.circ(x, y, 11, "corpo azul"); d.circ(x, y, 4, "azul")
    d.ret(284, 552, 32, 14, "corpo")
    # pinos, rolete e olhais
    for x, y in ((xe, BASE), (xe, TOPO), (mx, my)):
        d.circ(x, y, 15, "corpo"); d.circ(x, y, 7)
    for x, y in ((xd, BASE), (xd, TOPO)):
        d.circ(x, y, 14, "corpo"); d.circ(x, y, 9, "fino"); d.circ(x, y, 3)
    # plataforma
    d.ret(120, 180, 580, 28, "corpo grosso"); d.linha(120, 188, 700, 188, "fino"); d.ret(140, 208, 60, 28, "fino"); d.ret(xd - 70, 208, 130, 6, "fino")
    d.caminho("M120 180 v-6 h580 v6", "fino")
    for k in range(28): d.linha(130 + 20 * k, 177, 138 + 20 * k, 177, "fino")
    # sanfona de segurança na borda e carga
    d.caminho("M112 208 h596 v8 h-596 z", "corpo azul")
    d.ret(270, 78, 280, 96, "corpo"); d.ret(270, 70, 280, 12, "fino"); d.caminho("M270 174 L550 78 M270 78 L550 174", "fino"); d.ret(384, 112, 52, 30, "corpo fino")
    # unidade hidráulica
    d.ret(600, 520, 70, 46, "corpo"); d.ret(612, 490, 44, 30, "corpo", r=4); d.caminho("M600 540 Q520 572 420 560 T316 540", "azul")
    for k in range(4): d.linha(618 + 10 * k, 494, 618 + 10 * k, 516, "fino")
    d.linha(60, P, 1030, P, "grosso")
    # --- vista lateral
    X = 800
    d.ret(X, 180, 190, 28, "corpo grosso"); d.ret(X - 8, 208, 206, 8, "corpo azul"); d.ret(X, 566, 190, 34, "corpo grosso")
    for k, x in enumerate((X + 14, X + 34, X + 140, X + 160)):
        d.ret(x, 222 - 6, 16, BASE + 14 - 216, "corpo")
    for y in (TOPO + 12, my, BASE - 4):
        d.ret(X + 6, y - 7, 178, 14, "corpo"); d.linha(X - 4, y, X + 194, y, "fino")
    d.ret(X + 80, 330, 30, 190, "corpo azul"); d.ret(X + 89, 250, 12, 80, "corpo azul")
    d.texto(X + 95, 150, "VISTA LATERAL", "t", "middle")
    # cotas e balões
    d.cota(120, 640, 700, 640, "1.600"); d.cota(X, 640, X + 190, 640, "520"); d.cota(60, P, 60, 180, "1.160"); d.cota(744, P, 744, 470, "360")
    for k, (x, y, ax, ay) in enumerate(((210, 130, 190, 186), (206, 330, 246, 278), (470, 480, 396, 466), (396, 290, mx, my - 8), (690, 300, 630, 232), (570, 470, 618, 502))):
        d.balao(x, y, k + 1, ax, ay)
    quadro(d, "MESA ELEVATÓRIA", (("Capacidade", "1.500 kg"), ("Curso", "800 mm"), ("Pressão de trabalho", "160 bar"), ("Massa do conjunto", "412 kg")), ("Fator de segurança", "≥ 2,0"))
    d.texto(QX, 246, "LISTA DE MATERIAIS")
    legenda(d, ("Plataforma em chapa de 6,3 mm", "Braço em perfil de 100 × 50", "Cilindro hidráulico Ø 80", "Pino central em aço SAE 1045", "Rolete com bucha de bronze", "Unidade hidráulica de 2,2 kW"), 274)
    carimbo(d, "PROJETO DE MÁQUINA", ("CONJUNTO", "COTAS EM MM"))
    return d.svg("", oculto=True)


# ============================================================================= 3. LAUDO DE MÁQUINAS: torno mecânico
def torno():
    d = Desenho(1400, 700)
    P = 600
    d.ret(336, 120, 560, 220, "corpo fino"); d.linha(336, 130, 896, 130, "fino")      # anteparo traseiro (atrás de tudo)
    # --- pés e bandeja
    d.caminho("M90 372 H330 V584 H90 Z", "corpo grosso"); d.caminho("M780 400 H960 V584 H780 Z", "corpo grosso")
    d.ret(80, 584, 260, 16, "corpo"); d.ret(770, 584, 200, 16, "corpo")
    d.ret(112, 420, 190, 136, "fino", r=4); d.circ(290, 488, 4, "fino"); d.ret(800, 430, 140, 126, "fino", r=4); d.circ(930, 493, 4, "fino")
    for k in range(6): d.linha(140, 440 + 12 * k, 220, 440 + 12 * k, "fino")
    d.caminho("M330 452 H780 L760 478 H350 Z", "corpo"); d.linha(330, 460, 780, 460, "fino")
    # --- barramento
    d.ret(310, 340, 690, 62, "corpo grosso"); d.linha(310, 352, 1000, 352, "fino"); d.linha(310, 388, 1000, 388, "fino")
    for k in range(7): d.ret(352 + 92 * k, 360, 54, 20, "fino", r=8)
    # --- cabeçote fixo
    d.caminho("M90 372 V160 Q90 148 102 148 H318 Q330 148 330 160 V372 Z", "corpo grosso"); d.linha(90, 180, 330, 180, "fino")
    d.ret(112, 196, 116, 54, "fino")
    for k in range(4): d.linha(112, 206 + 11 * k, 228, 206 + 11 * k, "fino")
    for x, y in ((130, 290), (180, 290), (230, 290)): d.circ(x, y, 16, "corpo"); d.linha(x, y, x + 10, y - 22, "grosso"); d.circ(x, y, 5, "fino")
    d.circ(286, 214, 11); d.circ(286, 214, 6, "azul"); d.ret(112, 322, 90, 34, "fino"); d.circ(130, 339, 7, "fino"); d.circ(156, 339, 7, "fino")
    # --- placa de castanhas e peça
    EX = 262
    d.ret(330, EX - 22, 18, 44, "corpo"); d.ret(348, EX - 66, 42, 132, "corpo grosso", r=4); d.linha(360, EX - 66, 360, EX + 66, "fino")
    for y in (EX - 46, EX + 26): d.caminho("M390 %d h26 v7 h-10 v6 h-8 v7 h-8 z" % y, "corpo")
    d.ret(390, EX - 24, 200, 48, "corpo"); d.ret(590, EX - 17, 130, 34, "corpo"); d.linha(590, EX - 24, 590, EX + 24)
    d.poli([(720, EX - 17), (728, EX - 10), (728, EX + 10), (720, EX + 17)], "corpo")
    d.bruto('<path class="fino" stroke-dasharray="18 5 4 5" fill="none" d="M300 %d H900"/>' % EX, d.frente)
    # --- proteção móvel da placa (dispositivo a verificar)
    d.caminho("M338 %d Q338 %d 376 %d H440 V%d H420" % (EX - 10, EX - 90, EX - 90, EX - 40), "azul")
    # --- carro, avental e porta-ferramenta
    d.ret(520, 322, 150, 24, "corpo grosso"); d.ret(534, 346, 122, 84, "corpo"); d.ret(556, 300, 78, 22, "corpo"); d.ret(572, 282, 46, 18, "corpo")
    d.poli([(586, EX + 34), (586, EX + 24), (594, EX + 20), (640, EX + 20), (640, EX + 34)], "corpo")
    volante(d, 566, 392, 22); d.circ(620, 380, 8, "corpo"); d.linha(620, 380, 636, 408, "grosso"); d.circ(637, 410, 4, "corpo")
    d.circ(650, 312, 10, "corpo fino"); d.linha(634, 311, 642, 311, "fino")
    # --- fuso e vara
    for y, e in ((414, 8), (430, 6)): d.ret(330, y, 204, e, "fino"); d.ret(656, y, 310, e, "fino")
    for k in range(38): d.linha(662 + 8 * k, 422, 667 + 8 * k, 414, "fino")
    d.ret(956, 404, 34, 40, "corpo")
    # --- cabeçote móvel
    d.caminho("M800 340 V318 H812 V236 Q812 224 824 224 H900 Q914 224 914 238 V318 H926 V340 Z", "corpo grosso")
    d.ret(760, EX - 13, 52, 26, "corpo"); d.poli([(760, EX - 12), (728, EX), (760, EX + 12)], "corpo"); d.ret(914, EX - 8, 22, 16, "corpo"); volante(d, 952, EX, 28)
    d.linha(850, 224, 838, 196, "grosso"); d.circ(837, 192, 5, "corpo")
    # --- luminária
    d.caminho("M470 120 L470 92 L520 70", ""); d.poli([(508, 58), (540, 72), (534, 92), (500, 78)], "corpo")
    # --- pedal de freio
    d.ret(340, 556, 430, 12, "corpo azul"); d.linha(40, P, 1030, P, "grosso")
    # --- cotas e balões
    d.cota(390, 640, 728, 640, "peça 1.050"); d.cota(44, P, 44, EX, "1.050")
    for k, (x, y, ax, ay) in enumerate(((430, 144, 408, EX - 90), (236, 110, 286, 203), (700, 540, 660, 562), (700, 176, 670, EX - 17), (1000, 320, 975, 350), (740, 384, 710, 416), (60, 130, 112, 210))):
        d.balao(x, y, k + 1, ax, ay)
    quadro(d, "FICHA DE INSPEÇÃO", (("1  Proteção da placa", "NC"), ("2  Parada de emergência", "C"), ("3  Pedal de freio", "C"), ("4  Alinhamento do eixo", "C"), ("5  Desgaste do barramento", "C"), ("6  Proteção de fuso e vara", "NC"), ("7  Aterramento e painel", "C")), ("Conclusão", "COM RESTRIÇÕES"))
    d.texto(QX, 312, "C conforme · NC não conforme", "t p")
    d.texto(QX, 350, "O QUE O LAUDO REGISTRA")
    for k, t in enumerate(("Identificação e estado da máquina", "Medições e ensaios realizados", "Fotos de cada ponto verificado", "Item da norma para cada desvio", "Correção recomendada e prioridade")):
        d.texto(QX, 378 + 23 * k, t, "t p")
    carimbo(d, "LAUDO · TORNO MECÂNICO", ("VISTA FRONTAL", "COTAS EM MM"))
    return d.svg("", oculto=True)


# ============================================================================= 4. LAUDO DE EQUIPAMENTOS: ponte rolante
def ponte():
    d = Desenho(1400, 700)
    P = 610
    # --- pilares do galpão com consolos e viga de rolamento
    for lado, x in ((1, 70), (-1, 930)):
        d.ret(x, 60, 46, P - 60, "corpo"); d.linha(x + 10, 60, x + 10, P, "fino"); d.linha(x + 36, 60, x + 36, P, "fino"); d.ret(x - 12, P - 10, 70, 10, "corpo")
        b = x + 46 if lado > 0 else x
        d.poli([(b, 262), (b + lado * 56, 262), (b + lado * 56, 278), (b, 318)], "corpo")
        c = b + lado * 34
        d.ret(c - 20, 254, 40, 8, "corpo"); d.ret(c - 4, 206, 8, 48, "corpo"); d.ret(c - 20, 198, 40, 8, "corpo"); d.ret(c - 7, 184, 14, 14, "corpo"); d.ret(c - 10, 182, 20, 5, "corpo")
        # cabeceira com roda
        d.ret(c - 30, 118, 60, 52, "corpo grosso"); d.circ(c, 162, 19, "corpo"); d.circ(c, 162, 6); d.ret(c - 30, 108, 60, 10, "corpo")
        d.ret(c - lado * 30 - 8, 140, 16, 14, "corpo fino")           # para-choque
    # tesoura do telhado, em traço leve
    d.caminho("M93 60 L523 14 L953 60 M93 60 H953", "fino")
    for k in range(1, 10):
        x = 93 + 86 * k; y = 60 - 46 * (1 - abs(x - 523) / 430); d.linha(x, 60, x, y, "fino")
    # --- viga principal (caixão) com alma recortada nas pontas
    d.caminho("M180 112 H866 V150 L800 192 H246 L180 150 Z", "corpo grosso"); d.linha(186, 120, 860, 120, "fino"); d.linha(250, 184, 796, 184, "fino")
    for k in range(9): d.linha(270 + 63 * k, 120, 270 + 63 * k, 184, "fino")
    d.caminho("M180 112 V84 H866 V112 M180 98 H866", "fino")          # guarda-corpo
    for k in range(1, 11): d.linha(180 + 62.4 * k, 84, 180 + 62.4 * k, 112, "fino")
    d.texto(330, 158, "10 t")
    # --- carro e talha
    cx = 590
    d.ret(cx - 74, 78, 148, 20, "corpo grosso")
    for x in (cx - 50, cx + 50): d.circ(x, 104, 10, "corpo"); d.circ(x, 104, 3, "fino")
    d.ret(cx - 34, 44, 68, 34, "corpo", r=6)
    for k in range(10): d.linha(cx - 28 + 6.2 * k, 46, cx - 28 + 6.2 * k, 76, "fino")
    d.ret(cx + 34, 50, 36, 24, "corpo", r=4); d.ret(cx - 58, 52, 24, 22, "corpo")
    # cabos (passam na frente da viga) e moitão
    for dx in (-15, -9, 9, 15): d.linha(cx + dx, 98, cx + dx, 352, "fino")
    d.caminho("M%d 350 h44 l8 14 v40 l-12 18 h-36 l-12 -18 v-40 z" % (cx - 22), "corpo grosso"); d.circ(cx, 382, 15); d.circ(cx, 382, 5, "fino")
    # gancho
    d.ret(cx - 7, 422, 14, 18, "corpo"); d.caminho("M%d 440 V452 C%d 452 %d 478 %d 490 C%d 512 %d 512 %d 488 L%d 486 C%d 498 %d 500 %d 488 C%d 476 %d 466 %d 452 V440 Z" % (cx - 7, cx - 30, cx - 32, cx - 28, cx - 20, cx + 24, cx + 28, cx + 17, cx + 12, cx - 10, cx - 14, cx - 18, cx + 7, cx + 7), "corpo")
    d.linha(cx - 3, 458, cx + 22, 486, "azul")                        # trava de segurança
    # carga de ensaio
    d.caminho("M%d 500 L%d 530 M%d 500 L%d 530" % (cx - 4, cx - 70, cx + 4, cx + 70)); d.ret(cx - 90, 530, 180, 58, "corpo grosso"); d.ret(cx - 90, 548, 180, 10, "fino"); d.texto(cx, 575, "CARGA DE ENSAIO", "t", "middle")
    d.ret(cx - 70, 588, 24, 22, "fino"); d.ret(cx + 46, 588, 24, 22, "fino")
    # --- botoeira pendente
    d.linha(760, 192, 760, 430, "fino"); d.ret(746, 430, 28, 78, "corpo", r=6); d.circ(760, 446, 7, "azul")
    for k in range(3): d.circ(760, 464 + 14 * k, 4, "fino")
    # --- flecha medida (linha elástica ampliada)
    d.frente.append('<path class="cota" fill="none" stroke-dasharray="8 5" d="M160 226 Q523 262 886 226"/>'); d.texto(372, 268, "flecha medida: 12 mm", "t c", "middle")
    # --- detalhe do gancho
    X, Y = 300, 440
    d.circ(X, Y, 112, "corpo fino"); d.linha(X + 110, Y + 20, cx - 34, 470, "fino")
    d.caminho("M%d %d V%d C%d %d %d %d %d %d C%d %d %d %d %d %d L%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d V%d Z" % (
        X - 12, Y - 92, Y - 52, X - 58, Y - 44, X - 66, Y + 8, X - 56, Y + 34, X - 36, Y + 84, X + 50, Y + 82, X + 58, Y + 24, X + 34, Y + 20, X + 24, Y + 42, X - 16, Y + 46, X - 26, Y + 24, X - 36, Y - 4, X + 14, Y - 14, X + 14, Y - 52, Y - 92), "corpo grosso")
    d.cota(X - 4, Y - 14, X + 44, Y + 18, ""); d.texto(X + 46, Y - 12, "abertura", "t c"); d.texto(X, Y + 134, "DETALHE DO GANCHO", "t", "middle")
    d.linha(30, P, 1030, P, "grosso")
    # --- cotas e balões
    d.cota(150, 652, 896, 652, "vão 15,00 m")
    for k, (x, y, ax, ay) in enumerate(((690, 250, cx + 15, 280), (690, 384, cx + 30, 384), (440, 530, 352, 474), (820, 384, 774, 450), (836, 300, 896, 236), (430, 218, 460, 186))):
        d.balao(x, y, k + 1, ax, ay)
    quadro(d, "ENSAIO DE CARGA", (("Capacidade nominal", "10 t"), ("Vão", "15,00 m"), ("Flecha medida", "12 mm"), ("Limite adotado (L/750)", "20 mm")), ("Resultado", "APROVADO"))
    d.texto(QX, 246, "PONTOS DE INSPEÇÃO")
    legenda(d, ("Cabo de aço: fios rompidos e diâmetro", "Moitão e polias", "Gancho: abertura, trincas e trava", "Botoeira e parada de emergência", "Trilho, rodas e para-choques", "Viga, soldas e parafusos"), 274)
    carimbo(d, "LAUDO · PONTE ROLANTE", ("ELEVAÇÃO", "SEM ESCALA"))
    return d.svg("", oculto=True)


# ============================================================================= 5. SEGURANÇA DO TRABALHO: linha de vida e zona livre de queda
def linha_de_vida():
    d = Desenho(1400, 700)
    M = 72.0                                                           # 72 px = 1 m
    P, LAJE = 640, 640 - 6 * 72                                        # piso e laje a 6,00 m
    ANC = LAJE - 72                                                    # cabo a 1,00 m da laje (7,00 m do piso)
    BORDA = 650
    # --- edificação em corte
    d.ret(40, LAJE, BORDA - 40, 26, "corpo grosso"); d.ret(40, LAJE + 222, BORDA - 70, 20, "corpo")
    d.ret(BORDA - 40, LAJE + 26, 22, P - LAJE - 26, "corpo"); d.ret(300, LAJE + 26, 22, P - LAJE - 26, "corpo"); d.ret(56, LAJE + 26, 22, P - LAJE - 26, "corpo")
    d.ret(BORDA - 44, LAJE + 26, 30, 34, "corpo fino")
    for a, b in ((LAJE + 70, 130), (LAJE + 282, 130)):
        for x in (110, 354):
            d.ret(x, a, 160, b, "fino"); d.linha(x + 80, a, x + 80, a + b, "fino"); d.linha(x, a + b - 8, x + 160, a + b - 8, "fino")
    d.defs.append('<pattern id="concreto" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V14" stroke="#7F8A98" stroke-width=".9"/></pattern>')
    d.ret(40, LAJE, BORDA - 40, 26, camada=d.fundo, extra='fill="url(#concreto)"')
    # --- postes da linha de vida
    POSTES = (90, 350, 610)
    for x in POSTES:
        d.ret(x - 24, LAJE - 7, 48, 7, "corpo"); d.ret(x - 7, ANC - 4, 14, 72 - 3, "corpo azul")
        d.poli([(x - 7, LAJE - 7), (x - 20, LAJE - 7), (x - 7, LAJE - 30)], "corpo fino"); d.poli([(x + 7, LAJE - 7), (x + 20, LAJE - 7), (x + 7, LAJE - 30)], "corpo fino")
        for dx in (-17, 17): d.caminho("M%d %d v-5 M%d %d v24" % (x + dx, LAJE - 7, x + dx, LAJE), "fino")
        d.circ(x, ANC, 7, "corpo azul"); d.circ(x, ANC, 2.5, "azul")
    # cabo, absorvedor e esticador
    d.caminho("M97 %d Q220 %d 343 %d M357 %d Q480 %d 603 %d" % (ANC, ANC + 10, ANC, ANC, ANC + 10, ANC), "azul grosso")
    d.ret(112, ANC - 5, 46, 12, "corpo azul", r=3)
    for k in range(5): d.linha(119 + 8 * k, ANC - 4, 119 + 8 * k, ANC + 6, "azul")
    d.ret(546, ANC - 5, 40, 10, "corpo azul", r=5)

    # --- trabalhador esquemático: articulações ligadas por "cápsulas"
    def boneco(x, y, poses, cinto=True):
        """x, y = quadril; poses = deslocamentos (cabeça, ombro, joelhos, pés, cotovelos, mãos) em px."""
        cab, omb, jo, pe, co, ma = poses
        def membro(p, q, e): d.bruto('<path class="corpo" d="%s"/>' % capsula(p, q, e))
        for j, f in zip(jo, pe): membro((x, y), (x + j[0], y + j[1]), 17); membro((x + j[0], y + j[1]), (x + f[0], y + f[1]), 14); d.ret(x + f[0] - 6, y + f[1] - 1, 20, 9, "corpo", r=3)
        membro((x, y), (x + omb[0], y + omb[1]), 26)
        for c, m in zip(co, ma): membro((x + omb[0], y + omb[1] + 4), (x + c[0], y + c[1]), 11); membro((x + c[0], y + c[1]), (x + m[0], y + m[1]), 9)
        hx, hy = x + cab[0], y + cab[1]
        d.circ(hx, hy, 11, "corpo"); d.caminho("M%s %s a13 13 0 0 1 26 0 h5 v3 h-31 z" % (n(hx - 13), n(hy - 2)), "corpo azul")
        if cinto:
            d.linha(x + omb[0] - 9, y + omb[1], x + 8, y, "azul"); d.linha(x + omb[0] + 9, y + omb[1], x - 8, y, "azul"); d.linha(x - 12, y + 2, x + 12, y + 2, "azul")

    def capsula(p, q, e):
        a = math.atan2(q[1] - p[1], q[0] - p[0]); sx, sy, r = -math.sin(a) * e / 2, math.cos(a) * e / 2, n(e / 2)
        return "M%s %s L%s %s A%s %s 0 0 0 %s %s L%s %s A%s %s 0 0 0 %s %s Z" % (n(p[0] + sx), n(p[1] + sy), n(q[0] + sx), n(q[1] + sy), r, r, n(q[0] - sx), n(q[1] - sy), n(p[0] - sx), n(p[1] - sy), r, r, n(p[0] + sx), n(p[1] + sy))

    # em pé na laje, conectado ao cabo
    boneco(250, LAJE - 62, ((2, -58), (0, -40), ((-6, 28), (8, 28)), ((-8, 52), (8, 52)), ((18, -20), (-12, -18)), ((34, -34), (-4, 0))))
    d.caminho("M246 %d Q226 %d 232 %d" % (LAJE - 98, ANC - 34, ANC + 5), "azul"); d.circ(232, ANC + 6, 5, "azul")
    # suspenso depois da queda: pés a 5,00 m abaixo do ponto de ancoragem
    # ZLQ: 0,60 flecha + 1,30 talabarte + 1,20 absorvedor aberto + 1,50 do engate aos pés + 1,00 folga = 5,60 m
    Q0 = ANC; Q1 = Q0 + .6 * M; Q2 = Q1 + 1.3 * M; Q3 = Q2 + 1.2 * M; Q4 = Q3 + 1.5 * M; Q5 = Q4 + 1.0 * M
    XQ = 724
    d.caminho("M617 %d L%d %s" % (ANC, XQ, n(Q1)), "azul"); d.linha(XQ, Q1, XQ, Q2, "azul"); d.ret(XQ - 6, Q2, 12, 1.2 * M, "corpo azul")
    for k in range(13): d.linha(XQ - 6, Q2 + 3 + 6.3 * k, XQ + 6, Q2 + 6 + 6.3 * k, "azul")
    boneco(XQ + 2, Q3 + 44, ((16, -56), (0, -40), ((16, 26), (6, 30)), ((8, 56), (-6, 57)), ((20, -16), (-14, -14)), ((30, 6), (-18, 10))))
    d.linha(560, P, 1030, P, "grosso"); d.linha(30, P, 560, P, "grosso")
    # --- cotas da zona livre de queda
    CX = 830
    for y in (Q0, Q1, Q2, Q3, Q4, Q5): d.linha(XQ + 46, y, CX + 120, y, "fino")
    for a, b, v, t in ((Q0, Q1, "0,60", "flecha do cabo"), (Q1, Q2, "1,30", "talabarte"), (Q2, Q3, "1,20", "absorvedor aberto"), (Q3, Q4, "1,50", "engate até os pés"), (Q4, Q5, "1,00", "folga de segurança")):
        d.cota(CX, b, CX, a, v); d.texto(CX + 14, (a + b) / 2 + 4, t, "t p")
    d.cota(990, Q5, 990, Q0, "ZLQ = 5,60 m"); d.cota(BORDA + 24, P, BORDA + 24, LAJE, "6,00")
    for k, (x, y, ax, ay) in enumerate(((400, 70, 357, ANC - 4), (470, 80, 450, ANC + 5), (170, 76, 136, ANC - 5), (300, 88, 262, 130), (780, 210, XQ + 4, Q1 + 40))):
        d.balao(x, y, k + 1, ax, ay)
    quadro(d, "ZONA LIVRE DE QUEDA", (("Vão entre postes", "3,60 m"), ("Usuários simultâneos", "2"), ("Altura disponível", "7,00 m"), ("ZLQ necessária", "5,60 m")), ("Verificação", "ATENDE"))
    d.texto(QX, 246, "COMPONENTES")
    legenda(d, ("Poste metálico com chumbadores", "Cabo de aço da linha de vida", "Absorvedor de energia da linha", "Cinturão tipo paraquedista", "Talabarte com absorvedor"), 274)
    carimbo(d, "LINHA DE VIDA · CORTE", ("ANCORAGEM", "COTAS EM M"))
    return d.svg("", oculto=True)


# ============================================================================= 6. RESPONSABILIDADE TÉCNICA: elevador de cremalheira em obra
def cremalheira():
    d = Desenho(1400, 700)
    P, PE = 630, 112                                                   # piso e pé-direito
    LAJES = [P - PE * k for k in range(1, 6)]
    BX = 560                                                           # face do prédio
    # --- estrutura do prédio em construção
    for k, y in enumerate(LAJES):
        d.ret(BX, y, 440, 14, "corpo grosso")
    for x in (BX + 30, BX + 220, BX + 400):
        for k in range(5):
            topo = LAJES[k] + 14; base = P if k == 0 else LAJES[k - 1]
            d.ret(x, topo, 20, base - topo, "corpo")
        d.ret(x + 3, LAJES[4] - 34, 3, 34, "fino"); d.ret(x + 13, LAJES[4] - 34, 3, 34, "fino")   # arranque dos pilares
    # alvenaria em andamento e escoras
    for j in range(7):
        y = P - 12 * (j + 1)
        d.ret(BX + 50, y, 170, 12, "fino")
        for i in range(8): d.linha(BX + 50 + 22 * i + (11 if j % 2 else 0), y, BX + 50 + 22 * i + (11 if j % 2 else 0), y + 12, "fino")
    for x in range(BX + 262, BX + 396, 26): d.linha(x, LAJES[4] + 14, x, LAJES[3], "fino"); d.linha(x - 6, LAJES[3], x + 6, LAJES[3], "fino")
    # guarda-corpo provisório e cancelas de pavimento
    for k in range(5):
        y = LAJES[k]
        for h in (10, 24, 40): d.linha(BX + 60, y - h, BX + 430, y - h, "fino") if k == 4 else None
        d.ret(BX + 2, y - 60, 7, 60, "corpo azul"); d.ret(BX - 42, y, 42, 6, "corpo")             # cancela e passarela
        d.linha(BX - 38, y + 6, BX, y + 30, "fino")
    # --- torre (mastro) treliçada com cremalheira
    TX, TW, TOPO = 320, 44, 26
    d.ret(TX, TOPO, TW, P - 34 - TOPO, "corpo")
    for m in range(19):
        y = P - 34 - 30 * (m + 1)
        if y < TOPO: break
        d.linha(TX, y, TX + TW, y, "fino"); d.linha(TX, y + 30, TX + TW, y, "fino") if m % 2 else d.linha(TX + TW, y + 30, TX, y, "fino")
    d.linha(TX + TW + 7, TOPO, TX + TW + 7, P - 34)
    d.caminho("M%d %d" % (TX + TW, TOPO) + "".join("l7 2 v3 l-7 2 v2" for _ in range(60)), "fino")
    # ancoragens da torre ao prédio
    for y in (LAJES[1] + 7, LAJES[3] + 7):
        d.barra(TX + TW, y - 10, BX, y, 7, "corpo azul"); d.barra(TX + TW, y + 14, BX, y, 5, "corpo azul"); d.ret(BX - 6, y - 12, 8, 24, "corpo azul")
    # --- cabine
    CY = LAJES[2] - 98
    d.ret(TX + TW + 10, CY, 136, 104, "corpo grosso"); d.ret(TX + TW + 10, CY - 12, 136, 12, "corpo"); d.ret(TX + TW + 22, CY + 12, 52, 84, "fino"); d.ret(TX + TW + 82, CY + 12, 52, 84, "fino")
    for k in range(9): d.linha(TX + TW + 22, CY + 20 + 9 * k, TX + TW + 74, CY + 20 + 9 * k, "fino"); d.linha(TX + TW + 82, CY + 20 + 9 * k, TX + TW + 134, CY + 20 + 9 * k, "fino")
    d.ret(TX + TW + 16, CY - 62, 34, 50, "corpo", r=4); d.ret(TX + TW + 56, CY - 62, 34, 50, "corpo", r=4)   # motorredutores
    for x in (TX + TW + 16, TX + TW + 56):
        for k in range(5): d.linha(x + 5, CY - 56 + 9 * k, x + 29, CY - 56 + 9 * k, "fino")
    d.caminho("M%d %d v-34 h132 v34" % (TX + TW + 12, CY - 12), "fino")
    for y in (CY + 10, CY + 88): d.circ(TX + TW + 4, y, 6, "corpo"); d.circ(TX - 6, y, 6, "corpo"); d.linha(TX - 6, y - 10, TX + TW + 10, y - 10, "fino")
    d.ret(TX + TW + 96, CY - 44, 40, 32, "corpo azul", r=3); d.circ(TX + TW + 116, CY - 28, 9, "azul")        # freio de segurança
    d.frente.append('<path class="fluxo" stroke="#245BDB" stroke-width="2" d="M%d %d V%d"/>' % (TX - 26, P - 90, CY + 20)); d.seta(TX - 26, CY + 8, -90, 12)
    # --- base com cercado
    d.ret(TX - 70, P - 18, 290, 18, "corpo grosso"); d.ret(TX - 10, P - 34, TW + 20, 16, "corpo")
    d.ret(TX - 66, P - 94, 276, 76, "fino")
    for k in range(18): d.linha(TX - 66 + 15.3 * k, P - 94, TX - 66 + 15.3 * k, P - 18, "fino")
    for x in (TX + 60, TX + 110, TX + 160):                                                                     # molas do para-choque
        d.caminho("M%d %d l14 -5 l-14 -5 l14 -5 l-14 -5 l14 -5" % (x, P - 18), "")
    d.ret(TX - 140, P - 120, 50, 96, "corpo"); d.ret(TX - 132, P - 110, 34, 26, "fino"); d.circ(TX - 115, P - 66, 7, "azul"); d.ret(TX - 134, P - 24, 8, 24, "corpo"); d.ret(TX - 104, P - 24, 8, 24, "corpo")
    d.linha(40, P, 1030, P, "grosso")
    # --- cotas e balões
    d.cota(1020, LAJES[0], 1020, LAJES[1], "2,80"); d.cota(120, P, 120, TOPO, "torre 15,10 m")
    for k, (x, y, ax, ay) in enumerate(((230, 130, TX + 4, 160), (440, 120, TX + TW + 8, 150), (530, CY - 70, TX + TW + 130, CY - 36), (470, 350, 450, LAJES[1] + 2), (250, CY + 60, TX + TW + 20, CY + 60), (500, LAJES[0] - 40, BX + 2, LAJES[0] - 30), (214, 470, TX - 60, P - 88))):
        d.balao(x, y, k + 1, ax, ay)
    # --- calendário de inspeções mensais
    d.ret(QX, 34, QW, 150, "fino", d.frente, 'fill="none"'); d.linha(QX, 64, QX + QW, 64, "fino", d.frente); d.texto(QX + 14, 55, "INSPEÇÃO MENSAL"); d.texto(QX + QW - 14, 55, "livro do equipamento", "t p", "end")
    for k, m in enumerate("JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()):
        x, y = QX + 14 + 46 * (k % 6), 78 + 50 * (k // 6)
        d.ret(x, y, 40, 42, "fino", d.frente, 'fill="none"'); d.texto(x + 20, y + 14, m, "t p", "middle")
        if k < 9: d.caminho("M%d %d l5 6 l10 -12" % (x + 12, y + 28), "cota", d.frente, 'fill="none" stroke-width="2.5"')
    d.texto(QX, 222, "VERIFICADO A CADA VISITA")
    legenda(d, ("Torre, parafusos e prumo", "Cremalheira: desgaste e lubrificação", "Freio de segurança", "Ancoragens no prédio", "Cabine, portas e fins de curso", "Cancelas de pavimento", "Base, cercado e para-choques"), 250)
    carimbo(d, "RT · ELEVADOR DE OBRA", ("CREMALHEIRA", "ELEVAÇÃO"))
    return d.svg("", oculto=True)


# ============================================================================= 7. PPCI / PSCIP: planta de segurança contra incêndio
def incendio():
    d = Desenho(1400, 700)
    M = 30.0                                                           # 30 px = 1 m
    X0, Y0, X1, Y1 = 50, 70, 1010, 550                                 # edificação de 32 x 16 m
    # --- arquitetura em meio-tom
    for a in ((X0, Y0, X1, Y0), (X0, Y0, X0, Y1), (X0, Y1, 400, Y1), (460, Y1, X1, Y1), (X1, Y0, X1, 190), (X1, 250, X1, Y1),
              (710, Y0, 710, 150), (710, 205, 710, 290), (710, 290, 820, 290), (870, 290, X1, 290),         # escritório e depósito
              (710, 390, 710, Y1), (710, 390, 770, 390), (820, 390, 860, 390), (860, 390, 860, Y1), (910, 390, X1, 390), (860, 390, 870, 390)):
        d.linha(*a, "parede")
    for x in (X0, 290, 530, 710, X1):
        for y in (Y0, Y1): d.ret(x - 7, y - 7, 14, 14, "pilar")
    # gôndolas da loja e mobiliário
    for x in (120, 210, 300, 520, 610):
        d.ret(x, 140, 34, 190, "mob"); d.linha(x + 17, 140, x + 17, 330, "mob")
        for k in range(1, 5): d.linha(x, 140 + 38 * k, x + 34, 140 + 38 * k, "mob")
    for x in (110, 190, 270): d.ret(x, 450, 50, 24, "mob"); d.circ(x + 25, 490, 8, "mob")
    for x in (750, 840): d.ret(x, 100, 60, 30, "mob"); d.circ(x + 30, 144, 8, "mob")
    for x in (722, 816): d.ret(x, 410, 36, 92, "mob")
    # --- portas no sentido da saída
    d.caminho("M400 550 V580 M400 580 A30 30 0 0 0 430 550 M460 550 V580 M460 580 A30 30 0 0 1 430 550", "azul")
    d.caminho("M1010 190 H1040 M1040 190 A30 30 0 0 1 1010 220 M1010 250 H1040 M1040 250 A30 30 0 0 0 1010 220", "azul")
    d.caminho("M710 205 H660 M660 205 A52 52 0 0 1 710 150", "fino"); d.caminho("M820 290 V335 M820 335 A48 48 0 0 0 870 290", "fino")
    d.caminho("M770 390 V345 M770 345 A48 48 0 0 1 820 390", "fino"); d.caminho("M870 390 V350 M870 350 A40 40 0 0 1 910 390", "fino")
    # --- rotas de fuga: as distâncias da planta e do quadro saem destes pontos
    ROTAS = (((80, 100), (430, 100), (430, 540)), ((795, 496), (795, 340), (680, 340), (680, 540 - 120), (430, 420), (430, 540)), ((800, 220), (1000, 220)))
    dist = [sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(r, r[1:])) / M for r in ROTAS]
    for r in ROTAS:
        d.frente.append('<path class="fluxo" stroke="#245BDB" stroke-width="3" d="M%s"/>' % " L".join("%d %d" % p for p in r))
        d.circ(r[0][0], r[0][1], 5, "", d.frente, 'fill="#245BDB"')
    d.seta(430, 572, 90, 15); d.seta(1032, 220, 0, 15)
    # --- símbolos das medidas de segurança
    def extintor(x, y):
        d.poli([(x, y - 13), (x + 13, y + 9), (x - 13, y + 9)], "corpo azul"); d.texto(x, y + 6, "E", "t c", "middle")
    def hidrante(x, y):
        d.ret(x - 13, y - 13, 26, 26, "corpo azul"); d.texto(x, y + 5, "H", "t c", "middle")
    def luminaria(x, y):
        d.circ(x, y, 10, "corpo azul"); d.caminho("M%s %s l14 14 M%s %s l-14 14" % (n(x - 7), n(y - 7), n(x + 7), n(y - 7)), "azul")
    def alarme(x, y):
        d.circ(x, y, 11, "corpo azul"); d.texto(x, y + 5, "A", "t c", "middle")
    def saida(x, y):
        d.ret(x - 30, y - 10, 60, 20, "", d.frente, 'fill="#245BDB"'); d.frente.append('<text x="%d" y="%d" text-anchor="middle" style="font:700 12px Arial,sans-serif;fill:#fff">SAÍDA</text>' % (x, y + 4))
    for p in ((72, 300), (480, 92), (690, 250), (736, 262), (980, 410)): extintor(*p)
    hidrante(375, 528); hidrante(988, 270)
    for p in ((200, 110), (430, 250), (600, 380), (860, 210), (200, 390)): luminaria(*p)
    alarme(488, 526); alarme(988, 166)
    saida(430, 606); saida(960, 190)
    # alcance do hidrante: arco de 12 m, só para leitura da cobertura
    d.bruto('<path class="cota" fill="none" stroke-dasharray="9 7" d="M%d 528 A290 290 0 0 1 %d 528"/>' % (375 - 290, 375 + 290), d.fundo)
    # --- rede de hidrantes: reservatório, bomba e tubulação
    d.ret(560, 600, 84, 60, "corpo azul"); d.caminho("M564 622 q10 -6 20 0 t20 0 t20 0 t16 0", "azul"); d.texto(602, 648, "RTI", "t c", "middle")
    d.circ(700, 630, 17, "corpo azul"); d.poli([(692, 620), (712, 630), (692, 640)], "corpo azul")
    d.caminho("M644 630 H683 M717 630 H1028 V270 H1001 M500 630 H560", "azul"); d.caminho("M760 630 V572 H375 V541", "azul")
    d.texto(728, 654, "bomba de incêndio", "t p")
    # --- ambientes, cotas e balões
    for x, y, t, a in ((560, 100, "LOJA", "352 m²"), (766, 258, "ESCRITÓRIO", "73 m²"), (722, 522, "DEPÓSITO", "27 m²"), (884, 470, "COPA E WC", "27 m²")):
        d.texto(x, y, t); d.texto(x, y + 16, a, "t p")
    d.cota(X0, 36, X1, 36, "32,00"); d.cota(22, Y1, 22, Y0, "16,00")
    maior = ("%.0f m" % max(dist))
    quadro(d, "DADOS DO PROJETO", (("Área construída", "512 m²"), ("Ocupação", "Comercial"), ("Saídas", "2"), ("Maior percurso até a saída", maior)), ("Processo", "PSCIP"))
    d.texto(QX, 246, "MEDIDAS DE SEGURANÇA")
    for k, (f, t) in enumerate(((extintor, "Extintores"), (hidrante, "Hidrantes, bomba e reserva técnica"), (luminaria, "Iluminação de emergência"), (alarme, "Acionador e alarme"))):
        f(QX + 14, 278 + 36 * k); d.texto(QX + 42, 282 + 36 * k, t, "t p")
    d.frente.append('<path class="fluxo" stroke="#245BDB" stroke-width="3" d="M%d 422 h30"/>' % QX); d.texto(QX + 42, 426, "Rota de fuga", "t p")
    d.ret(QX, 448, 30, 16, "", d.frente, 'fill="#245BDB"'); d.texto(QX + 42, 461, "Sinalização de saída", "t p")
    carimbo(d, "PPCI · PLANTA BAIXA", ("TÉRREO", "ESC. 1:100"))
    return d.svg("", oculto=True)


DESENHOS = {"incendio": incendio, "serra": serra, "mesa": mesa, "torno": torno, "ponte": ponte, "linha_de_vida": linha_de_vida, "cremalheira": cremalheira}
