"""Precisão e cobertura: os geradores caem em cima dos dados?
E cobrem os dados todos?"""
import numpy as np
import torch


def raios(pontos, k=5):
    """A distância de cada ponto ao k-ésimo vizinho."""
    d = torch.cdist(pontos, pontos)
    # o vizinho mais perto de cada ponto é ele mesmo
    return d.kthvalue(k + 1, dim=1).values


def precisao_cobertura(reais, gerados, k=5):
    reais = torch.as_tensor(reais)
    gerados = torch.as_tensor(gerados)
    r = raios(reais, k)
    d = torch.cdist(gerados, reais)     # (gerados, reais)
    dentro = d <= r[None]               # na bola de um real
    precisao = dentro.any(dim=1).float().mean()
    cobertura = dentro.any(dim=0).float().mean()
    return precisao.item(), cobertura.item()


def parecido(gerados, nina, lote=64):
    """Para cada sprite gerado, a fração de pixels iguais ao
    sprite da Nina mais parecido; e quantos são cópias."""
    melhores = []
    for i in range(0, len(gerados), lote):
        g = gerados[i:i + lote, None]
        iguais = (g == nina[None]).mean(axis=(2, 3))
        melhores.append(iguais.max(axis=1))
    melhores = np.concatenate(melhores)
    return melhores.mean(), int((melhores == 1).sum())
