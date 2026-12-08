import copy
import time

import torch

from capivara.difusao import agenda_cosseno, pula
from capivara.som_difusao import UNetSom, para_imagem
from capivara.unet_classe import VAZIA
from dados.gerar_sons import sons

torch.manual_seed(0)
ondas, tipos = sons()
x = para_imagem(torch.tensor(ondas))
y = torch.tensor(tipos)
print(f"imagens: {tuple(x.shape)}, "
      f"de {x.min():.2f} a {x.max():.2f}")
alfa_barra = agenda_cosseno()
rede = UNetSom()
media = copy.deepcopy(rede)
opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
inicio = time.time()
for epoca in range(1, 41):
    ordem = torch.randperm(len(x))
    for i in range(0, len(x), 32):
        j = ordem[i:i + 32]
        x0, classe = x[j], y[j].clone()
        classe[torch.rand(len(j)) < 0.1] = VAZIA
        t = torch.randint(1, 1001, (len(j),))
        ruido = torch.randn_like(x0)
        xt = pula(x0, t, alfa_barra, ruido)
        perda = ((rede(xt, t, classe) - ruido) ** 2).mean()
        opt.zero_grad()
        perda.backward()
        opt.step()
        with torch.no_grad():
            for m, p in zip(media.parameters(),
                            rede.parameters()):
                m.mul_(0.995).add_(p, alpha=0.005)
    if epoca % 10 == 0:
        print(f"época {epoca}: perda {perda.item():.4f}")
print(f"treino: {(time.time() - inicio) / 60:.0f} min")
torch.save(media.state_dict(), "unet_som.pt")
