#!/usr/bin/env python3
"""Gera pendentes-a.svg e pendentes-b.svg (os dois "trilhos" de enfeites pendurados entre o banner e a página da loja)
só com as bolinhas do site (assets/img/natal/pend-bola-1..4.svg). Cada trilho tem 1440 x 67 e repete na horizontal;
os dois ficam em alturas diferentes (ver `.ivl-natal .box-image::before` no loja.css), seguindo a neve ondulada.
    python3 loja/ferramentas/gerar-pendentes-bolas.py
"""
import re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
NATAL = RAIZ / "assets/img/natal"
SAIDA = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img/natal"

def bola(n):
    src = (NATAL / f"pend-bola-{n}.svg").read_text(encoding="utf-8")
    return re.sub(r"</svg>\s*$", "", re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S))

# (x, bola) de cada trilho; as bolas se alternam em tamanhos de fio e cores
A = [(0.5, 1), (244.5, 3), (480.5, 2), (724.5, 4), (960.5, 1), (1204.5, 4)]
B = [(124.5, 2), (360.5, 4), (604.5, 1), (840.5, 3), (1084.5, 2), (1320.5, 3)]

for nome, itens in (("pendentes-a", A), ("pendentes-b", B)):
    corpo = "".join(f'<svg fill="none" x="{x}" y="0" width="35" height="67" viewBox="0 0 44 84">{bola(n)}</svg>' for x, n in itens)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 67" width="1440" height="67">{corpo}</svg>\n'
    (SAIDA / f"{nome}.svg").write_text(svg, encoding="utf-8")
    print("gerado:", nome, len(svg), "bytes")
