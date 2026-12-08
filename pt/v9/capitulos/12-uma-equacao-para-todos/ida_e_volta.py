import torch

from capivara.difusao import agenda_linear
from capivara.equacao import passo_determinista
from capivara.plano import RedePlano, rocambole

alfa_barra = agenda_linear()
rede = RedePlano()
rede.load_state_dict(torch.load("plano.pt"))
rede.eval()
pontos = rocambole(500, semente=3)
agenda = list(range(0, 1001, 10))         # 0, 10, ..., 1000

x = pontos                         # ida: do dado ao ruído
for t, t_novo in zip(agenda[:-1], agenda[1:]):
    t = max(t, 1)                  # a rede não vê o passo 0
    x = passo_determinista(rede, x, t, t_novo, alfa_barra)
codigo = x
print(f"códigos: média {codigo.mean():.2f}, "
      f"desvio {codigo.std():.2f}")

volta = agenda[::-1]               # 1000, 990, ..., 0
for t, t_novo in zip(volta[:-1], volta[1:]):
    x = passo_determinista(rede, x, t, t_novo, alfa_barra)
erro = ((x - pontos) ** 2).sum(dim=1).sqrt()
print(f"ida e volta: erro médio {erro.mean():.3f}")
print(f"distância média entre dois dados: "
      f"{torch.cdist(pontos, pontos).mean():.3f}")
