import torch

from capivara.paleta import distintas, meio_transparentes
from capivara.sprites import carrega, rgba
from capivara.vae import VAE

indices, classes, paleta = carrega()
real = rgba(indices[:16], paleta)
vae = VAE()
vae.load_state_dict(torch.load("vae.pt"))
torch.manual_seed(1)
amostra = vae.amostra(16).numpy()
for nome, img in (("Nina", real), ("VAE", amostra)):
    print(f"{nome:5s} {distintas(img):5d} cores, "
          f"{meio_transparentes(img):5.1%} meio transparentes")
