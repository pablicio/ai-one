import numpy as np
from PIL import Image

from capivara.procedencia import grava, impressao, le
from capivara.procedencia import procura, registra
from capivara.sprites import carrega

_, _, paleta = carrega()
gerados = np.load("concorrentes.npz")["difusão"]
pesos = impressao(open("unet_classe.pt", "rb").read())
for k in (2, 8, 14):                         # três poções
    meta = {"modelo": "difusão com classe", "pesos": pesos,
            "semente": 25, "pedido": "pocao", "sprite": k,
            "dados": "sprites da Nina, 2019-2026, carta de "
                     "15/02/2026", "data": "2026-06-02"}
    registra("registro", gerados[k], paleta, meta)

grava(gerados[8], paleta, "pocao.png",
      {"modelo": "difusão com classe", "pesos": pesos})
volta, meta = le("pocao.png")
print("1. no PNG:", sorted(meta))
print("   pixels iguais:", (volta == gerados[8]).all())

Image.open("pocao.png").save("pocao_copiada.png")
volta, meta = le("pocao_copiada.png")
print("2. depois de outro programa salvar:", meta)
linha, quanto = procura("registro", volta)
print(f"   no registro: sprite {linha['sprite']}, "
      f"semente {linha['semente']} ({quanto:.0%})")

ajustada = volta.copy()
ajustada[12:14, 14:16] = 1                    # a Nina retoca
linha, quanto = procura("registro", ajustada)
print(f"3. retocada: sprite {linha['sprite']} ({quanto:.1%})")
