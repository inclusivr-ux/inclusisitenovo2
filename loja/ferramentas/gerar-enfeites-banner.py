#!/usr/bin/env python3
"""Gera loja/servidor/.../inclusivr-visual/img/natal/banner-enfeites.svg (e banner-abelha.svg e banner-azevinho.svg).

O SVG tem o mesmo tamanho do banner (2160 x 480) e é usado como SEGUNDA camada de fundo
do banner (mesmo "cover" e mesma posição), então cada enfeite fica sempre sobre o personagem,
em qualquer largura de tela. Os desenhos vêm de assets/img/natal/ (os mesmos do site).
Posições em pixels do banner original (2160 x 480); ajuste os números aqui e rode de novo:
    python3 loja/ferramentas/gerar-enfeites-banner.py
"""
import re, pathlib, base64, math

RAIZ = pathlib.Path(__file__).resolve().parents[2]
NATAL = RAIZ / "assets/img/natal"
PASTA = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img/natal"
SAIDA = PASTA / "banner-enfeites.svg"
SAIDA_ABELHA = PASTA / "banner-abelha.svg"   # abelha (separada do banner por separar-abelha.py) + tiara: flutua no CSS
SAIDA_AZEVINHO = PASTA / "banner-azevinho.svg"  # azevinho da orelha do elefante: camada à parte, por cima do elefante animado (gerar-elefante-banner.py)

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
partes.append(desenho("gorro-desenho", 852, 66, 148, rot=-6, pivo=(0.5, 0.85), sufixo="aia-"))

# Abelha: tiarinha com galhos de rena (vai no SVG da abelha, para flutuar junto com ela)
tiara = desenho("chifres", 1008, 63, 100, rot=-8, pivo=(0.5, 0.9), sufixo="ab-")

# Onça: cachecol no pescoço
partes.append(desenho("cachecol", 123, 218, 58, rot=-4, sufixo="on-"))

NEVE_ELEFANTE = False   # a equipe achou a neve pouco bonita: no lugar, guirlanda na tromba (mude para True para a neve voltar)

# Elefante: pedacinhos de neve (tufos soltos) sobre a cabeça e o dorso, com sombra azulada por baixo e uma gotinha ou outra
import math
CONTORNO = [(1356, 244), (1376, 231), (1400, 226), (1430, 226), (1465, 227), (1500, 231), (1525, 242), (1544, 258), (1554, 276)]

def ponto_e_angulo(u):
    """Ponto do contorno na fração u (0 a 1) do comprimento, e o ângulo da linha ali."""
    trechos = [(math.dist(a, b), a, b) for a, b in zip(CONTORNO, CONTORNO[1:])]
    d = u * sum(t[0] for t in trechos)
    for comp, a, b in trechos:
        if d <= comp:
            t = d / comp
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        d -= comp
    return CONTORNO[-1][0], CONTORNO[-1][1], 0

def tufo(w, h, cor, dy=0, gotas=()):
    """Montinho de neve de largura w e altura h, apoiado na linha y=0 (sobe para cima); a base larga se acomoda no dorso."""
    f = []
    f.append(f'<ellipse cx="0" cy="{-h * .25 + dy:.1f}" rx="{w * .46:.1f}" ry="{h * .62:.1f}" fill="{cor}"/>')
    f.append(f'<ellipse cx="{-w * .26:.1f}" cy="{-h * .08 + dy:.1f}" rx="{w * .27:.1f}" ry="{h * .46:.1f}" fill="{cor}"/>')
    f.append(f'<ellipse cx="{w * .27:.1f}" cy="{-h * .1 + dy:.1f}" rx="{w * .26:.1f}" ry="{h * .44:.1f}" fill="{cor}"/>')
    f.append(f'<ellipse cx="0" cy="{3 + dy:.1f}" rx="{w * .52:.1f}" ry="3.6" fill="{cor}"/>')
    for g, tam in gotas:
        f.append(f'<ellipse cx="{w * g:.1f}" cy="{5.5 + dy:.1f}" rx="{2.2 + w * .015:.1f}" ry="{tam:.1f}" fill="{cor}"/>')
    return "".join(f)

# (posição no contorno, largura, altura): espaçados, com gaps de elefante entre os pedaços
TUFOS = [(0.07, 36, 11, ((-0.22, 3.2),)), (0.27, 24, 8, ()), (0.47, 40, 12, ((0.2, 3.6), (-0.3, 2.6))), (0.69, 27, 9, ((-0.15, 3),)), (0.88, 21, 7, ())]
neve = ['<g id="neve-elefante">']
for u, w, h, gotas in TUFOS:
    x, y, ang = ponto_e_angulo(u)
    neve.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang * 0.85:.1f})">'
                + tufo(w, h, "#bcd9ee", dy=2.5, gotas=gotas) +
                f'<g filter="url(#sombra-neve)">{tufo(w, h, "#fff", gotas=gotas)}</g>'
                f'<ellipse cx="{-w * .12:.1f}" cy="{-h * .72:.1f}" rx="{w * .16:.1f}" ry="1.6" fill="#eef7fd"/>'
                '</g>')
