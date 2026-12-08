import copy
import time

import matplotlib.pyplot as plt
import torch

from capivara.difusao import (agenda_cosseno, para_difusao,
                              pula)
from capivara.sprites import carrega, rgba
from capivara.unet import UNet

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = para_difusao(torch.tensor(rgba(indices, paleta)))
alfa_barra = agenda_cosseno()
rede = UNet()
media = copy.deepcopy(rede)        # a média móvel dos pesos
opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
perdas, inicio = [], time.time()
for epoca in range(1, 61):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 64):
        x0 = x[ordem[i:i + 64]]
        t = torch.randint(1, 1001, (len(x0),))
        ruido = torch.randn_like(x0)
        xt = pula(x0, t, alfa_barra, ruido)
        perda = ((rede(xt, t) - ruido) ** 2).mean()
        opt.zero_grad()
        perda.backward()
        opt.step()
        with torch.no_grad():
            for m, p in zip(media.parameters(),
                            rede.parameters()):
                m.mul_(0.995).add_(p, alpha=0.005)
        perdas.append(perda.item())
    if epoca % 10 == 0:
        ultima = sum(perdas[-41:]) / 41
        print(f"época {epoca:2d}: perda média {ultima:.4f}")
print(f"treino: {(time.time() - inicio) / 60:.0f} min")
torch.save(media.state_dict(), "unet.pt")

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(perdas, linewidth=0.4)
ax.set_yscale("log")
ax.set_xlabel("lote")
ax.set_ylabel("perda")
fig.tight_layout()
fig.savefig("perda_unet.png", dpi=300)
