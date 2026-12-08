"""Gerar a partir de descrições: carrega a rede do texto com o
vocabulário dos itens e devolve sprites na paleta."""
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.sprites import itens
from capivara.texto import VAZIO, Descrita, UNetTexto
from capivara.texto import Vocabulario

vocab = Vocabulario([linha["descricao"] for linha in itens()])


def carrega_rede(caminho="unet_texto.pt"):
    rede = UNetTexto(len(vocab.lista))
    rede.load_state_dict(torch.load(caminho))
    return rede.eval()


def gera_descritos(rede, frases, paleta, escala=2.0,
                   semente=0):
    """Um sprite por frase, com 50 pulos e orientação."""
    nums = vocab(frases)
    vazio = vocab([VAZIO] * len(frases))
    pedido = Descrita(rede, nums, vazio, escala)
    x = gera_ddim(pedido, len(frases), agenda_cosseno(), 50,
                  semente=semente, eta=1.0)
    return na_paleta(x, paleta)
