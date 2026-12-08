import matplotlib.pyplot as plt
import torch

from capivara.difusao import agenda_linear
from capivara.plano import RedePlano, rocambole

alfa_barra = agenda_linear()
rede = RedePlano()
rede.load_state_dict(torch.load("plano.pt"))
rede.eval()


@torch.no_grad()
def score(x, t):
    """O ruído previsto pela rede do cap. 7, virado score."""
    passos = torch.full((len(x),), t)
    return -rede(x, passos) / (1 - alfa_barra[t]) ** 0.5


@torch.no_grad()
def recozido(x, niveis, por_nivel=80, tamanho=0.1):
    for t in niveis:
        passo = tamanho * (1 - alfa_barra[t])
        for _ in range(por_nivel):
            ruido = torch.randn_like(x)
            x = x + passo / 2 * score(x, t)
            x = x + passo ** 0.5 * ruido
    return x


torch.manual_seed(1)
niveis = [*range(1000, 0, -50), 20, 10, 5, 2, 1]
pontos = recozido(torch.randn(2000, 2), niveis)
dados = rocambole(10000)
perto = torch.cdist(pontos, dados).min(dim=1).values.mean()
cobre = torch.cdist(dados, pontos).min(dim=1).values.mean()
print(f"perto {perto:.3f}, cobertura {cobre:.3f}")

fig, ax = plt.subplots(figsize=(5, 5))
ax.scatter(dados[:, 0], dados[:, 1], s=1, color="0.8")
ax.scatter(pontos[:, 0], pontos[:, 1], s=1)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig("langevin_plano.png", dpi=300)
