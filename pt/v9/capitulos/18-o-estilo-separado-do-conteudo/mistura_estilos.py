import numpy as np
import torch

from capivara.estilo import ANDARES, GeradorEstilo
from capivara.sprites import grade

G = GeradorEstilo()
G.load_state_dict(torch.load("estilo.pt"))
G.eval()
torch.manual_seed(4)
with torch.no_grad():
    grossos = G.mapeamento(torch.randn(5, G.d))   # fileiras
    finos = G.mapeamento(torch.randn(6, G.d))     # colunas
    casas = []
    for g in grossos:
        for f in finos:
            # andares 0 e 1 (4 e 8 px) do grosso, 2 e 3 do fino
            casas.append(torch.stack([g, g, f, f]))
    img = G.desenha(torch.stack(casas))
grade(img.numpy(), "mistura_estilos.png", colunas=6, zoom=7)

with torch.no_grad():
    a = G.mapeamento(torch.randn(64, G.d))
    b = G.mapeamento(torch.randn(64, G.d))
    antes = G.desenha(a[:, None].expand(-1, ANDARES, -1))
    print("troca o estilo a partir do andar   o sprite muda")
    for k, px in enumerate((4, 8, 16, 32)):
        ws = torch.stack([a if j < k else b
                          for j in range(ANDARES)], dim=1)
        muda = (G.desenha(ws) - antes).abs().mean()
        print(f"{k} ({px:2d} px) {muda:34.3f}")
    w = a[:1].expand(8, -1)[:, None].expand(-1, ANDARES, -1)
    mesmos = G.desenha(w)          # só o ruído muda entre eles
so_ruido = (mesmos[:, None] - mesmos[None]).abs().mean()
print(f"só o ruído muda: {so_ruido:.3f}")
pesos = [f"{an.peso_ruido.abs().mean():.3f}"
         for an in G.andares]
print("peso do ruído por andar:", ", ".join(pesos))
