import torch

from capivara.avalia import frechet, treina_classificador
from capivara.compressor import Compressor
from capivara.ddim import passo_ddim
from capivara.difusao import agenda_cosseno
from capivara.sprites import carrega, grade, rgba
from capivara.unet import UNet
from dados.retratos import retratos

_, _, paleta = carrega()
indices, cabelos = retratos(2000)
img = torch.tensor(rgba(indices, paleta))
comp = Compressor()
comp.load_state_dict(torch.load("compressor.pt"))
rede = UNet()
rede.load_state_dict(torch.load("unet_latente.pt"))
rede.eval()
alfa_barra = agenda_cosseno()


@torch.no_grad()
def gera_codigos(n, passos=50, semente=0):
    """Os pulos do capítulo 11, no formato do código."""
    torch.manual_seed(semente)
    z = torch.randn(n, 4, 16, 16)
    agenda = torch.linspace(1000, 0, passos + 1)
    agenda = agenda.round().long()
    agenda = agenda.tolist()
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = rede(z, torch.full((n,), t))
        z = passo_ddim(z, t, t_ant, previsto, alfa_barra,
                       eta=1.0)
    return z


novos = comp.descomprime(gera_codigos(1000)).numpy()
grade(rgba(novos[:16], paleta), "retratos_gerados.png", zoom=4)

y = torch.tensor(cabelos)
classificador = treina_classificador(img, y)
real = classificador.caracteristicas(img[:1000])
with torch.no_grad():
    de_volta = comp.descomprime(comp.comprime(img[1000:]))
    de_volta = rgba(de_volta.numpy(), paleta)
grupos = {"a outra metade": img[1000:],
          "comprimidos e de volta": de_volta,
          "gerados no código": rgba(novos, paleta)}
for nome, g in grupos.items():
    g = torch.as_tensor(g)
    f = frechet(real, classificador.caracteristicas(g))
    print(f"{nome:24s} Fréchet {f:7.3f}")
