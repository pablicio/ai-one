import torch

from capivara.difusao import agenda_cosseno, de_difusao
from capivara.sprites import grade
from capivara.unet import UNet
from capivara.volta import desfaz_passo

alfa_barra = agenda_cosseno()
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
rede.eval()
torch.manual_seed(5)
x = torch.randn(8, 4, 32, 32)
print("passo  média de x  maior |palpite|")
for t in range(1000, 0, -1):
    with torch.no_grad():
        previsto = rede(x, torch.full((8,), t))
    if t in (1000, 990, 950, 900, 500, 100, 1):
        a = alfa_barra[t]
        palpite = (x - (1 - a) ** 0.5 * previsto) / a ** 0.5
        print(f"{t:5d} {x.mean():11.2f} "
              f"{palpite.abs().max():16.1f}")
    x = desfaz_passo(x, t, previsto, alfa_barra)
grade(de_difusao(x).numpy(), "volta_ingenua.png")
