#!/usr/bin/env python3
"""Gera loja/servidor/.../inclusivr-visual/img/natal/banner-enfeites.svg.

O SVG tem o mesmo tamanho do banner (2160 x 480) e é usado como SEGUNDA camada de fundo
do banner (mesmo "cover" e mesma posição), então cada enfeite fica sempre sobre o personagem,
em qualquer largura de tela. Os desenhos vêm de assets/img/natal/ (os mesmos do site).
Posições em pixels do banner original (2160 x 480); ajuste os números aqui e rode de novo:
    python3 loja/ferramentas/gerar-enfeites-banner.py
"""
import re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
NATAL = RAIZ / "assets/img/natal"
SAIDA = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img/natal/banner-enfeites.svg"

def desenho(nome, x, y, w, rot=0, pivo=(0.5, 0.5), sufixo=""):
    """Põe um SVG do site (pelo nome) na posição x, y, com largura w; rot em graus em volta do pivô (fração da caixa)."""
    src = (NATAL / f"{nome}.svg").read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    vx, vy, vw, vh = [float(n) for n in vb.split()]
    h = w * vh / vw
    dentro = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S)
    dentro = re.sub(r"</svg>\s*$", "", dentro)
    dentro = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{sufixo}{m.group(1)}"', dentro)
    dentro = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{sufixo}{m.group(1)})', dentro)
    px, py = x + w * pivo[0], y + h * pivo[1]
    return (f'<g transform="rotate({rot} {px:.1f} {py:.1f})" filter="url(#sombra)">'
            f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="{vb}" fill="none" overflow="visible">{dentro}</svg></g>')

partes = []

# Maga Aia: gorro de Papai Noel no alto da cabeça
partes.append(desenho("gorro-desenho", 832, 30, 165, rot=-6, pivo=(0.5, 0.85), sufixo="aia-"))

# Abelha: tiarinha com galhos de rena
partes.append(desenho("chifres", 1003, 52, 100, rot=-8, pivo=(0.5, 0.9), sufixo="ab-"))

# Onça: cachecol no pescoço
partes.append(desenho("cachecol", 100, 205, 105, rot=-4, sufixo="on-"))

# Elefante: neve por cima da cabeça e do dorso (faixa fina que acompanha o contorno, com a borda de baixo ondulada)
import math
CONTORNO = [(1356, 244), (1376, 231), (1400, 226), (1430, 226), (1465, 227), (1500, 231), (1525, 242), (1544, 258), (1554, 276)]
def neve(pontos, espessura=15, ondas=14):
    amostras = []
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        for k in range(8):
            t = k / 8
            amostras.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    amostras.append(pontos[-1])
    n = len(amostras)
    topo, base = [], []
    for i, (x, y) in enumerate(amostras):
        ax, ay = amostras[max(i - 1, 0)]
        bx, by = amostras[min(i + 1, n - 1)]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L          # normal para fora (para cima)
        u = i / (n - 1)
        e = espessura * (math.sin(math.pi * u) ** 0.6) + 5
        topo.append((x + nx * 2, y + ny * 2))
        onda = 3 * abs(math.sin(u * ondas * math.pi))
        base.append((x - nx * (e + onda), y - ny * (e + onda)))
    pts = topo + base[::-1]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
partes.append('<g id="neve-elefante" filter="url(#sombra-neve)">'
              f'<path d="{neve(CONTORNO)}" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
              '</g>')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2160 480" width="2160" height="480">'
       '<defs>'
       '<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter>'
       '<filter id="sombra-neve" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#2a4d6b" flood-opacity=".4"/></filter>'
       '</defs>' + "".join(partes) + '</svg>\n')
SAIDA.write_text(svg, encoding="utf-8")
print("gerado:", SAIDA.relative_to(RAIZ), len(svg), "bytes")
