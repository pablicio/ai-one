import torch

from capivara.estilo import GeradorEstilo
from capivara.sprites import grade

G = GeradorEstilo()
G.load_state_dict(torch.load("estilo.pt"))
G.eval()
with torch.no_grad():
    w_medio = G.mapeamento(torch.randn(10000, G.d)).mean(dim=0)
    torch.manual_seed(5)
    w = G.mapeamento(torch.randn(8, G.d))
    fileiras = []
    print("psi   variedade")
    for psi in (1.0, 0.7, 0.4, 0.0):
        perto = w_medio + psi * (w - w_medio)  # o truncamento
        img = G.desenha(perto[:, None].expand(-1, 4, -1))
        fileiras.append(img)
        var = (img[:, None] - img[None]).abs().mean()
        print(f"{psi:3.1f} {var:11.3f}")
grade(torch.cat(fileiras).numpy(), "truncamento.png")
