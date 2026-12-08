import time

import torch

from capivara.avalia import frechet, treina_classificador
from capivara.escritor import Escritor
from capivara.grades import codifica, desenha
from capivara.sprites import carrega, rgba
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
rede = treina_classificador(x, torch.tensor(classes))
real = rede.caracteristicas(x[:1300])
vq, escritor = VQVAE(), Escritor()
vq.load_state_dict(torch.load("vqvae.pt"))
escritor.load_state_dict(torch.load("escritor.pt"))
da_nina = codifica(vq, x).flatten(1)

torch.manual_seed(4)
pedidos = torch.arange(6).repeat(217)[:1300]
print("temperatura  Fréchet  atendidos  cópias")
for t in (0.7, 1.0, 1.4):
    codigos = escritor.escreve(pedidos, t)
    indices = desenha(vq, codigos).numpy()
    img = torch.tensor(rgba(indices, paleta))
    f = frechet(real, rede.caracteristicas(img))
    certos = (rede(img).argmax(1) == pedidos).float().mean()
    iguais = codigos.flatten(1)[:, None] == da_nina[None]
    copias = iguais.all(2).any(1).float().mean()
    print(f"{t:11.1f} {f:8.1f} {certos:10.1%} "
          f"{copias:7.1%}")

inicio = time.time()
escritor.escreve(torch.tensor([0]))
print(f"um sprite sozinho: {time.time() - inicio:.2f} s")
