from collections import Counter

import numpy as np

from capivara.sprites import carrega, itens

indices, classes, paleta = carrega()
lista = itens()
print("formato:", indices.shape, indices.dtype)
quantos = Counter(i["classe"] for i in lista)
for classe, n in quantos.most_common():
    print(f"  {classe:10s} {n:4d}")
ultima = [i["descricao"].split()[-1] for i in lista]
raros = sum(p in ("rara", "raro") for p in ultima)
print(f"raros: {raros} ({raros / len(lista):.0%})")
uso = np.bincount(indices.ravel(), minlength=20) / indices.size
print(f"transparente: {uso[0]:.0%}, contorno: {uso[1]:.0%}")
cores = [len(np.unique(s)) for s in indices[:10]]
print("cores nos dez primeiros:", cores)
