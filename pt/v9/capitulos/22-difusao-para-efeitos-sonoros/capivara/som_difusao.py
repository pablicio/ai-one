"""Difusão de efeitos sonoros: o espectrograma mel em
decibéis vira uma imagem de 64 x 64 entre -1 e 1, e volta."""
import torch
from torch import nn

from capivara.ddim import passo_ddim
from capivara.som import (TAXA, decibeis, espectrograma,
                          filtros_mel, griffin_lim)
from capivara.unet_classe import UNetClasse

MEL = filtros_mel()
DE_MEL = torch.linalg.pinv(MEL)
QUADROS = 64


def para_imagem(ondas):
    """(n, amostras) -> (n, 1, 64, 64): de -40 dB a 40 dB
    viram de -1 a 1."""
    mel = MEL @ espectrograma(ondas)
    db = decibeis(mel, piso=-40.0)[..., :QUADROS]
    return (db / 40).clamp(max=1)[:, None]


def para_onda(imagem, n=8192):
    """O caminho de volta: decibéis, mel, Hz e Griffin-Lim."""
    db = imagem[:, 0] * 40
    mel = 10 ** (db / 20)
    modulo = (DE_MEL @ mel).clamp(min=0)
    extra = torch.zeros(*modulo.shape[:2], 1)   # 65 quadros
    return griffin_lim(torch.cat([modulo, extra], dim=2), n=n)


class UNetSom(UNetClasse):
    """A U-Net com classe, para imagens de um canal só."""

    def __init__(self):
        super().__init__()
        self.entrada = nn.Conv2d(1, 32, 3, padding=1)
        self.saida[-1] = nn.Conv2d(32, 1, 3, padding=1)


def duracao(onda, limite=-30.0):
    """Quanto tempo o som fica a menos de 30 dB do pico."""
    nivel = decibeis(espectrograma(onda).amax(dim=-2))
    vivo = nivel > nivel.amax(dim=-1, keepdim=True) + limite
    return vivo.float().sum(dim=-1) * 128 / TAXA


def centroide(onda):
    """A frequência média, pesada pela energia: o brilho."""
    modulo = espectrograma(onda)
    freqs = torch.linspace(0, TAXA / 2, modulo.shape[-2])
    energia = modulo.sum(dim=-1)
    return (energia * freqs).sum(dim=-1) / energia.sum(dim=-1)


@torch.no_grad()
def gera_imagens(rede, n, alfa_barra, passos=50, semente=0):
    """Os pulos de DDIM do capítulo 11, no formato do som."""
    torch.manual_seed(semente)
    x = torch.randn(n, 1, 64, QUADROS)
    agenda = torch.linspace(1000, 0, passos + 1).round().long()
    agenda = agenda.tolist()
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = rede(x, torch.full((n,), t))
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, 1.0)
    return x
