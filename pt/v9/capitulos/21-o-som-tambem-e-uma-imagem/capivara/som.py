"""Som como imagem: a onda vira espectrograma (e mel, e
decibéis), e o espectrograma volta a ser onda."""
import math

import torch

TAXA, JANELA, PASSO = 16000, 512, 128


def espectrograma(onda):
    """|STFT|: (frequências, quadros) por onda."""
    janela = torch.hann_window(JANELA)
    z = torch.stft(onda, JANELA, PASSO, window=janela,
                   return_complex=True)
    return z.abs()


def hz_para_mel(f):
    return 2595 * math.log10(1 + f / 700)


def filtros_mel(n_mel=64):
    """(n_mel, frequências): triângulos na escala mel."""
    n_freq = JANELA // 2 + 1
    freqs = torch.linspace(0, TAXA / 2, n_freq)
    topo = hz_para_mel(TAXA / 2)
    pontos_mel = torch.linspace(0, topo, n_mel + 2)
    # de volta a Hz
    pontos = 700 * (10 ** (pontos_mel / 2595) - 1)
    filtros = torch.zeros(n_mel, n_freq)
    for m in range(n_mel):
        esq, meio, dir_ = pontos[m:m + 3]
        sobe = (freqs - esq) / (meio - esq)
        desce = (dir_ - freqs) / (dir_ - meio)
        triangulo = torch.minimum(sobe, desce)
        filtros[m] = triangulo.clamp(min=0)
    return filtros


def decibeis(amplitude, piso=-80.0):
    return (20 * torch.log10(amplitude + 1e-5)).clamp(min=piso)


def griffin_lim(modulo, voltas=60, n=None):
    """Acha uma fase que combine com o módulo, tentando."""
    janela = torch.hann_window(JANELA)
    fase = torch.exp(2j * math.pi * torch.rand(modulo.shape))
    for _ in range(voltas):
        onda = torch.istft(modulo * fase, JANELA, PASSO,
                           window=janela, length=n)
        z = torch.stft(onda, JANELA, PASSO, window=janela,
                       return_complex=True)
        fase = torch.exp(1j * torch.angle(z))
    return torch.istft(modulo * fase, JANELA, PASSO,
                       window=janela, length=n)
