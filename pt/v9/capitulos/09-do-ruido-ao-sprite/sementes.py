import torch

from capivara.difusao import agenda_cosseno
from capivara.gera import gera
from capivara.unet import UNet

rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
alfa_barra = agenda_cosseno()
a, _ = gera(rede, 2, alfa_barra, semente=7)
b, _ = gera(rede, 2, alfa_barra, semente=7)
c, _ = gera(rede, 2, alfa_barra, semente=8)
print(f"semente 7 duas vezes: diferença máxima "
      f"{(a - b).abs().max():.4f}")
print(f"semente 7 contra 8: diferença média "
      f"{(a - c).abs().mean():.4f}")
