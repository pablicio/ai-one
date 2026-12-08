import matplotlib.pyplot as plt
import torch

from capivara.difusao import agenda_linear
from capivara.equacao import passo_determinista
from capivara.equacao import passo_estocastico
from capivara.plano import RedePlano, rocambole

alfa_barra = agenda_linear()
rede = RedePlano()
rede.load_state_dict(torch.load("plano.pt"))
rede.eval()
torch.manual_seed(2)
partida = torch.randn(5, 2)

x, y = partida, partida
com, sem = [x], [y]
for t in range(1000, 0, -1):
    x = passo_estocastico(rede, x, t, t - 1, alfa_barra)
    y = passo_determinista(rede, y, t, t - 1, alfa_barra)
    com.append(x)
    sem.append(y)
distancia = ((x - y) ** 2).sum(dim=1).sqrt().mean()
print(f"mesma partida, chegadas a {distancia:.2f} em média")

dados = rocambole(10000)
fig, eixos = plt.subplots(1, 2, figsize=(7, 3.6))
for ax, nome, c in ((eixos[0], "estocástica", com),
                    (eixos[1], "determinística", sem)):
    c = torch.stack(c)                       # (1001, 5, 2)
    ax.scatter(dados[:, 0], dados[:, 1], s=1, color="0.85")
    for k in range(5):
        ax.plot(c[:, k, 0], c[:, k, 1], linewidth=0.5)
    ax.scatter(c[0, :, 0], c[0, :, 1], s=12, color="black")
    ax.scatter(c[-1, :, 0], c[-1, :, 1], s=30, marker="x",
               color="black")
    ax.set_title(nome)
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.savefig("trajetorias.png", dpi=300)
