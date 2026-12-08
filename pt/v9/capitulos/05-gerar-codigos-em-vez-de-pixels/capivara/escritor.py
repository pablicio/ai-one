"""O escritor: um Transformer pequeno que escreve a grade de
verbetes de um sprite, um verbete por vez."""
import torch
from torch import nn

VERBETES, CLASSES, CASAS = 64, 6, 64


class Atencao(nn.Module):
    """Cada casa olha as anteriores e junta o que viu."""

    def __init__(self, d):
        super().__init__()
        self.q = nn.Linear(d, d)
        self.k = nn.Linear(d, d)
        self.v = nn.Linear(d, d)

    def forward(self, x):
        q, k, v = self.q(x), self.k(x), self.v(x)
        notas = q @ k.transpose(1, 2) / x.shape[2] ** 0.5
        t = x.shape[1]
        futuro = torch.ones(t, t, dtype=torch.bool).triu(1)
        notas = notas.masked_fill(futuro, float("-inf"))
        return notas.softmax(dim=2) @ v


class Bloco(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.atencao = Atencao(d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d),
                                 nn.GELU(),
                                 nn.Linear(4 * d, d))

    def forward(self, x):
        x = x + self.atencao(self.n1(x))
        return x + self.mlp(self.n2(x))


class Escritor(nn.Module):
    def __init__(self, d=96, blocos=3):
        super().__init__()
        # os 64 verbetes e, depois deles, uma ficha por classe
        self.fichas = nn.Embedding(VERBETES + CLASSES, d)
        self.posicao = nn.Embedding(CASAS, d)
        pilha = [Bloco(d) for _ in range(blocos)]
        self.blocos = nn.Sequential(*pilha)
        self.fim = nn.LayerNorm(d)
        self.notas = nn.Linear(d, VERBETES)

    def forward(self, seq):
        """seq (n, t), a ficha da classe na frente. Devolve
        as notas do próximo verbete, (n, t, 64)."""
        t = seq.shape[1]
        x = self.fichas(seq) + self.posicao(torch.arange(t))
        return self.notas(self.fim(self.blocos(x)))

    @torch.no_grad()
    def escreve(self, classes, temperatura=1.0):
        """Uma grade de 8 x 8 verbetes por classe pedida."""
        self.eval()
        seq = (classes + VERBETES)[:, None]
        for _ in range(CASAS):
            notas = self(seq)[:, -1] / temperatura
            proximo = torch.multinomial(notas.softmax(1), 1)
            seq = torch.cat([seq, proximo], dim=1)
        return seq[:, 1:].reshape(-1, 8, 8)
