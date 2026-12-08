import torch

from capivara.avalia import frechet, treina_classificador
from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.sprites import carrega, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
real = classificador.caracteristicas(img[:1300])
rede = UNet()
rede.load_state_dict(torch.load("unet.pt"))


def mede(passos, eta):
    x = gera_ddim(rede, 256, agenda_cosseno(), passos,
                  semente=4, eta=eta)
    idx = na_paleta(x, paleta)
    gerados = torch.tensor(rgba(idx, paleta))
    deles = classificador.caracteristicas(gerados)
    return frechet(real, deles)


print("passos   Fréchet, eta 0   Fréchet, eta 1")
for passos in (100, 50, 20, 10):
    print(f"{passos:6d} {mede(passos, 0.0):16.0f} "
          f"{mede(passos, 1.0):16.0f}")
