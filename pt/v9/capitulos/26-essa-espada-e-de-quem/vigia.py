import matplotlib.pyplot as plt
import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.escritor import Escritor
from capivara.grades import desenha
from capivara.memoria import repeticoes, vizinhos
from capivara.orienta import Orientada
from capivara.paleta import quantiza
from capivara.sprites import carrega, cores_rgba
from capivara.unet_classe import UNetClasse
from capivara.vqvae import VQVAE

nina, _, paleta = carrega()


def carregado(rede, arquivo):
    rede.load_state_dict(torch.load(arquivo))
    return rede.eval()


vq = carregado(VQVAE(), "vqvae.pt")
escritor = carregado(Escritor(), "escritor.pt")
classe = carregado(UNetClasse(), "unet_classe.pt")
pedidos = torch.arange(6).repeat(10)          # 60 por lote
lotes = {"escritor": [], "difusão": []}
with torch.no_grad():
    for k in range(10):                       # 600 de cada
        torch.manual_seed(100 + k)
        lotes["escritor"].append(np.asarray(
            desenha(vq, escritor.escreve(pedidos))))
        x = gera_ddim(Orientada(classe, pedidos, 2.5), 60,
                      agenda_cosseno(), 50, 100 + k, eta=1.0)
        lotes["difusão"].append(
            quantiza(de_difusao(x).numpy(), paleta))

vezes = repeticoes(nina)
print(f"sprites da Nina repetidos 4 vezes ou mais: "
      f"{(vezes >= 4).mean():.1%}")
print("modelo    >=90%  >=95%  cópias  vizinho repetido 4+")
achados = {}
for nome, lote in lotes.items():
    gerados = np.concatenate(lote)
    quem, quanto = vizinhos(gerados, nina)
    perto = quanto >= 0.9
    repetido = (vezes[quem[perto]] >= 4).mean()
    muito = (quanto >= 0.95).sum()
    iguais = (quanto == 1).sum()
    print(f"{nome:9s} {perto.sum():5d} {muito:6d} {iguais:7d}"
          f"  {repetido:18.1%}")
    ordem = np.argsort(-quanto)[:4]
    achados[nome] = [(gerados[i], nina[quem[i]], quanto[i])
                     for i in ordem]

cores = cores_rgba(paleta)
fig, eixos = plt.subplots(2, 8, figsize=(8, 2.6))
casos = achados["escritor"] + achados["difusão"]
for k, (gerado, dela, quanto) in enumerate(casos):
    eixos[0, k].imshow(cores[gerado], interpolation="nearest")
    eixos[1, k].imshow(cores[dela], interpolation="nearest")
    rotulo = "escritor" if k < 4 else "difusão"
    eixos[0, k].set_title(f"{rotulo}\n{quanto:.0%}",
                          fontsize=8)
    for ax in eixos[:, k]:
        ax.set_xticks([])
        ax.set_yticks([])
eixos[0, 0].set_ylabel("gerado", fontsize=8)
eixos[1, 0].set_ylabel("da Nina", fontsize=8)
fig.tight_layout()
fig.savefig("vizinhos.png", dpi=300)
