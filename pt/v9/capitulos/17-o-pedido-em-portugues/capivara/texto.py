"""O pedido em português: palavras viram números, números
viram vetores, e a U-Net olha os vetores pela atenção
cruzada."""
import torch
from torch import nn

from capivara.unet import UNet, relogio

VAZIO = "<vazio>"                  # a descrição "nenhuma"
TAMANHO = 6                        # palavras por descrição


class Vocabulario:
    def __init__(self, frases):
        palavras = {p for f in frases for p in f.split()}
        palavras = sorted(palavras)
        self.lista = ["<nada>", VAZIO] + palavras
        self.numero = {p: i for i, p in enumerate(self.lista)}

    def __call__(self, frases):
        """Frases -> (n, TAMANHO) números; 0 completa o fim."""
        forma = (len(frases), TAMANHO)
        saida = torch.zeros(forma, dtype=torch.long)
        for i, f in enumerate(frases):
            nums = [self.numero[p] for p in f.split()]
            saida[i, :len(nums)] = torch.tensor(nums)
        return saida


class Codificador(nn.Module):
    """Um Transformer pequeno: uma palavra vira um vetor que
    já sabe das outras palavras da frase."""

    def __init__(self, n_palavras, d=64):
        super().__init__()
        self.palavras = nn.Embedding(n_palavras, d)
        self.posicao = nn.Embedding(TAMANHO, d)
        camada = nn.TransformerEncoderLayer(d, 4, 4 * d,
                                            batch_first=True)
        self.camadas = nn.TransformerEncoder(
            camada, 2, enable_nested_tensor=False)

    def forward(self, nums):
        x = self.palavras(nums) + self.posicao.weight
        return self.camadas(x, src_key_padding_mask=nums == 0)


class AtencaoCruzada(nn.Module):
    """Cada casa da imagem pergunta; as palavras respondem."""

    def __init__(self, canais, d_texto=64, d=64):
        super().__init__()
        self.norma = nn.GroupNorm(8, canais)
        self.q = nn.Linear(canais, d)
        self.k = nn.Linear(d_texto, d)
        self.v = nn.Linear(d_texto, d)
        self.volta = nn.Linear(d, canais)
        self.pesos = None                  # guardados para ver

    def forward(self, x, texto, nums):
        n, c, a, l = x.shape
        casas = self.norma(x).flatten(2).transpose(1, 2)
        q, k, v = self.q(casas), self.k(texto), self.v(texto)
        notas = q @ k.transpose(1, 2) / q.shape[2] ** 0.5
        notas = notas.masked_fill((nums == 0)[:, None], -1e9)
        self.pesos = notas.softmax(dim=2)   # (n, casas, 6)
        y = self.volta(self.pesos @ v)      # (n, casas, c)
        return x + y.transpose(1, 2).reshape(n, c, a, l)


class UNetTexto(UNet):
    def __init__(self, n_palavras):
        super().__init__()
        self.codificador = Codificador(n_palavras)
        self.resumo = nn.Linear(64, 128)
        self.olha_meio = AtencaoCruzada(128)
        self.olha_sobe2 = AtencaoCruzada(64)

    def forward(self, x, t, nums):
        texto = self.codificador(nums)
        tempo = self.mlp_tempo(relogio(t))
        tempo = tempo + self.resumo(texto[:, 0])
        a = self.desce1(self.entrada(x), tempo)
        b = self.desce2(self.reduz1(a), tempo)
        m = self.meio(self.reduz2(b), tempo)
        m = self.olha_meio(m, texto, nums)
        ponte2 = torch.cat([self.amplia2(m), b], dim=1)
        b2 = self.sobe2(ponte2, tempo)
        b2 = self.olha_sobe2(b2, texto, nums)
        ponte1 = torch.cat([self.amplia1(b2), a], dim=1)
        a2 = self.sobe1(ponte1, tempo)
        return self.saida(a2)


class Descrita(nn.Module):
    """A rede com a descrição fixada e a orientação do capítulo
    14: recebe (x, t), como a do capítulo 8."""

    def __init__(self, rede, nums, vazio, escala=2.0):
        super().__init__()
        self.rede, self.nums, self.vazio = rede, nums, vazio
        self.escala = escala

    def forward(self, x, t):
        nums = torch.cat([self.nums, self.vazio])
        dobro = self.rede(torch.cat([x, x]), torch.cat([t, t]),
                          nums)
        com, sem = dobro.chunk(2)
        return sem + self.escala * (com - sem)
