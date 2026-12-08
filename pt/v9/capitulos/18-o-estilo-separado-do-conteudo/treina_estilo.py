import time

import torch
import torch.nn.functional as F

from capivara.estilo import ANDARES, GeradorEstilo
from capivara.gan import Discriminador
from capivara.sprites import carrega, rgba

torch.manual_seed(0)
indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
G, D = GeradorEstilo(), Discriminador()
betas = (0.5, 0.999)
opt_g = torch.optim.Adam(G.parameters(), 2e-4, betas=betas)
opt_d = torch.optim.Adam(D.parameters(), 2e-4, betas=betas)
um, zero = torch.ones(64), torch.zeros(64)
bce = F.binary_cross_entropy_with_logits


def estilos_misturados(n):
    """Dois estilos por sprite, trocados num andar sorteado."""
    w1 = G.mapeamento(torch.randn(n, G.d))
    w2 = G.mapeamento(torch.randn(n, G.d))
    corte = torch.randint(1, ANDARES, (n, 1, 1))
    andar = torch.arange(ANDARES)[None, :, None]
    return torch.where(andar < corte, w1[:, None], w2[:, None])


inicio = time.time()
for epoca in range(1, 31):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x) - 63, 64):
        real = x[ordem[i:i + 64]]
        falso = G.desenha(estilos_misturados(64))
        perda_d = (bce(D(real), um)
                   + bce(D(falso.detach()), zero))
        opt_d.zero_grad()
        perda_d.backward()
        opt_d.step()
        perda_g = bce(D(falso), um)
        opt_g.zero_grad()
        perda_g.backward()
        opt_g.step()
    if epoca % 10 == 0:
        print(f"época {epoca:2d}: D {perda_d.item():.2f}, "
              f"G {perda_g.item():.2f}")
print(f"treino: {time.time() - inicio:.0f} s")
torch.save(G.state_dict(), "estilo.pt")
