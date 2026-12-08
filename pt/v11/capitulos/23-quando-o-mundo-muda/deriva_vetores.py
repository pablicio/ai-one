"""A deriva vista pelos vetores: cada pergunta de abril (5 a
14/4) comparada com a mais parecida da referência (22/3 a
4/4). Longe é ficar abaixo do que 99% das perguntas da
referência ficam da vizinha delas. E o mapa, em duas
dimensões."""
import datetime as dt
import random
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

from assistente.vetores import Embedding
from dados.trafego import temporada

sorte = random.Random(5)
msgs = temporada()
em = lambda m, a, b: a <= m["quando"].date() <= b
ref = [m for m in msgs if em(m, dt.date(2026, 3, 22),
                              dt.date(2026, 4, 4))]
abril = [m for m in msgs if em(m, dt.date(2026, 4, 5),
                                dt.date(2026, 4, 14))]
ref, abril = sorte.sample(ref, 600), sorte.sample(abril, 400)

emb = Embedding("e5-small")
R = emb.perguntas([m["texto"] for m in ref])
A = emb.perguntas([m["texto"] for m in abril])

# o limiar: quão perto cada pergunta da referência fica da
# vizinha mais parecida (sem contar ela mesma)
dentro = R @ R.T
np.fill_diagonal(dentro, -1)
limiar = np.percentile(dentro.max(axis=1), 1)
vizinha = (A @ R.T).max(axis=1)
longe = vizinha < limiar

print(f"limiar: {limiar:.3f} (1% da referência fica abaixo)")
print(f"abril: {longe.sum()} de {len(abril)} longe de tudo")
por_assunto = Counter(m["assunto"]
                      for m, l in zip(abril, longe) if l)
for assunto, n in por_assunto.most_common():
    total = sum(m["assunto"] == assunto for m in abril)
    print(f"  {assunto:10s} {n:3d} de {total:3d}")
exemplos = sorted({m["molde"] for m, l in zip(abril, longe)
                   if l})[:3]
for e in exemplos:
    print(f"  - {e[:56]}")

# o mapa: as duas direções de maior variação (PCA)
todos = np.vstack([R, A])
centro = todos - todos.mean(axis=0)
_, _, eixos = np.linalg.svd(centro, full_matrices=False)
xy = centro @ eixos[:2].T
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.scatter(*xy[:len(R)].T, s=6, color="#bbbbbb",
           label="22/3 a 4/4")
perto = xy[len(R):][~longe]
ax.scatter(*perto.T, s=6, color="#555555",
           label="abril, perto")
ax.scatter(*xy[len(R):][longe].T, s=14, color="#7A1F2B",
           label="abril, longe de tudo")
ax.legend(fontsize=8, frameon=False)
ax.set_xticks([])
ax.set_yticks([])
fig.tight_layout()
fig.savefig("deriva_mapa.png", dpi=300)
