import json

import matplotlib.pyplot as plt
import numpy as np

from capivara.olho import kappa, wilson
from capivara.sprites import carrega
from dados.avaliadores import GOSTOS, tracos, vota

nina, _, _ = carrega()
concorrentes = dict(np.load("concorrentes.npz"))
vistos = {m: tracos(s, nina) for m, s in concorrentes.items()}
pares = json.load(open("duelos.json"))
votos = {nome: vota(nome, pares, vistos) for nome in GOSTOS}
duelos = (("difusão", "escritor"), ("difusão", "DCGAN"),
          ("escritor", "DCGAN"))

print("duelo                quem  vitórias  taxa  intervalo")
linhas = []
for a, b in duelos:
    do_duelo = [k for k, p in enumerate(pares)
                if {p[0][0], p[1][0]} == {a, b}]
    for nome in GOSTOS:
        v = sum(pares[k][votos[nome][k]][0] == a
                for k in do_duelo)
        n = len(do_duelo)
        lo, hi = wilson(v, n)
        linhas.append((f"{a} x {b}, {nome}", v / n, lo, hi))
        print(f"{a:8s} x {b:8s}  {nome:4s} {v:3d} de {n}"
              f"  {v / n:4.0%}  {lo:4.0%} a {hi:4.0%}")

print("pares com um escritor que é desenho da Nina:")
dela = vistos["escritor"][2] >= 0.9
for nome in ("Nina", "Gui"):
    copias = [pares[k][votos[nome][k]][0] == "escritor"
              for k, p in enumerate(pares)
              if {p[0][0], p[1][0]} == {"difusão", "escritor"}
              and any(m == "escritor" and dela[i]
                      for m, i in p)]
    print(f"  {nome} escolheu o escritor em "
          f"{sum(copias)} de {len(copias)}")

print("concordância (kappa)")
for x, y in (("Nina", "Gui"), ("Nina", "Teo"), ("Gui", "Teo")):
    iguais = (votos[x] == votos[y]).mean()
    k = kappa(votos[x], votos[y])
    print(f"  {x:4s} e {y:4s}: {k:5.2f}"
          f"  (votos iguais: {iguais:.0%})")

fig, ax = plt.subplots(figsize=(6, 3.6))
for y, (rotulo, taxa, lo, hi) in enumerate(reversed(linhas)):
    ax.plot([lo, hi], [y, y], color="0.5")
    ax.plot(taxa, y, "o", color="C0")
ax.axvline(0.5, color="C3", linestyle="--", linewidth=1)
ax.set_yticks(range(len(linhas)))
ax.set_yticklabels([r[0] for r in reversed(linhas)],
                   fontsize=8)
ax.set_xlim(0, 1)
ax.set_xlabel("vitórias do primeiro modelo do duelo")
fig.tight_layout()
fig.savefig("vitorias.png", dpi=300)
