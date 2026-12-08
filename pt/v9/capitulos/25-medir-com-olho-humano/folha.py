import json

import matplotlib.pyplot as plt
import numpy as np

from capivara.olho import monta_duelos
from capivara.sprites import carrega, cores_rgba

_, _, paleta = carrega()
concorrentes = dict(np.load("concorrentes.npz"))
pares = monta_duelos(list(concorrentes), 60, 40)
with open("duelos.json", "w") as f:     # o gabarito, guardado
    json.dump(pares, f)
cores = cores_rgba(paleta)
fig, eixos = plt.subplots(2, 8, figsize=(8, 2.4))
for k, lados in enumerate(pares[:8]):
    for lado, (modelo, i) in enumerate(lados):
        ax = eixos[lado, k]
        ax.imshow(cores[concorrentes[modelo][i]],
                  interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
    eixos[0, k].set_title(f"par {k + 1}", fontsize=9)
eixos[0, 0].set_ylabel("A", rotation=0, labelpad=10)
eixos[1, 0].set_ylabel("B", rotation=0, labelpad=10)
fig.tight_layout()
fig.savefig("folha.png", dpi=300)
esquerda = {m: 0 for m in concorrentes}
for (m, _), _ in pares:
    esquerda[m] += 1
print(f"{len(pares)} pares; em cima (A):", esquerda)
