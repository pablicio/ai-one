import time

import torch

from capivara.avalia import frechet, treina_classificador
from capivara.gan import Gerador
from capivara.paleta import fora_da_paleta, quantiza, soltos
from capivara.sprites import carrega, rgba
from capivara.vae import VAE

inicio = time.time()
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
rede = treina_classificador(x, y)
acerto = (rede(x).argmax(1) == y).float().mean().item()
print(f"classificador: {acerto:.1%} de acerto nos sprites")
real = rede.caracteristicas(x[:1300])

vae, gan = VAE(), Gerador()
vae.load_state_dict(torch.load("vae.pt"))
gan.load_state_dict(torch.load("gan.pt"))
torch.manual_seed(2)
grupos = {"outra metade": x[1300:], "VAE": vae.amostra(1300),
          "DCGAN": gan.amostra(1300)}
print("              Fréchet   fora  soltos  menor classe")
for nome, a in grupos.items():
    f = frechet(real, rede.caracteristicas(a))
    fora = fora_da_paleta(a.numpy(), paleta)
    sol = soltos(quantiza(a.numpy(), paleta))
    fatia = rede(a).argmax(1).bincount(minlength=6) / len(a)
    print(f"{nome:13s} {f:7.1f} {fora:6.1%} {sol:7.2%} "
          f"{fatia.min().item():13.1%}")
print(f"tempo: {time.time() - inicio:.0f} s")
