import copy
import time

import torch

from capivara.difusao import (agenda_cosseno, para_difusao,
                              pula)
from capivara.sprites import carrega, rgba
from capivara.unet_classe import VAZIA, UNetClasse

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = para_difusao(torch.tensor(rgba(indices, paleta)))
y = torch.tensor(classes)
alfa_barra = agenda_cosseno()
rede = UNetClasse()
media = copy.deepcopy(rede)
opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
perdas, inicio = [], time.time()
for epoca in range(1, 61):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 64):
        j = ordem[i:i + 64]
        x0, classe = x[j], y[j].clone()
        sem = torch.rand(len(j)) < 0.1     # 10% sem pedido
        classe[sem] = VAZIA
        t = torch.randint(1, 1001, (len(j),))
        ruido = torch.randn_like(x0)
        xt = pula(x0, t, alfa_barra, ruido)
        previsto = rede(xt, t, classe)
        perda = ((previsto - ruido) ** 2).mean()
        opt.zero_grad()
        perda.backward()
        opt.step()
        with torch.no_grad():
            for m, p in zip(media.parameters(),
                            rede.parameters()):
                m.mul_(0.995).add_(p, alpha=0.005)
        perdas.append(perda.item())
    if epoca % 20 == 0:
        ultima = sum(perdas[-41:]) / 41
        print(f"época {epoca:2d}: perda média {ultima:.4f}")
print(f"treino: {(time.time() - inicio) / 60:.0f} min")
torch.save(media.state_dict(), "unet_classe.pt")
