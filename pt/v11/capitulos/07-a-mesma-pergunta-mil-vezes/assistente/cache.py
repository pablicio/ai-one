"""O cache de respostas: exato, pela pergunta normalizada, e
semântico, pela pergunta guardada mais parecida. Cada resposta
leva a versão da base de documentos: base nova, cache
vazio."""
import re
import time
import unicodedata

import numpy as np


def normaliza(texto):
    """Minúsculas, sem acento, sem pontuação e sem espaço a
    mais: "Que horas ABRE o portão?!" vira "que horas abre o
    portao"."""
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t
                if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^\w\s]", " ", t)
    return " ".join(t.split())


def pessoal(texto):
    """Tem número de sócio: não vai para o cache."""
    return re.search(r"\b\d{6}\b", texto) is not None


class Cache:
    def __init__(self, versao, emb=None, limiar=None,
                 validade=6 * 3600, relogio=time.time):
        self.versao, self.validade = versao, validade
        self.emb, self.limiar = emb, limiar   # None: só exato
        self.relogio = relogio
        self.exato, self.vetores, self.itens = {}, [], []

    def busca(self, pergunta, versao):
        """A resposta guardada e a semelhança, ou None."""
        if versao != self.versao:      # a base mudou: esvazia
            self.__init__(versao, self.emb, self.limiar,
                          self.validade, self.relogio)
            return None
        agora = self.relogio()
        item = self.exato.get(normaliza(pergunta))
        if item and agora - item[1] < self.validade:
            return item[0], 1.0
        if self.limiar is None or not self.vetores:
            return None
        q = self.emb.perguntas([pergunta])[0]
        notas = np.array(self.vetores) @ q
        j = int(notas.argmax())
        resposta, quando = self.itens[j]
        recente = agora - quando < self.validade
        if notas[j] >= self.limiar and recente:
            return resposta, float(notas[j])
        return None

    def guarda(self, pergunta, resposta):
        item = (resposta, self.relogio())
        self.exato[normaliza(pergunta)] = item
        if self.limiar is not None:
            vetor = self.emb.perguntas([pergunta])[0]
            self.vetores.append(vetor)
            self.itens.append(item)
