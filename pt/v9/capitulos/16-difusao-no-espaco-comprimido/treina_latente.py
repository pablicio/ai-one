import copy
import time

import torch

from capivara.compressor import Compressor
from capivara.difusao import agenda_cosseno, pula
from capivara.sprites import carrega, rgba
from capivara.unet import UNet
from dados.retratos import retratos

_, _, paleta = carrega()
indices, _ = retratos(2000)
comp = Compressor()
comp.load_state_dict(torch.load("compressor.pt"))
with torch.no_grad():
    z = comp.comprime(torch.tensor(rgba(indices, paleta)))
alfa_barra = agenda_cosseno()
torch.manual_seed(0)
rede = UNet()                       # a mesma do capítulo 8
media = copy.deepcopy(rede)
opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
inicio = time.time()
for epoca in range(1, 61):
    ordem = torch.randperm(len(z))
    for i in range(0, len(z), 64):
        z0 = z[ordem[i:i + 64]]
        t = torch.randint(1, 1001, (len(z0),))
        ruido = torch.randn_like(z0)
        perda = ((rede(pula(z0, t, alfa_barra, ruido), t)
                  - ruido) ** 2).mean()
        opt.zero_grad()
        perda.backward()
        opt.step()
        with torch.no_grad():
            for m, p in zip(media.parameters(),
                            rede.parameters()):
                m.mul_(0.995).add_(p, alpha=0.005)
    if epoca % 20 == 0:
        print(f"época {epoca}: perda {perda.item():.4f}")
minutos = (time.time() - inicio) / 60
print(f"treino: {minutos:.1f} min")
torch.save(media.state_dict(), "unet_latente.pt")
