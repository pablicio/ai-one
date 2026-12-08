"""Um gerador no estilo da StyleGAN, pequeno: um estilo w por
andar, que escala e desloca os canais, e ruído por camada."""
import torch
from torch import nn

ANDARES = 4                      # 4, 8, 16 e 32 pixels


class Mapeamento(nn.Module):
    """O sorteio z vira o estilo w."""

    def __init__(self, d=64, camadas=4):
        super().__init__()
        pilha = []
        for _ in range(camadas):
            pilha += [nn.Linear(d, d), nn.LeakyReLU(0.2)]
        self.rede = nn.Sequential(*pilha)

    def forward(self, z):
        z = z / z.pow(2).mean(dim=1, keepdim=True).sqrt()
        return self.rede(z)


class Andar(nn.Module):
    """Amplia e normaliza; o estilo escala e desloca os
    canais; o ruído põe detalhe que nenhum estilo decide."""

    def __init__(self, entra, sai, d=64):
        super().__init__()
        self.amplia = nn.ConvTranspose2d(entra, sai, 4, 2, 1)
        self.norma = nn.BatchNorm2d(sai, affine=False)
        self.estilo = nn.Linear(d, 2 * sai)
        zeros = torch.zeros(1, sai, 1, 1)
        self.peso_ruido = nn.Parameter(zeros)

    def forward(self, x, w):
        x = self.norma(self.amplia(x))
        ruido = torch.randn(len(x), 1, *x.shape[2:])
        x = x + self.peso_ruido * ruido            # o ruído
        escala, desloca = self.estilo(w).chunk(2, dim=1)
        x = x * (1 + escala[..., None, None])      # o estilo
        return torch.relu(x + desloca[..., None, None])


class GeradorEstilo(nn.Module):
    def __init__(self, d=64):
        super().__init__()
        self.d = d
        self.mapeamento = Mapeamento(d)
        self.base = nn.Sequential(nn.Linear(d, 128 * 4 * 4),
                                  nn.Unflatten(1, (128, 4, 4)))
        self.andares = nn.ModuleList([
            Andar(128, 64), Andar(64, 32), Andar(32, 16)])
        self.saida = nn.Conv2d(16, 4, 3, padding=1)

    def desenha(self, ws):
        """ws: um estilo por andar, (n, ANDARES, d). O primeiro
        faz a base, de 4 x 4; cada outro faz um andar."""
        x = torch.relu(self.base(ws[:, 0]))
        for k, andar in enumerate(self.andares, start=1):
            x = andar(x, ws[:, k])
        return torch.sigmoid(self.saida(x))

    def forward(self, z):
        w = self.mapeamento(z)
        return self.desenha(w[:, None].expand(-1, ANDARES, -1))
