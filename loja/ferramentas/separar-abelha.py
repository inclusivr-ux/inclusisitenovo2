#!/usr/bin/env python3
"""Separa a abelha da arte do banner da loja, para ela poder flutuar sozinha no Natal.

Lê  inclusivr-visual/img/banner-signaria.webp (a arte original, 2160 x 480) e grava em inclusivr-visual/img/natal/:
  - banner-sem-abelha.webp : o banner com o lugar da abelha preenchido com o céu (retoque automático);
  - banner-abelha.webp     : só a abelha, do mesmo tamanho do banner (2160 x 480), fundo transparente.
Precisa de: pip install opencv-python-headless numpy pillow. Rodar uma vez (ou se a arte do banner mudar):
    python3 loja/ferramentas/separar-abelha.py
"""
import pathlib
import cv2, numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parents[2]
IMG = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img"
orig = Image.open(IMG / "banner-signaria.webp").convert("RGB")
bgr = cv2.cvtColor(np.array(orig), cv2.COLOR_RGB2BGR)

# onde a abelha está (caixa folgada em torno dela, em pixels do banner original)
X0, Y0, X1, Y1 = 990, 35, 1160, 200
roi = bgr[Y0:Y1, X0:X1].astype(int)
b, g, r = roi[..., 0], roi[..., 1], roi[..., 2]
quente = ((r - b) > -5) | ((r < 110) & (g < 90) & (b < 90))      # amarelo, asas e marrom escuro; o céu é azul
quente = quente.astype(np.uint8)
n, rot, est, _ = cv2.connectedComponentsWithStats(quente, 8)
maior = 1 + int(np.argmax(est[1:, cv2.CC_STAT_AREA]))
mascara = np.zeros(bgr.shape[:2], np.uint8)
mascara[Y0:Y1, X0:X1] = (rot == maior).astype(np.uint8) * 255

# 1) banner sem a abelha: a região (com folga, para pegar o contorno e a sombra) é refeita com a média suave do céu em volta
grande = cv2.dilate(mascara, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37)))
img = bgr.astype(np.float32)
# o céu em volta é um degradê suave: ajusta uma superfície polinomial às cores de céu ao redor da abelha e usa dentro do buraco
# (só entram pixels azuis; cabelo, nuvem amarelada, torre e a própria abelha ficam de fora)
Y_A, Y_B, X_A, X_B = Y0 - 30, Y1 + 30, X0 - 70, X1 + 70
yy, xx = np.mgrid[Y_A:Y_B, X_A:X_B]
bloco = img[Y_A:Y_B, X_A:X_B]
ceu = (bloco[..., 0] - bloco[..., 2] > 40) & (grande[Y_A:Y_B, X_A:X_B] == 0)       # azul bem mais forte que vermelho
u = (xx - X0) / 100.0
v = (yy - Y0) / 100.0
def termos(u, v, grau=3):
    return np.stack([u ** i * v ** j for i in range(grau + 1) for j in range(grau + 1 - i)], axis=-1)
A = termos(u[ceu], v[ceu])
suave = img.copy()
sup = np.zeros((Y_B - Y_A, X_B - X_A, 3), np.float32)
for c in range(3):
    coef, *_ = np.linalg.lstsq(A, bloco[..., c][ceu], rcond=None)
    sup[..., c] = termos(u, v) @ coef
suave[Y_A:Y_B, X_A:X_B] = sup
rng = np.random.default_rng(3)
suave += rng.normal(0, 1.2, suave.shape).astype(np.float32)          # um pouquinho de granulado, como o resto da arte
borda = cv2.GaussianBlur(grande.astype(np.float32) / 255, (0, 0), 5)[..., None]   # emenda macia
limpo = np.clip(img * (1 - borda) + suave * borda, 0, 255).astype(np.uint8)
Image.fromarray(cv2.cvtColor(limpo, cv2.COLOR_BGR2RGB)).save(IMG / "natal/banner-sem-abelha.webp", quality=84, method=6)

# 2) só a abelha, com a borda suavizada
miolo = cv2.erode(mascara, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
alfa = cv2.GaussianBlur(miolo, (3, 3), 0.8)
rgba = np.dstack([cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB), alfa])
Image.fromarray(rgba, "RGBA").save(IMG / "natal/banner-abelha.webp", lossless=True, method=6)
print("ok:", (IMG / "natal/banner-sem-abelha.webp").stat().st_size, "bytes sem-abelha;", (IMG / "natal/banner-abelha.webp").stat().st_size, "bytes abelha")
