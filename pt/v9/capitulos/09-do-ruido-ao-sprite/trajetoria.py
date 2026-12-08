import torch

from capivara.difusao import agenda_cosseno, de_difusao
from capivara.gera import gera
from capivara.sprites import grade
from capivara.unet import UNet

rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
passos = (1000, 800, 600, 400, 300, 200, 100, 1)
_, fotos = gera(rede, 1, agenda_cosseno(), semente=11,
                fotos=passos)
xs = [fotos[t][0] for t in passos]
palpites = [fotos[t][1] for t in passos]
img = de_difusao(torch.cat(xs + palpites)).numpy()
grade(img, "trajetoria.png", colunas=8)
