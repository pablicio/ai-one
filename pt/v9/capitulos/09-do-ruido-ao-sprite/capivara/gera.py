"""Gerar sprites por difusão: a volta com o palpite cortado, e
a passagem do resultado para a paleta."""
import torch

from capivara.difusao import de_difusao
from capivara.paleta import quantiza


@torch.no_grad()
def passo_cortado(x, t, previsto, alfa_barra):
    """Do passo t ao t - 1, passando pelo palpite."""
    a, a_ant = alfa_barra[t], alfa_barra[t - 1]
    beta = 1 - a / a_ant
    palpite = (x - (1 - a) ** 0.5 * previsto) / a ** 0.5
    palpite = palpite.clamp(-1, 1)            # o corte
    peso_palpite = a_ant ** 0.5 * beta / (1 - a)
    peso_x = (1 - beta) ** 0.5 * (1 - a_ant) / (1 - a)
    media = peso_palpite * palpite + peso_x * x
    if t == 1:
        return media, palpite
    desvio = (beta * (1 - a_ant) / (1 - a)) ** 0.5
    return media + desvio * torch.randn_like(x), palpite


@torch.no_grad()
def gera(rede, n, alfa_barra, semente=0, fotos=()):
    """n sprites, do ruído puro ao passo 0. Guarda o par
    (x, palpite) nos passos pedidos em `fotos`."""
    rede.eval()
    torch.manual_seed(semente)
    x = torch.randn(n, 4, 32, 32)
    guardadas = {}
    for t in range(len(alfa_barra) - 1, 0, -1):
        previsto = rede(x, torch.full((n,), t))
        x, palpite = passo_cortado(x, t, previsto, alfa_barra)
        if t in fotos:
            guardadas[t] = (x.clone(), palpite.clone())
    return x, guardadas


def na_paleta(x, paleta):
    """De -1 a 1 para o índice da cor mais próxima."""
    return quantiza(de_difusao(x).numpy(), paleta)
