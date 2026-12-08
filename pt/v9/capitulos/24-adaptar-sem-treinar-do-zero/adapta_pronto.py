import matplotlib.pyplot as plt
import numpy as np
import torch
from diffusers import DPMSolverMultistepScheduler

from capivara.adapta import amplia, reduz, refina_pronto
from capivara.completa import esboco, refina
from capivara.difusao import agenda_cosseno, para_difusao
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.paleta import soltos
from capivara.pronto import pecas
from capivara.sprites import carrega, rgba
from capivara.unet_classe import UNetClasse

indices, classes, paleta = carrega()
modelo = pecas()
tok, texto, unet, vae, pndm = modelo

dpm = DPMSolverMultistepScheduler.from_config(pndm.config)
rascunho = esboco(indices[2400], paleta)            # uma poção
desenho = rgba(rascunho[None], paleta)
pedido = ("a pixel art potion bottle, game item, "
          "white background")
paineis = {"esboço": desenho[0]}
resultados = {}
for forca in (0.6, 0.8):
    img = refina_pronto((tok, texto, unet, vae, dpm),
                        amplia(desenho[0]), pedido, forca, 10)
    paineis[f"pronto, força {forca}"] = img[0].numpy()
    resultados[f"pronto {forca}"] = reduz(img, paleta)

proprio = UNetClasse()
proprio.load_state_dict(torch.load("unet_classe.pt"))
x0 = para_difusao(torch.tensor(desenho))
torch.manual_seed(0)
pocao = Orientada(proprio, torch.tensor([2]), 2.0)
x = refina(pocao, x0, 300, agenda_cosseno())
resultados["próprio"] = na_paleta(x, paleta)[0]
for nome in ("pronto 0.8", "próprio"):
    paineis[nome] = rgba(resultados[nome][None], paleta)[0]

print("modelo      silhueta  cores  soltos")
for nome, idx in resultados.items():
    forma = ((idx > 0) == (rascunho > 0)).mean()
    cores = len(np.unique(idx))
    s = soltos(idx[None])
    print(f"{nome:10s} {forma:9.0%} {cores:6d} {s:7.1%}")

fig, eixos = plt.subplots(1, 5, figsize=(10, 2.5))
for ax, (titulo, img) in zip(eixos, paineis.items()):
    ax.imshow(img.transpose(1, 2, 0), interpolation="nearest")
    ax.set_title(titulo, fontsize=13)
    ax.axis("off")
fig.tight_layout()
fig.savefig("adapta.png", dpi=300)
