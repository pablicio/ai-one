import sys

import torch

from capivara.sprites import carrega, rgba
from capivara.vqvae import VQVAE

reaproveita = "--reaproveita" in sys.argv
torch.manual_seed(0)
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
alvo = torch.tensor(indices).long()
modelo = VQVAE()
opt = torch.optim.Adam(modelo.parameters(), lr=2e-3)
for epoca in range(1, 13):
    uso = torch.zeros(64)
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 64):
        j = ordem[i:i + 64]
        perda, erro, codigos = modelo.perda(x[j], alvo[j])
        opt.zero_grad()
        perda.backward()
        opt.step()
        uso += torch.bincount(codigos.flatten(), minlength=64)
    mortos = (uso == 0).nonzero().flatten()
    if reaproveita and len(mortos) > 0:
        with torch.no_grad():
            z = modelo.cod(x[j]).permute(0, 2, 3, 1)
            z = z.reshape(-1, 16)
            sorteio = torch.randint(len(z), (len(mortos),))
            modelo.dicionario.weight[mortos] = z[sorteio]
    if epoca % 3 == 0:
        print(f"época {epoca:2d}: erro {erro.item():5.1f}, "
              f"verbetes mortos {len(mortos):2d}")
if reaproveita:
    torch.save(modelo.state_dict(), "vqvae.pt")
