"""Quanto o kappa de 50 notas pode estar errado: sorteia as
respostas da metade de teste com reposição (bootstrap) e
mostra o intervalo de 95% do kappa de cada juiz. Depois,
quantas notas seriam precisas para estreitar o intervalo."""
import json
import random

import matplotlib.pyplot as plt


def kappa(a, b):                     # a mesma do juiz
    n = len(a)
    obs = sum(x == y for x, y in zip(a, b)) / n
    acaso = sum((a.count(c) / n) * (b.count(c) / n)
                for c in ("certa", "errada"))
    return (obs - acaso) / (1 - acaso)


with open("votos_juiz.json", encoding="utf-8") as f:
    d = json.load(f)
humanas, votos = d["humanas"], d["votos"]
n = len(humanas)


def intervalo(juiz, tamanho, rodadas=2000, semente=11):
    """O kappa em `rodadas` amostras de `tamanho` respostas,
    sorteadas com reposição; devolve os percentis 2,5 e
    97,5."""
    sorte = random.Random(semente)
    ks = []
    for _ in range(rodadas):
        idx = [sorte.randrange(n) for _ in range(tamanho)]
        h = [humanas[i] for i in idx]
        j = [juiz[i] for i in idx]
        if len(set(h)) < 2 and len(set(j)) < 2:
            continue                 # kappa indefinido
        ks.append(kappa(j, h))
    ks.sort()
    return ks[int(0.025 * len(ks))], ks[int(0.975 * len(ks))]


print(f"kappa e intervalo de 95% com as {n} notas")
for nome in ("palavra-chave", "simples", "chave e simples"):
    lo, hi = intervalo(votos[nome], n)
    k = kappa(votos[nome], humanas)
    print(f"{nome:16s} {k:5.2f}  [{lo:5.2f}, {hi:5.2f}]")

print("\npalavra-chave: largura do intervalo por nº de notas")
TAMANHOS = (20, 50, 100, 200, 400)
chave = votos["palavra-chave"]
faixas = [intervalo(chave, t) for t in TAMANHOS]
for tamanho, (lo, hi) in zip(TAMANHOS, faixas):
    print(f"{tamanho:4d} notas  [{lo:5.2f}, {hi:5.2f}]"
          f"  largura {hi - lo:4.2f}")

fig, ax = plt.subplots(figsize=(6.4, 3.2))
centro = kappa(chave, humanas)
for x, (lo, hi) in enumerate(faixas):
    ax.plot([x, x], [lo, hi], color="#7A1F2B", linewidth=6,
            solid_capstyle="butt")
ax.axhline(centro, color="black", linewidth=0.8)
ax.set_xticks(range(len(TAMANHOS)),
              [f"{t} notas" for t in TAMANHOS])
ax.set_ylim(0, 1)
ax.set_ylabel("kappa (intervalo de 95%)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("intervalo_kappa.png", dpi=300)
