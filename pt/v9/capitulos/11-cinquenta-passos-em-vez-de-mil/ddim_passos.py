import time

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
alfa_barra = agenda_cosseno()
fileiras = []
for passos in (1000, 100, 50, 20, 10):
    inicio = time.time()
    x = gera_ddim(rede, 8, alfa_barra, passos, semente=3)
    segundos = time.time() - inicio
    print(f"{passos:4d} passos: {segundos:5.1f} s")
    fileiras.append(rgba(na_paleta(x, paleta), paleta))
grade(np.concatenate(fileiras), "ddim_passos.png")
