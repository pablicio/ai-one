"""O processo de difusão para frente: destruir um sprite com
ruído gaussiano, um passo de cada vez ou de uma vez só."""
import math

import torch

PASSOS = 1000


def agenda_linear(T=PASSOS, inicio=1e-4, fim=0.02):
    """Betas em linha reta. Devolve as alfas-barra, da posição
    0 (nenhum passo: alfa-barra 1) até a posição T."""
    betas = torch.linspace(inicio, fim, T)
    restos = torch.cumprod(1 - betas, dim=0)
    return torch.cat([torch.ones(1), restos])


def agenda_cosseno(T=PASSOS, s=0.008):
    """Alfas-barra que descem como um cosseno ao quadrado."""
    t = torch.arange(T + 1) / T
    f = torch.cos((t + s) / (1 + s) * math.pi / 2) ** 2
    return (f / f[0]).clamp(min=1e-5)


def betas_de(alfa_barra):
    """O caminho de volta: a beta de cada passo, de 1 a T."""
    return 1 - alfa_barra[1:] / alfa_barra[:-1]


def passo(x, beta):
    """Um passo: encolhe um pouco o sprite e soma um pouco de
    ruído, sem mudar o tamanho total da variação."""
    ruido = torch.randn_like(x)
    return (1 - beta) ** 0.5 * x + beta ** 0.5 * ruido


def pula(x0, t, alfa_barra, ruido=None):
    """O passo t de uma vez só, pela forma fechada. O t pode
    ser um número ou um passo diferente para cada sprite."""
    if ruido is None:
        ruido = torch.randn_like(x0)
    a = alfa_barra[t]
    if a.dim() == 1:                  # um t por sprite
        a = a.view(-1, *[1] * (x0.dim() - 1))
    return a ** 0.5 * x0 + (1 - a) ** 0.5 * ruido


def para_difusao(img):
    """RGBA de 0 a 1 -> valores de -1 a 1."""
    return img * 2 - 1


def de_difusao(x):
    """De -1 a 1 -> RGBA de 0 a 1, cortando o excesso."""
    return ((x + 1) / 2).clamp(0, 1)
