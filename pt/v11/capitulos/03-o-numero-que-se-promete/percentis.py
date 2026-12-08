"""A média e os percentis do tempo de ponta a ponta das cem
mensagens, à mão e com o NumPy, e o histograma."""
import json
import math

import matplotlib.pyplot as plt
import numpy as np

with open("tempos.json", encoding="utf-8") as f:
    tempos = [t["total"] for t in json.load(f)]


def percentil(valores, p):
    """O menor valor que deixa p% dos valores abaixo ou
    iguais a ele (o método da posição mais próxima)."""
    ordem = sorted(valores)
    posicao = math.ceil(p / 100 * len(ordem))   # de 1 a n
    return ordem[posicao - 1]


media = sum(tempos) / len(tempos)
print(f"média: {media:5.1f} s")
for p in (50, 90, 99):
    a_mao = percentil(tempos, p)
    numpy = np.percentile(tempos, p)
    print(f"p{p}:   {a_mao:5.1f} s  (NumPy, interpolado: "
          f"{numpy:5.1f} s)")
print(f"o mais lento: {max(tempos):.1f} s")
print(f"acima de 15 s: {sum(t > 15 for t in tempos)} de "
      f"{len(tempos)}")

fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.hist(tempos, bins=range(0, int(max(tempos)) + 3, 2),
        color="#bbbbbb", edgecolor="white")
topo = ax.get_ylim()[1]
for x, nome, estilo, y in [
        (media, "média", "-", 0.92),
        (percentil(tempos, 50), "p50", "--", 0.80),
        (percentil(tempos, 90), "p90", ":", 0.92)]:
    ax.axvline(x, color="#7A1F2B", linestyle=estilo)
    ax.text(x + 0.4, topo * y, nome, color="#7A1F2B",
            fontsize=9)
ax.set_xlabel("segundos de ponta a ponta")
ax.set_ylabel("mensagens")
fig.tight_layout()
fig.savefig("tempos.png", dpi=300)
