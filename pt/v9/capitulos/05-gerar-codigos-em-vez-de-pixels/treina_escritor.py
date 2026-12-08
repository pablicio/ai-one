import time

import torch
import torch.nn.functional as F

from capivara.escritor import VERBETES, Escritor
from capivara.grades import codifica
from capivara.sprites import carrega, rgba
from capivara.vqvae import VQVAE

torch.manual_seed(0)
indices, classes, paleta = carrega()
vq = VQVAE()
vq.load_state_dict(torch.load("vqvae.pt"))
grades = codifica(vq, torch.tensor(rgba(indices, paleta)))
alvo = grades.reshape(-1, 64)                  # (2600, 64)
ficha = torch.tensor(classes)[:, None] + VERBETES
entrada = torch.cat([ficha, alvo[:, :-1]], 1)  # (2600, 64)

modelo = Escritor()
n = sum(p.numel() for p in modelo.parameters())
print(f"parâmetros: {n:,}".replace(",", "."))
opt = torch.optim.AdamW(modelo.parameters(), lr=1e-3)
inicio = time.time()
for epoca in range(1, 21):
    ordem = torch.randperm(len(alvo))
    for i in range(0, len(alvo), 64):
        j = ordem[i:i + 64]
        notas = modelo(entrada[j])
        perda = F.cross_entropy(notas.reshape(-1, VERBETES),
                                alvo[j].reshape(-1))
        opt.zero_grad()
        perda.backward()
        opt.step()
    if epoca % 5 == 0:
        print(f"época {epoca:2d}: perda por verbete "
              f"{perda.item():.2f}")
print(f"treino: {time.time() - inicio:.0f} s")
torch.save(modelo.state_dict(), "escritor.pt")
