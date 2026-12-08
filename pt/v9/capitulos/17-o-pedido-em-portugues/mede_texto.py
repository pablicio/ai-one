import numpy as np
import torch

from capivara.avalia import treina_classificador
from capivara.pedido_texto import carrega_rede, gera_descritos
from capivara.sprites import CLASSES, carrega, rgba

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
rede = carrega_rede()
frases = ["machado de ferro comum", "machado de fogo raro",
          "escudo de gelo raro", "bolsa de ouro rara",
          "ferradura de gelo rara", "espada de madeira comum"]
print("descrição                atendidos: escala 2  escala 5")
for frase in frases:
    alvo = CLASSES.index(frase.split()[0])
    certos = []
    for escala in (2.0, 5.0):
        idx = gera_descritos(rede, [frase] * 16, paleta,
                             escala, semente=1)
        img = torch.tensor(rgba(idx, paleta))
        vistos = classificador(img).argmax(1)
        certos.append((vistos == alvo).float().mean())
    a, b = certos
    print(f"{frase:24s} {a:18.0%} {b:9.0%}")

VERMELHO = (11, 12)              # vermelho escuro e vermelho
print("descrição                pixels vermelhos")
for frase in frases[:2]:
    idx = gera_descritos(rede, [frase] * 32, paleta, 5.0,
                         semente=2)
    pintado = idx > 0
    vermelho = np.isin(idx, VERMELHO) & pintado
    fracao = vermelho.sum() / pintado.sum()
    print(f"{frase:24s} {fracao:16.1%}")
