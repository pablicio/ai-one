import time

import torch

from capivara.compressor import Compressor
from capivara.sprites import carrega, grade, rgba
from dados.retratos import retratos

_, _, paleta = carrega()
indices, cabelos = retratos(2000)
x = torch.tensor(rgba(indices, paleta))
alvo = torch.tensor(indices)
grade(rgba(indices[:16], paleta), "retratos.png", zoom=4)
torch.manual_seed(0)
comp = Compressor()
opt = torch.optim.Adam(comp.parameters(), lr=2e-3)
inicio = time.time()
for epoca in range(15):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 64):
        j = ordem[i:i + 64]
        perda = comp.perda(x[j], alvo[j])
        opt.zero_grad()
        perda.backward()
        opt.step()
print(f"treino: {time.time() - inicio:.0f} s")
with torch.no_grad():
    codigos = comp.cod(x)
    # três desvios: o código cabe quase todo em -1..1
    comp.escala.fill_(3 * codigos.std().item())
    de_volta = comp.descomprime(comp.comprime(x))
certos = (de_volta == alvo).float().mean()
print(f"números: {x[0].numel()} -> {codigos[0].numel()}")
print(f"pixels com a cor certa na volta: {certos:.1%}")
dentro = (comp.comprime(x).abs() <= 1).float().mean()
print(f"código entre -1 e 1: {dentro:.1%}")
torch.save(comp.state_dict(), "compressor.pt")
