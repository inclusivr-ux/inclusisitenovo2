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
partes.append(desenho("gorro-desenho", 844, 42, 165, rot=-6, pivo=(0.5, 0.85), sufixo="aia-"))

# Abelha: tiarinha com galhos de rena
partes.append(desenho("chifres", 1008, 58, 100, rot=-8, pivo=(0.5, 0.9), sufixo="ab-"))

# Onça: cachecol no pescoço
partes.append(desenho("cachecol", 113, 212, 78, rot=-4, sufixo="on-"))

# Elefante: neve por cima da cabeça e do dorso: monte fofo com topo irregular, borda de baixo com gotinhas de tamanhos diferentes,
# uma camada de sombra azulada por baixo para dar volume e uns brilhos
import math, random
CONTORNO = [(1356, 244), (1376, 231), (1400, 226), (1430, 226), (1465, 227), (1500, 231), (1525, 242), (1544, 258), (1554, 276)]

def reamostrar(pontos, passo):
    """Pontos igualmente espaçados (passo em px) ao longo da linha, com a direção em cada ponto."""
    trechos = [(math.dist(a, b), a, b) for a, b in zip(pontos, pontos[1:])]
    total = sum(t[0] for t in trechos)
    n = max(2, round(total / passo))
    saida = []
    for i in range(n + 1):
        d = total * i / n
        for comp, a, b in trechos:
            if d <= comp + 1e-9:
                t = d / comp if comp else 0
                saida.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (b[0] - a[0]) / comp, (b[1] - a[1]) / comp))
                break
            d -= comp
    return saida

def normal(dx, dy):  # aponta para cima, para fora do bicho
    return dy, -dx

def borda(pts, lado, volume, rng):
    """Curva suave que passa pelos pontos, estufando para o lado (+1 cima, -1 baixo); volume(i) dá o quanto estufa."""
    caminho = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        nx, ny = normal(dx / L, dy / L)
        v = volume(i) * lado
        caminho.append(f"Q{mx + nx * v:.1f} {my + ny * v:.1f} {x1:.1f} {y1:.1f}")
    return caminho

def neve(extra_y=0, espessura=1.0, semente=11):
    rng = random.Random(semente)
    cima = reamostrar(CONTORNO, 21)
    n = len(cima)
    topo, base = [], []
    for i, (x, y, dx, dy) in enumerate(cima):
        nx, ny = normal(dx, dy)
        u = i / (n - 1)
        corpo = 13 * (math.sin(math.pi * u) ** 0.55) + 6          # espessura do monte
        topo.append((x + nx * 3.5, y + ny * 3.5 + extra_y))
        base.append((x - nx * corpo * espessura, y - ny * corpo * espessura + extra_y))
    # borda de baixo com mais pontos, para as gotinhas
    base_fina = reamostrar([(x, y) for x, y in base], 11)
    gotas = [rng.choice((2, 2, 3, 4, 7, 11, 14)) for _ in base_fina]
    d = f"M{topo[0][0]:.1f} {topo[0][1]:.1f} "
    d += " ".join(borda(topo, +1, lambda i: 4.5 + (i % 2) * 2, rng))
    ult = base_fina[-1]
    d += f" L{ult[0]:.1f} {ult[1]:.1f} "
    inv = [(x, y) for x, y, _, _ in base_fina][::-1]
    d += " ".join(borda(inv, +1, lambda i: gotas[::-1][i], rng))   # +1 em ordem invertida = para baixo
    d += f" L{topo[0][0]:.1f} {topo[0][1]:.1f} Z"
    return d

def brilho(x, y, r):
    return (f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r} Z" fill="#fff"/>')

partes.append('<g id="neve-elefante">'
              f'<path d="{neve(extra_y=4, espessura=1.1)}" fill="#bcd9ee"/>'                      # sombra azulada, um pouco abaixo
              f'<path d="{neve()}" fill="#fff" stroke="#fff" stroke-width="2.5" stroke-linejoin="round" filter="url(#sombra-neve)"/>'
              '<path d="M1372 236 Q1400 224 1440 223 Q1470 222 1496 226" fill="none" stroke="#e9f4fc" stroke-width="3" stroke-linecap="round"/>'  # luz do topo
              '<ellipse cx="1448" cy="224" rx="9" ry="3" fill="#fff"/><ellipse cx="1486" cy="228" rx="7" ry="2.6" fill="#fff"/><ellipse cx="1394" cy="232" rx="6" ry="2.4" fill="#fff"/>'
              + brilho(1412, 244, 4) + brilho(1512, 240, 3.2) + brilho(1534, 256, 2.6) +
              '</g>')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2160 480" width="2160" height="480">'
       '<defs>'
       '<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter>'
       '<filter id="sombra-neve" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#2a4d6b" flood-opacity=".4"/></filter>'
       '</defs>' + "".join(partes) + '</svg>\n')
SAIDA.write_text(svg, encoding="utf-8")
print("gerado:", SAIDA.relative_to(RAIZ), len(svg), "bytes")
