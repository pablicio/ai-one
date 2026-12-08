import matplotlib.pyplot as plt
import torch

from capivara.sprites import carrega, rgba
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
vq = VQVAE()
vq.load_state_dict(torch.load("vqvae.pt"))
with torch.no_grad():
    _, codigos = vq.quantiza(vq.cod(x))
print("a espada 18, em verbetes:")
for linha in codigos[18]:
    print(" ".join(f"{c:2d}" for c in linha.tolist()))
uso = torch.bincount(codigos.flatten(), minlength=64)
print(f"verbetes usados: {(uso > 0).sum().item()} de 64")
fracao = uso.max().item() / uso.sum().item()
print(f"o mais usado: {fracao:.0%} das casas")
fig, ax = plt.subplots(figsize=(6, 2.8))
ax.bar(range(64), uso.numpy())
ax.set_yscale("log")
ax.set_xlabel("verbete")
ax.set_ylabel("casas que o usam")
fig.tight_layout()
fig.savefig("verbetes.png", dpi=300)
