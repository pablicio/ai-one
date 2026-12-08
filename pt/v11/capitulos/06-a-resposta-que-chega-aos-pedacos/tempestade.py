"""Quarenta trabalhadores perdem o servidor de modelo no mesmo
segundo e tentam de novo. O servidor volta 10 s depois e
aguenta 8 pedidos por segundo; o que passa disso falha e volta
para a espera. Três jeitos de esperar, 200 sorteios cada."""
import heapq
import random
from collections import Counter

import matplotlib.pyplot as plt

TRABALHADORES, CAPACIDADE, VOLTA = 40, 8, 10
JEITOS = {
    "sem variação": lambda teto, rng: teto,
    "a do volume 10 (±20%)":
        lambda teto, rng: teto * rng.uniform(0.8, 1.2),
    "variação completa":
        lambda teto, rng: rng.uniform(0, teto),
}


def simula(espera, rng):
    """Os pedidos por segundo e o instante em que o último
    trabalhador foi atendido."""
    fila = [(0.0, 0, w) for w in range(TRABALHADORES)]
    carga, ultimo = Counter(), 0.0
    while fila:
        t, n, w = heapq.heappop(fila)
        carga[int(t)] += 1
        if t >= VOLTA and carga[int(t)] <= CAPACIDADE:
            ultimo = max(ultimo, t)        # atendido
            continue
        teto = min(2 ** n, 32)             # 1, 2, 4... até 32
        proximo = t + espera(teto, rng)
        heapq.heappush(fila, (proximo, n + 1, w))
    return carga, ultimo


fig, eixos = plt.subplots(3, 1, figsize=(6.4, 5.4),
                          sharex=True, sharey=True)
print("jeito                   pedidos  pior segundo  último")
for ax, (nome, espera) in zip(eixos, JEITOS.items()):
    rodadas = [simula(espera, random.Random(s))
               for s in range(200)]
    pedidos = sum(sum(c.values()) for c, _ in rodadas) / 200
    pior = sum(max(n for s, n in c.items() if s >= VOLTA)
               for c, _ in rodadas) / 200
    ultimo = sum(u for _, u in rodadas) / 200
    print(f"{nome:22s} {pedidos:8.0f} {pior:13.1f} "
          f"{ultimo:6.0f} s")
    carga = rodadas[0][0]          # um sorteio, no gráfico
    ax.axvspan(0, VOLTA, color="#eeeeee")   # servidor fora
    ax.bar(list(carga), list(carga.values()), width=0.9,
           color="#7A1F2B")
    ax.axhline(CAPACIDADE, color="black", linewidth=0.8,
               linestyle=":")
    ax.set_ylabel("pedidos")
    ax.set_title(nome, fontsize=9, loc="left")
eixos[-1].set_xlabel("segundos depois da queda")
fig.tight_layout()
fig.savefig("tempestade.png", dpi=300)
