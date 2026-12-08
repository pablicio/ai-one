import time

import torch

from capivara.sprites import carrega, rgba
from capivara.vae import VAE

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
modelo = VAE()
opt = torch.optim.Adam(modelo.parameters(), lr=2e-3)
inicio = time.time()
for epoca in range(1, 13):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 64):
        perda, erro, kl = modelo.perda(x[ordem[i:i + 64]])
        opt.zero_grad()
        perda.backward()
        opt.step()
    if epoca % 3 == 0:
        print(f"época {epoca:2d}: erro {erro.item():5.1f}, "
              f"KL {kl.item():4.1f}")
print(f"treino: {time.time() - inicio:.0f} s")
torch.save(modelo.state_dict(), "vae.pt")
