import torch

from capivara.difusao import (agenda_cosseno, de_difusao,
                              para_difusao, pula)
from capivara.sprites import carrega, grade, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices[2400:2404], paleta))
x0 = para_difusao(img)
alfa_barra = agenda_cosseno()
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
rede.eval()
torch.manual_seed(7)
fileiras = []
for t in (100, 300, 500, 800):
    passos = torch.full((4,), t)
    xt = pula(x0, passos, alfa_barra)
    with torch.no_grad():
        previsto = rede(xt, passos)
    a = alfa_barra[t]
    palpite = (xt - (1 - a) ** 0.5 * previsto) / a ** 0.5
    fileiras += [xt, palpite]
grade(de_difusao(torch.cat(fileiras)).numpy(), "palpites.png",
      colunas=8)
