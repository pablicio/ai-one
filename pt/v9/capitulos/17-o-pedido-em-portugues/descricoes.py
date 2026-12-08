import numpy as np

from capivara.pedido_texto import carrega_rede, gera_descritos
from capivara.sprites import carrega, grade, rgba

_, _, paleta = carrega()
rede = carrega_rede()
novas = ["machado de fogo raro", "escudo de gelo raro",
         "bolsa de ouro rara", "ferradura de gelo rara",
         "espada de madeira comum"]
fileiras = [gera_descritos(rede, [f] * 6, paleta, escala=5.0,
                           semente=1) for f in novas]
grade(rgba(np.concatenate(fileiras), paleta), "descricoes.png",
      colunas=6, zoom=7)
