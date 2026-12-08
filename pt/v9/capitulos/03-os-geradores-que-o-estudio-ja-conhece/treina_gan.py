import time

import torch
import torch.nn.functional as F

from capivara.gan import Discriminador, Gerador
from capivara.sprites import carrega, grade, rgba

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
G, D = Gerador(), Discriminador()
betas = (0.5, 0.999)
opt_g = torch.optim.Adam(G.parameters(), 2e-4, betas=betas)
opt_d = torch.optim.Adam(D.parameters(), 2e-4, betas=betas)
um, zero = torch.ones(64), torch.zeros(64)
bce = F.binary_cross_entropy_with_logits
inicio = time.time()
for epoca in range(1, 21):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x) - 63, 64):
        real = x[ordem[i:i + 64]]
        falso = G(torch.randn(64, G.z))
        perda_d = (bce(D(real), um)
                   + bce(D(falso.detach()), zero))
        opt_d.zero_grad()
        perda_d.backward()
        opt_d.step()
        perda_g = bce(D(falso), um)
        opt_g.zero_grad()
        perda_g.backward()
        opt_g.step()
    if epoca % 5 == 0:
        print(f"época {epoca:2d}: D {perda_d.item():.2f}, "
              f"G {perda_g.item():.2f}")
print(f"treino: {time.time() - inicio:.0f} s")
torch.save(G.state_dict(), "gan.pt")
torch.manual_seed(1)
grade(G.amostra(16).numpy(), "confete.png")
