import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.escritor import Escritor
from capivara.gan import Gerador
from capivara.grades import desenha
from capivara.orienta import Orientada
from capivara.paleta import quantiza
from capivara.sprites import carrega
from capivara.unet_classe import UNetClasse
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
N = 60
pedidos = torch.arange(6).repeat(N // 6)   # 10 de cada classe


def carregado(rede, arquivo):
    rede.load_state_dict(torch.load(arquivo))
    return rede.eval()


gan = carregado(Gerador(), "gan.pt")
vq = carregado(VQVAE(), "vqvae.pt")
escritor = carregado(Escritor(), "escritor.pt")
classe = carregado(UNetClasse(), "unet_classe.pt")
geradores = {
    "escritor": lambda: desenha(vq, escritor.escreve(pedidos)),
    "DCGAN": lambda: quantiza(gan.amostra(N).numpy(), paleta),
    "difusão": lambda: quantiza(de_difusao(gera_ddim(
        Orientada(classe, pedidos, 2.5), N, agenda_cosseno(),
        50, eta=1.0)).numpy(), paleta),
}
concorrentes = {}
with torch.no_grad():
    for nome, gera in geradores.items():
        torch.manual_seed(25)
        concorrentes[nome] = np.asarray(gera(), dtype=np.int64)
        print(f"{nome:9s} {concorrentes[nome].shape}")
np.savez("concorrentes.npz", **concorrentes)
