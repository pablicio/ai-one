import time

import numpy as np
import torch

from capivara.difusao import agenda_cosseno, de_difusao
from capivara.gera import gera, na_paleta
from capivara.sprites import carrega, grade, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
alfa_barra = agenda_cosseno()

inicio = time.time()
x, _ = gera(rede, 16, alfa_barra, semente=5)
print(f"16 sprites juntos: {time.time() - inicio:.0f} s")
inicio = time.time()
gera(rede, 1, alfa_barra, semente=5)
print(f"um sprite sozinho: {time.time() - inicio:.0f} s")

crus = de_difusao(x).numpy()
limpos = rgba(na_paleta(x, paleta), paleta)
grade(np.concatenate([crus, limpos]), "primeiros.png")
