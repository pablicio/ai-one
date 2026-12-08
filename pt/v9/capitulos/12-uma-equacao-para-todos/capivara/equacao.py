"""A volta como equação: um passo da versão com sorteio (a
estocástica) e um da versão sem sorteio (a determinística),
para dados de qualquer formato, sem corte."""
import torch


@torch.no_grad()
def passo_estocastico(rede, x, t, t_ant, alfa_barra):
    """A volta do capítulo 7, de t para t_ant = t - 1."""
    a, a_ant = alfa_barra[t], alfa_barra[t_ant]
    beta = 1 - a / a_ant
    previsto = rede(x, torch.full((len(x),), t))
    media = (x - beta / (1 - a) ** 0.5 * previsto)
    media = media / (1 - beta) ** 0.5
    return media + beta ** 0.5 * torch.randn_like(x)


@torch.no_grad()
def passo_determinista(rede, x, t, t_novo, alfa_barra):
    """A forma fechada de ré (ou de frente): de t para t_novo,
    maior ou menor, sem sorteio."""
    a, a_novo = alfa_barra[t], alfa_barra[t_novo]
    previsto = rede(x, torch.full((len(x),), t))
    palpite = (x - (1 - a) ** 0.5 * previsto) / a ** 0.5
    ruido = (1 - a_novo) ** 0.5 * previsto
    return a_novo ** 0.5 * palpite + ruido
