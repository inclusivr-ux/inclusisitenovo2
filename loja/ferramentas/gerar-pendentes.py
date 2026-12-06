#!/usr/bin/env python3
"""Gera pendentes-a.svg e pendentes-b.svg (os dois "trilhos" de enfeites pendurados entre o banner e a página da loja)
com os desenhos do site (assets/img/natal/pend-*.svg). Cada trilho tem 1440 x 67 e repete na horizontal; os dois ficam
em alturas diferentes (ver `.ivl-natal .box-image::before` no loja.css), seguindo a neve ondulada.
Mude MODO para trocar o visual:  "arvores" (arvorezinhas, flocos e estrelas)  ou  "bolas" (só as bolinhas coloridas).
    python3 loja/ferramentas/gerar-pendentes.py
"""
import re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
NATAL = RAIZ / "assets/img/natal"
SAIDA = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img/natal"
MODO = "arvores"

def peca(nome):
    src = (NATAL / f"pend-{nome}.svg").read_text(encoding="utf-8")
    return re.sub(r"</svg>\s*$", "", re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S))

# posição x de cada enfeite em cada trilho
XA = [0.5, 244.5, 480.5, 724.5, 960.5, 1204.5]
XB = [124.5, 360.5, 604.5, 840.5, 1084.5, 1320.5]
SEQ = {
    "bolas":   (["bola-1", "bola-3", "bola-2", "bola-4", "bola-1", "bola-4"], ["bola-2", "bola-4", "bola-1", "bola-3", "bola-2", "bola-3"]),
    "arvores": (["pinheiro-a", "floco", "pinheiro-b", "estrela", "pinheiro-a", "floco"], ["pinheiro-b", "estrela", "pinheiro-a", "floco", "pinheiro-b", "estrela"]),
}[MODO]

for nome, xs, pecas in (("pendentes-a", XA, SEQ[0]), ("pendentes-b", XB, SEQ[1])):
    corpo = "".join(f'<svg fill="none" x="{x}" y="0" width="35" height="67" viewBox="0 0 44 84">{peca(p)}</svg>' for x, p in zip(xs, pecas))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 67" width="1440" height="67">{corpo}</svg>\n'
    (SAIDA / f"{nome}.svg").write_text(svg, encoding="utf-8")
    print("gerado:", nome, MODO, len(svg), "bytes")
