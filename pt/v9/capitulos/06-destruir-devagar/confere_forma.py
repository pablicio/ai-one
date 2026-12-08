import torch

from capivara.difusao import (agenda_linear, betas_de, passo,
                              pula)

alfa_barra = agenda_linear()
betas = betas_de(alfa_barra)
torch.manual_seed(0)
x0 = torch.full((20000,), 0.6)     # um pixel, 20 mil vezes
x = x0.clone()
print("passo      um a um          forma fechada")
print("        média  desvio      média  desvio")
for t in range(1, 1001):
    x = passo(x, betas[t - 1])
    if t in (10, 100, 500, 1000):
        y = pula(x0, t, alfa_barra)
        print(f"{t:5d} {x.mean():7.3f} {x.std():7.3f} "
              f"{y.mean():10.3f} {y.std():7.3f}")
