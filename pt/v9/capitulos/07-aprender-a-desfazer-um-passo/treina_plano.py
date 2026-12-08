import time

import torch

from capivara.difusao import agenda_linear, pula
from capivara.plano import RedePlano, rocambole

torch.manual_seed(0)
dados = rocambole(10000)
alfa_barra = agenda_linear()
rede = RedePlano()
opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
inicio, soma = time.time(), 0.0
for rodada in range(1, 16001):
    x0 = dados[torch.randint(len(dados), (256,))]
    t = torch.randint(1, 1001, (256,))
    ruido = torch.randn_like(x0)
    xt = pula(x0, t, alfa_barra, ruido)
    perda = ((rede(xt, t) - ruido) ** 2).mean()
    opt.zero_grad()
    perda.backward()
    opt.step()
    soma += perda.item()
    if rodada % 4000 == 0:
        media = soma / 4000
        print(f"rodada {rodada}: perda média {media:.3f}")
        soma = 0.0
print(f"treino: {time.time() - inicio:.0f} s")
torch.save(rede.state_dict(), "plano.pt")
