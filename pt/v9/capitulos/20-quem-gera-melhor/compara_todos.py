import time

import numpy as np
import torch

from capivara.avalia import frechet, treina_classificador
from capivara.compara import parecido, precisao_cobertura
from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.escritor import Escritor
from capivara.estilo import GeradorEstilo
from capivara.gan import Gerador
from capivara.grades import desenha
from capivara.orienta import Orientada
from capivara.paleta import quantiza
from capivara.sprites import carrega, grade, rgba
from capivara.unet import UNet
from capivara.unet_classe import UNetClasse
from capivara.vae import VAE
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
real = classificador.caracteristicas(img[:1300])
N = 512
pedidos = torch.arange(6).repeat(N // 6 + 1)[:N]


def carregado(rede, arquivo):
    rede.load_state_dict(torch.load(arquivo))
    return rede.eval()


vae = carregado(VAE(), "vae.pt")
gan = carregado(Gerador(), "gan.pt")
vq, escritor = carregado(VQVAE(), "vqvae.pt"), Escritor()
carregado(escritor, "escritor.pt")
unet = carregado(UNet(), "unet.pt")
classe = carregado(UNetClasse(), "unet_classe.pt")
estilo = carregado(GeradorEstilo(), "estilo_r1.pt")
alfa_barra = agenda_cosseno()

geradores = {
    "VAE": lambda n: vae.amostra(n),
    "DCGAN": lambda n: gan.amostra(n),
    "estilo+R1": lambda n: estilo(torch.randn(n, estilo.d)),
    "escritor": lambda n: torch.tensor(rgba(desenha(
        vq, escritor.escreve(pedidos[:n])).numpy(), paleta)),
    "difusão": lambda n: de_difusao(gera_ddim(
        unet, n, alfa_barra, 50, eta=1.0)),
    "dif.+classe": lambda n: de_difusao(gera_ddim(
        Orientada(classe, pedidos[:n], 2.5), n, alfa_barra, 50,
        eta=1.0)),
}
print("modelo      Fréchet prec.  cob. parecido"
      " cópias s/sprite")
amostras = []
for nome, gera in geradores.items():
    torch.manual_seed(7)
    inicio = time.time()
    with torch.no_grad():
        crus = gera(N).numpy()
    segundos = (time.time() - inicio) / N
    idx = quantiza(crus, paleta)              # todos na paleta
    feitos = torch.tensor(rgba(idx, paleta))
    deles = classificador.caracteristicas(feitos)
    f = frechet(real, deles)
    p, c = precisao_cobertura(real, deles)
    perto, copias = parecido(idx, indices)
    print(f"{nome:11s} {f:7.0f} {p:5.0%} {c:5.0%} "
          f"{perto:8.0%} {copias:6d} {segundos:8.3f}")
    amostras.append(idx[:8])
grade(rgba(np.concatenate(amostras), paleta), "todos.png")
