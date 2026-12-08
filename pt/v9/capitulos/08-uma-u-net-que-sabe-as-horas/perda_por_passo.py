import torch

from capivara.difusao import (agenda_cosseno, para_difusao,
                              pula)
from capivara.sprites import carrega, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
x = para_difusao(torch.tensor(rgba(indices[:1300], paleta)))
alfa_barra = agenda_cosseno()
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))
rede.eval()
torch.manual_seed(6)
print("passos       perda média")
for de, ate in ((1, 10), (10, 100), (100, 300), (300, 600),
                (600, 1000)):
    t = torch.randint(de, ate + 1, (len(x),))
    ruido = torch.randn_like(x)
    with torch.no_grad():
        previsto = rede(pula(x, t, alfa_barra, ruido), t)
    perda = ((previsto - ruido) ** 2).mean()
    print(f"{de:4d} a {ate:4d} {perda:12.4f}")
