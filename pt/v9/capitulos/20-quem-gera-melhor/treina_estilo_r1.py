import torch
import torch.nn.functional as F

from capivara.estavel import perda_d
from capivara.estilo import GeradorEstilo
from capivara.gan import Discriminador
from capivara.sprites import carrega, rgba

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
G, D = GeradorEstilo(), Discriminador()
betas = (0.5, 0.999)
opt_g = torch.optim.Adam(G.parameters(), 2e-4, betas=betas)
opt_d = torch.optim.Adam(D.parameters(), 2e-4, betas=betas)
for epoca in range(40):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x) - 63, 64):
        real = x[ordem[i:i + 64]]
        falso = G(torch.randn(64, G.d))
        perda = perda_d(D, real, falso.detach(), gama=1.0)
        opt_d.zero_grad()
        perda.backward()
        opt_d.step()
        bce = F.binary_cross_entropy_with_logits
        perda_g = bce(D(falso), torch.ones(64))
        opt_g.zero_grad()
        perda_g.backward()
        opt_g.step()
torch.save(G.state_dict(), "estilo_r1.pt")
