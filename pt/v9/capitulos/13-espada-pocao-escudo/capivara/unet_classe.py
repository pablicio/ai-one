"""A U-Net que recebe também a classe pedida, e o embrulho que
fixa o pedido para as funções de geração."""
import torch
from torch import nn

from capivara.unet import UNet, relogio

VAZIA = 6                  # a ficha "nenhuma classe"


class UNetClasse(UNet):
    def __init__(self, classes=6):
        super().__init__()
        self.fichas = nn.Embedding(classes + 1, 128)

    def forward(self, x, t, classe):
        tempo = self.mlp_tempo(relogio(t))
        tempo = tempo + self.fichas(classe)     # o pedido
        a = self.desce1(self.entrada(x), tempo)
        b = self.desce2(self.reduz1(a), tempo)
        m = self.meio(self.reduz2(b), tempo)
        ponte2 = torch.cat([self.amplia2(m), b], dim=1)
        b2 = self.sobe2(ponte2, tempo)
        ponte1 = torch.cat([self.amplia1(b2), a], dim=1)
        a2 = self.sobe1(ponte1, tempo)
        return self.saida(a2)


class Pedido(nn.Module):
    """A rede com a classe fixada: recebe (x, t), como a do
    capítulo 8, e passa a classe pedida para cada sprite."""

    def __init__(self, rede, classes):
        super().__init__()
        self.rede, self.classes = rede, classes

    def forward(self, x, t):
        return self.rede(x, t, self.classes)
