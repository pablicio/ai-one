"""A volta: desfazer o ruído um passo de cada vez, com uma
rede que prevê o ruído que foi somado."""
import torch


@torch.no_grad()
def desfaz_passo(x, t, previsto, alfa_barra, com_ruido=True):
    """Do passo t para o passo t - 1."""
    beta = 1 - alfa_barra[t] / alfa_barra[t - 1]
    fatia = beta / (1 - alfa_barra[t]) ** 0.5
    media = (x - fatia * previsto) / (1 - beta) ** 0.5
    if t == 1 or not com_ruido:
        return media
    return media + beta ** 0.5 * torch.randn_like(x)


@torch.no_grad()
def amostra(rede, forma, alfa_barra, com_ruido=True,
            fotos=()):
    """Começa do ruído puro e volta os T passos. Guarda uma
    cópia de x nos passos pedidos em `fotos`."""
    x = torch.randn(forma)
    guardadas = {len(alfa_barra) - 1: x.clone()}
    for t in range(len(alfa_barra) - 1, 0, -1):
        passos = torch.full((forma[0],), t)
        previsto = rede(x, passos)
        x = desfaz_passo(x, t, previsto, alfa_barra,
                         com_ruido)
        if t - 1 in fotos:
            guardadas[t - 1] = x.clone()
    return x, guardadas
