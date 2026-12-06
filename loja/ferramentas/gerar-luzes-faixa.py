#!/usr/bin/env python3
"""Gera as luzinhas do contorno da faixa do topo (luzes-faixa-a-h/-v.svg e luzes-faixa-b-h/-v.svg).
As bolinhas são divididas em dois grupos (A e B), que pulsam em tempos diferentes no CSS, como as luzes da página inicial do site;
o fio escuro é desenhado no CSS. Cada bolinha tem um brilho grande, um miolo claro e um cintilado em cruz.
    python3 loja/ferramentas/gerar-luzes-faixa.py
"""
import pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PASTA = RAIZ / "loja/servidor/wp-content/mu-plugins/inclusivr-visual/img/natal"
T, L = 72, 22                                  # comprimento do trecho que repete e espessura da faixa de luzes
GRUPOS = {"a": ["#ff3b3b", "#4fc3ff"], "b": ["#ffd23f", "#ff7fcf"]}   # cores de cada grupo (alternadas ao longo do fio)

def bolinha(cx, cy, cor, i):
    return (f'<circle cx="{cx}" cy="{cy}" r="10.5" fill="url(#g{i})"/>'
            f'<rect x="{cx - 1.7}" y="{cy - 6.4}" width="3.4" height="2.6" rx=".6" fill="#0a2e12"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="3.4" ry="4" fill="{cor}" stroke="#0a2e12" stroke-width=".6"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="1.7" ry="2" fill="#fff" fill-opacity=".9"/>'
            f'<path d="M{cx - 5.2} {cy}H{cx + 5.2}M{cx} {cy - 5.2}V{cy + 5.2}" stroke="#fff" stroke-opacity=".55" stroke-width=".7" stroke-linecap="round"/>')

for g, cores in GRUPOS.items():
    defs = "".join(f'<radialGradient id="g{i}"><stop offset="0" stop-color="{c}" stop-opacity=".95"/><stop offset=".35" stop-color="{c}" stop-opacity=".5"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
                   for i, c in enumerate(cores))
    # no trecho de 72 px cabem 4 posições (18 px); o grupo A fica nas posições 0 e 2, o B nas 1 e 3
    pos = [0, 2] if g == "a" else [1, 3]
    h = ''.join(bolinha(9 + 18 * p, L / 2, cores[k], k) for k, p in enumerate(pos))
    v = ''.join(bolinha(L / 2, 9 + 18 * p, cores[k], k) for k, p in enumerate(pos))
    (PASTA / f"luzes-faixa-{g}-h.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {L}" width="{T}" height="{L}"><defs>{defs}</defs>{h}</svg>\n', encoding="utf-8")
    (PASTA / f"luzes-faixa-{g}-v.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {T}" width="{L}" height="{T}"><defs>{defs}</defs>{v}</svg>\n', encoding="utf-8")
print("gerado: luzes-faixa-a/b-h/v.svg")
