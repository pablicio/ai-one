import numpy as np
import torch

from capivara.paleta import (distintas, fora_da_paleta,
                             meio_transparentes, quantiza)
from capivara.sprites import carrega, grade, rgba
from capivara.vae import VAE

indices, classes, paleta = carrega()
vae = VAE()
vae.load_state_dict(torch.load("vae.pt"))
torch.manual_seed(1)
antes = vae.amostra(8).numpy()
depois = rgba(quantiza(antes, paleta), paleta)
for nome, img in (("antes", antes), ("depois", depois)):
    print(f"{nome:6s} {distintas(img):4d} cores, "
          f"{fora_da_paleta(img, paleta):3.0%} fora, "
          f"{meio_transparentes(img):4.1%} meio transparentes")
grade(np.concatenate([antes, depois]), "mancha.png")