neve.append('</g>')
if NEVE_ELEFANTE:
    partes.append("".join(neve))

# Elefante: azevinho (folhas e frutinhas do site) preso na orelha, como uma presilha (vai em arquivo à parte, para ficar por cima do elefante)
azevinho = desenho("azevinho", 1384, 222, 46, rot=-22, sufixo="az-")

# Flocos de neve no céu azul do banner (só nos pedaços de céu, longe dos personagens): (x, y, tamanho, tipo)
# tipo "f" = floco com seis braços; "p" = pontinho de neve
FLOCOS = [(60, 40, 26, "f"), (150, 95, 14, "p"), (240, 26, 20, "f"), (420, 18, 14, "p"), (560, 40, 24, "f"), (690, 16, 16, "f"), (780, 52, 12, "p"),
          (1040, 24, 22, "f"), (1170, 120, 22, "f"), (1226, 60, 12, "p"), (1290, 150, 22, "f"), (1380, 70, 14, "p"), (1440, 24, 20, "f"),
          (1640, 36, 26, "f"), (1800, 28, 14, "p"), (1850, 40, 20, "f"), (1980, 20, 14, "p"), (2070, 84, 28, "f"), (2110, 210, 16, "f"),
          (2060, 290, 12, "p"), (1920, 140, 12, "p")]

def floco(x, y, t, tipo):
    if tipo == "p":
        return f'<circle cx="{x}" cy="{y}" r="{t / 4:.1f}" fill="#fff" fill-opacity=".92"/>'
    r = t / 2
    bracos = []
    for k in range(3):
        a = math.radians(k * 60 + 90)
        dx, dy = math.cos(a) * r, math.sin(a) * r
        bracos.append(f"M{x - dx:.1f} {y - dy:.1f}L{x + dx:.1f} {y + dy:.1f}")
        for sinal in (1, -1):                                   # dois raminhos em cada ponta
            px, py = x + dx * sinal * .62, y + dy * sinal * .62
            for lado in (-1, 1):
                b = a + lado * math.radians(55)
                bracos.append(f"M{px:.1f} {py:.1f}L{px + math.cos(b) * r * .32 * sinal:.1f} {py + math.sin(b) * r * .32 * sinal:.1f}")
    return f'<path d="{"".join(bracos)}" stroke="#fff" stroke-opacity=".95" stroke-width="{max(1.4, t / 11):.1f}" stroke-linecap="round" fill="none"/>'

partes.append('<g id="flocos" filter="url(#sombra-floco)">' + "".join(floco(f[0], f[1], f[2] * 1.25 if f[3] == 'f' else f[2], f[3]) for f in FLOCOS) + '</g>')

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2160 480" width="2160" height="480">'
       '<defs>'
       '<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter>'
       '<filter id="sombra-neve" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#2a4d6b" flood-opacity=".4"/></filter>'
       '<filter id="sombra-floco" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="0" stdDeviation="1.2" flood-color="#5aa9d6" flood-opacity=".55"/></filter>'
       '</defs>' + "".join(partes) + '</svg>\n')
SAIDA.write_text(svg, encoding="utf-8")
print("gerado:", SAIDA.relative_to(RAIZ), len(svg), "bytes")

# SVG só da abelha (a imagem dela, do mesmo tamanho do banner, embutida) com a tiara; o CSS faz esse conjunto flutuar
sprite = base64.b64encode((PASTA / "banner-abelha.webp").read_bytes()).decode()
svg_abelha = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 2160 480" width="2160" height="480">'
              '<defs><filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter></defs>'
              f'<image x="0" y="0" width="2160" height="480" href="data:image/webp;base64,{sprite}" xlink:href="data:image/webp;base64,{sprite}"/>'
              + tiara + '</svg>\n')
SAIDA_ABELHA.write_text(svg_abelha, encoding="utf-8")
print("gerado:", SAIDA_ABELHA.relative_to(RAIZ), len(svg_abelha), "bytes")

svg_az = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2160 480" width="2160" height="480">'
          '<defs><filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter></defs>'
          + azevinho + '</svg>\n')
SAIDA_AZEVINHO.write_text(svg_az, encoding="utf-8")
print("gerado:", SAIDA_AZEVINHO.relative_to(RAIZ), len(svg_az), "bytes")
