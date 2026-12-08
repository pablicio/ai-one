import matplotlib.pyplot as plt
import torch

from capivara.difusao import agenda_linear
from capivara.plano import RedePlano, rocambole
from capivara.volta import amostra

alfa_barra = agenda_linear()
rede = RedePlano()
rede.load_state_dict(torch.load("plano.pt"))
torch.manual_seed(1)
fotos = (750, 500, 250, 100, 0)
novos, guardadas = amostra(rede, (2000, 2), alfa_barra,
                           fotos=fotos)
sem, _ = amostra(rede, (2000, 2), alfa_barra, com_ruido=False)


def distancia(de, para):
    """A distância média de cada ponto de `de` ao ponto de
    `para` mais perto dele."""
    return torch.cdist(de, para).min(dim=1).values.mean()


dados = rocambole(10000)
outros = rocambole(2000, semente=1)
grupos = {"ruído puro": guardadas[1000],
          "outro rocambole": outros,
          "gerados": novos,
          "gerados sem ruído novo": sem}
print("                         perto  cobertura")
for nome, p in grupos.items():
    print(f"{nome:23s} {distancia(p, dados):6.3f} "
          f"{distancia(dados, p):10.3f}")

fig, eixos = plt.subplots(1, 6, figsize=(12, 2.3))
for ax, t in zip(eixos, (1000, *fotos)):
    p = guardadas[t]
    ax.scatter(p[:, 0], p[:, 1], s=1)
    ax.set_title(f"t = {t}")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.savefig("volta_plano.png", dpi=300)

fig, eixos = plt.subplots(1, 2, figsize=(7, 3.5))
for ax, p, titulo in ((eixos[0], novos, "com o ruído novo"),
                      (eixos[1], sem, "sem o ruído novo")):
    ax.scatter(dados[:, 0], dados[:, 1], s=1, color="0.8")
    ax.scatter(p[:, 0], p[:, 1], s=1)
    ax.set_title(titulo)
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.savefig("gerados_plano.png", dpi=300)
