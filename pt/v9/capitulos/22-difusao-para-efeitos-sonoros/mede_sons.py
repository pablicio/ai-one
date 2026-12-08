import torch

from capivara.difusao import agenda_cosseno
from capivara.orienta import Orientada
from capivara.som_difusao import (UNetSom, centroide, duracao,
                                  gera_imagens, para_onda)
from dados.gerar_sons import TIPOS, sons

ondas, tipos = sons()
ondas, tipos = torch.tensor(ondas), torch.tensor(tipos)
rede = UNetSom()
rede.load_state_dict(torch.load("unet_som.pt"))
rede.eval()
print("        duração (s)      brilho (Hz)")
print("tipo     Teo  gerado     Teo  gerado")
for k, nome in enumerate(TIPOS):
    originais = ondas[tipos == k]
    pedido = Orientada(rede, torch.full((32,), k), 2.0)
    imagens = gera_imagens(pedido, 32, agenda_cosseno(),
                           semente=10 + k)
    novas = para_onda(imagens)
    d0, d1 = duracao(originais).mean(), duracao(novas).mean()
    c0 = centroide(originais).mean()
    c1 = centroide(novas).mean()
    print(f"{nome:6s} {d0:5.2f} {d1:7.2f} {c0:7.0f} {c1:7.0f}")
