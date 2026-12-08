import time

import torch

from capivara.escritor import Escritor
from capivara.grades import desenha
from capivara.sprites import carrega, grade, rgba
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
vq, escritor = VQVAE(), Escritor()
vq.load_state_dict(torch.load("vqvae.pt"))
escritor.load_state_dict(torch.load("escritor.pt"))


def pinta(codigos, caminho):
    img = rgba(desenha(vq, codigos).numpy(), paleta)
    grade(img, caminho)


torch.manual_seed(3)
pedidos = torch.arange(6).repeat_interleave(8)   # 8 de cada
inicio = time.time()
codigos = escritor.escreve(pedidos)
segundos = time.time() - inicio
print(f"{len(pedidos)} sprites em {segundos:.1f} s")
pinta(codigos, "escritos.png")

escudos = torch.full((8,), 3)
fileiras = [escritor.escreve(escudos, t)
            for t in (0.7, 1.0, 1.4)]
pinta(torch.cat(fileiras), "temperatura.png")
