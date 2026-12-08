import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.sprites import carrega, grade, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
fileiras = []
for eta in (0.0, 0.5, 1.0):
    x = gera_ddim(rede, 8, agenda_cosseno(), 50, semente=3,
                  eta=eta)
    fileiras.append(rgba(na_paleta(x, paleta), paleta))
grade(np.concatenate(fileiras), "ddim_eta.png")
