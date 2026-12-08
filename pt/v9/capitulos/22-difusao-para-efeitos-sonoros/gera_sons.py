import matplotlib.pyplot as plt
import soundfile as sf
import torch

from capivara.difusao import agenda_cosseno
from capivara.orienta import Orientada
from capivara.som import TAXA
from capivara.som_difusao import (UNetSom, gera_imagens,
                                  para_imagem, para_onda)
from dados.gerar_sons import TIPOS, sons

ondas, tipos = sons()
rede = UNetSom()
rede.load_state_dict(torch.load("unet_som.pt"))
rede.eval()
dois_de_cada = [0, 1, 200, 201, 400, 401, 600, 601]
reais = para_imagem(torch.tensor(ondas[dois_de_cada]))
fig, eixos = plt.subplots(4, 6, figsize=(9, 6))
for k, nome in enumerate(TIPOS):
    pedido = Orientada(rede, torch.full((4,), k), 2.0)
    imagens = gera_imagens(pedido, 4, agenda_cosseno(),
                           semente=k)
    novas = para_onda(imagens)
    for j in range(4):
        arquivo = f"gerado_{nome}_{j + 1}.wav"
        sf.write(arquivo, novas[j].numpy(), TAXA)
    linha = list(reais[2 * k:2 * k + 2]) + list(imagens)
    for j, img in enumerate(linha):
        eixos[k, j].imshow(img[0], origin="lower",
                           aspect="auto", vmin=-1, vmax=1)
        eixos[k, j].axis("off")
    eixos[k, 0].set_title(nome, fontsize=8, loc="left")
fig.tight_layout()
fig.savefig("sons_gerados.png", dpi=300)
print("arquivos: gerado_moeda_1.wav ... gerado_passo_4.wav")
