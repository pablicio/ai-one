import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.sprites import carrega, grade, rgba
from capivara.unet_classe import UNetClasse

indices, classes, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
espadas = torch.zeros(8, dtype=torch.long)    # classe 0
fileiras = []
for escala in (1, 2, 3, 5, 8):
    x = gera_ddim(Orientada(rede, espadas, escala), 8,
                  agenda_cosseno(), 50, semente=8, eta=1.0)
    fileiras.append(rgba(na_paleta(x, paleta), paleta))
grade(np.concatenate(fileiras), "escalas.png")
