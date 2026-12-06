#!/usr/bin/env python3
"""Troca o elefante parado do banner da loja pelo elefante que se mexe, o mesmo do site (assets/img/interface/ele-hero-*.webp).
É uma mudança da loja normal (vale o ano todo, não só no Natal).

O elefante do banner é exatamente o desenho do site (corpo parado + tromba animada) em tamanho menor. Este script:
  1. apaga o elefante parado da arte do banner e refaz o fundo no lugar, em duas versões:
     img/banner-sem-elefante.webp  (a partir de img/banner-signaria.webp; é o fundo da loja normal)
     img/natal/banner-fundo.webp   (a partir de img/natal/banner-sem-abelha.webp, que já não tem a abelha; é o fundo do Natal);
  2. grava os três desenhos do elefante já no tamanho do banner (img/ele-banner-corpo.webp, ele-banner-quieta.webp e
     ele-banner-tromba.webp, esta animada, 120 quadros, com os mesmos tempos do original).
O CSS (loja.css, bloco do Natal) põe os desenhos de volta no mesmo lugar, em qualquer largura de tela.
Precisa de: pip install opencv-python-headless numpy pillow. Se a posição ou o tamanho mudar, ajuste ESCALA, ESQ e TOPO aqui
(e os mesmos números no loja.css) e rode:  python3 loja/ferramentas/gerar-elefante-banner.py
"""
import pathlib, struct
import cv2, numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SITE = RAIZ / "assets/img/interface"
IMG = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img"
PASTA = IMG / "natal"

ESCALA = 292 / 462            # o elefante do banner é o desenho do site (610 x 462) a 63,2 %
ESQ, TOPO = 1182, 172         # canto de cima, à esquerda, do desenho no banner (2160 x 480)
TROMBA_Y = 0.2243             # onde a tromba começa, em fração da altura do corpo (igual ao site)

corpo = Image.open(SITE / "ele-hero-corpo.webp").convert("RGBA")
W, H = corpo.size
LW, LH = round(W * ESCALA), round(H * ESCALA)                       # 386 x 292
corpo_p = corpo.resize((LW, LH), Image.LANCZOS)
q = Image.open(SITE / "ele-hero-quieta.webp"); q.seek(0)
TW = round(q.width * ESCALA)
quieta_p = q.convert("RGBA").resize((TW, round(q.height * TW / q.width)), Image.LANCZOS)
ty = round(LH * TROMBA_Y)

# ---- 1. fundo sem o elefante ----
tela = Image.new("RGBA", (2160, 480), (0, 0, 0, 0))
tela.alpha_composite(corpo_p, (ESQ, TOPO))
tela.alpha_composite(quieta_p, (ESQ, TOPO + ty))
mascara = (np.array(tela)[..., 3] > 6).astype(np.uint8) * 255
mascara = cv2.dilate(mascara, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
for origem, destino in ((IMG / "banner-signaria.webp", IMG / "banner-sem-elefante.webp"), (PASTA / "banner-sem-abelha.webp", PASTA / "banner-fundo.webp")):
    ban = cv2.cvtColor(np.array(Image.open(origem).convert("RGB")), cv2.COLOR_RGB2BGR)
    fundo = cv2.inpaint(ban, mascara, 9, cv2.INPAINT_TELEA)
    Image.fromarray(cv2.cvtColor(fundo, cv2.COLOR_BGR2RGB)).save(destino, quality=86, method=6)

# ---- 2. desenhos do elefante no tamanho do banner ----
corpo_p.save(IMG / "ele-banner-corpo.webp", lossless=True, method=6)
quieta_p.save(IMG / "ele-banner-quieta.webp", lossless=True, method=6)

orig = SITE / "ele-hero-tromba.webp"
dados = orig.read_bytes()
tempos, i = [], 12                                                    # tempos de cada quadro, lidos do arquivo (o Pillow não os devolve)
while i + 8 <= len(dados):
    tag, tam = dados[i:i + 4], struct.unpack("<I", dados[i + 4:i + 8])[0]
    if tag == b"ANMF":
        tempos.append(int.from_bytes(dados[i + 8 + 12:i + 8 + 15], "little"))
    i += 8 + tam + (tam & 1)
im = Image.open(orig)
quadros = []
for k in range(im.n_frames):
    im.seek(k)
    f = im.convert("RGBA")
    quadros.append(f.resize((TW, round(f.height * TW / f.width)), Image.LANCZOS))
assert len(tempos) == len(quadros), (len(tempos), len(quadros))
quadros[0].save(IMG / "ele-banner-tromba.webp", save_all=True, append_images=quadros[1:], duration=tempos, loop=0,
                quality=82, method=6, minimize_size=True)
print("fundos:", (PASTA / "banner-fundo.webp").stat().st_size, (IMG / "banner-sem-elefante.webp").stat().st_size, "| corpo", LW, "x", LH, "| tromba", quadros[0].size, "em", ESQ, TOPO + ty,
      "|", len(quadros), "quadros,", sum(tempos), "ms |", (IMG / "ele-banner-tromba.webp").stat().st_size, "bytes")
