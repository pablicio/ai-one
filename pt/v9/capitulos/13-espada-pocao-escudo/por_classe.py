import numpy as np
import torch

from capivara.difusao import agenda_cosseno
from capivara.gera import gera, na_paleta
from capivara.sprites import carrega, grade, rgba
from capivara.unet_classe import VAZIA, Pedido, UNetClasse

indices, classes, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
fileiras = []
for classe in [*range(6), VAZIA]:
    pedido = Pedido(rede, torch.full((8,), classe))
    x, _ = gera(pedido, 8, agenda_cosseno(), semente=6)
    fileiras.append(rgba(na_paleta(x, paleta), paleta))
grade(np.concatenate(fileiras), "por_classe.png")
