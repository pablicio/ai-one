import torch

from capivara.difusao import (agenda_linear, betas_de, passo,
                              para_difusao)
from capivara.sprites import carrega, rgba

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
espada = para_difusao(img[18:19])
bolsa = para_difusao(img[3:4])
betas = betas_de(agenda_linear())

torch.manual_seed(0)
print("passo   espada: média  desvio    bolsa: média  desvio")
x, y = espada, bolsa
for t in range(1, 1001):
    x, y = passo(x, betas[t - 1]), passo(y, betas[t - 1])
    if t in (1, 10, 100, 250, 500, 1000):
        print(f"{t:5d} {x.mean():14.2f} {x.std():7.2f} "
              f"{y.mean():14.2f} {y.std():7.2f}")
