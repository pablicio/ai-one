"""A orientação sem classificador: a previsão com pedido,
empurrada para longe da previsão sem pedido."""
import torch
from torch import nn

from capivara.unet_classe import VAZIA


class Orientada(nn.Module):
    """Recebe (x, t), como a rede do capítulo 8."""

    def __init__(self, rede, classes, escala):
        super().__init__()
        self.rede, self.classes = rede, classes
        self.escala = escala

    def forward(self, x, t):
        vazias = torch.full_like(self.classes, VAZIA)
        pedidos = torch.cat([self.classes, vazias])
        dobro = self.rede(torch.cat([x, x]),
                          torch.cat([t, t]), pedidos)
        com, sem = dobro.chunk(2)
        return sem + self.escala * (com - sem)
