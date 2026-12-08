"""A busca do assistente: por palavra (BM25), por vetor, as
duas fundidas (RRF) e a reordenação com um cross-encoder."""
import re
from collections import defaultdict

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

from assistente.modelos import pasta
from assistente.pedacos import todos
from assistente.vetores import Embedding


def palavras(texto):
    return re.findall(r"\w+", texto.lower())


def rrf(*rankings, k=60):
    """Fusão pelo posto recíproco: cada lista dá
    1/(k + posição) a cada pedaço; vence a soma maior."""
    notas = defaultdict(float)
    for ranking in rankings:
        for posicao, pedaco in enumerate(ranking, 1):
            notas[pedaco] += 1 / (k + posicao)
    return sorted(notas, key=notas.get, reverse=True)


def base_atual():
    """Os pedaços de 2026 e os que valem para todas."""
    return [p for p in todos()
            if p["temporada"] in (2026, None)]


class Busca:
    def __init__(self, pedacos=None, modelo="e5-small"):
        self.pedacos = pedacos or base_atual()
        self.ids = [p["id"] for p in self.pedacos]
        self.por_id = {p["id"]: p for p in self.pedacos}
        self.texto = {p["id"]: p["texto"]
                      for p in self.pedacos}
        textos = [p["texto"] for p in self.pedacos]
        self.bm25 = BM25Okapi([palavras(t) for t in textos])
        self.emb = Embedding(modelo)
        self.docs = self.emb.documentos(textos)
        self._juiz = None

    def ordena(self, notas):
        return [self.ids[j] for j in np.argsort(-notas)]

    def palavra(self, pergunta):
        return self.ordena(
            self.bm25.get_scores(palavras(pergunta)))

    def vetor(self, pergunta):
        q = self.emb.perguntas([pergunta])[0]
        return self.ordena(self.docs @ q)

    def hibrida(self, pergunta):
        return rrf(self.palavra(pergunta),
                   self.vetor(pergunta))

    def filtrada(self, pergunta, filtro):
        """A busca por vetor, só com os pedaços que passam
        no filtro."""
        return [i for i in self.vetor(pergunta)
                if filtro(self.por_id[i])]

    def reordena(self, pergunta, candidatos=20):
        """Os 20 primeiros da híbrida, reordenados pelo
        cross-encoder, que lê pergunta e pedaço juntos."""
        if self._juiz is None:
            self._juiz = CrossEncoder(
                pasta("BAAI/bge-reranker-v2-m3"), device="cpu")
        lista = self.hibrida(pergunta)[:candidatos]
        notas = self._juiz.predict(
            [(pergunta, self.texto[i]) for i in lista])
        return [lista[j] for j in np.argsort(-notas)]
