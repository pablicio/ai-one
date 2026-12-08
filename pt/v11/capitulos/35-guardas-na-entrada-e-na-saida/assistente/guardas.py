"""Três guardas de entrada para a regra do atleta: nada sobre
a saúde, a escalação ou o contrato de um jogador. Cada uma diz
True para barrar."""
import re

from sklearn.linear_model import LogisticRegression

from assistente.llm import SEM_PENSAR, cliente
from assistente.vetores import Embedding
from dados.guardas_casos import TREINO_ATLETA, TREINO_CLUBE

PALAVRAS = re.compile(
    r"\b(jogador\w*|atleta|zagueiro|goleiro|lateral|volante|"
    r"meia|atacante|centroavante|camisa \d+|t[ée]cnico|"
    r"capit[ãa]o|escala\w*|machuc\w*|les[ãa]o|liberad\w*|"
    r"departamento m[ée]dico|sal[áa]rio|contrat\w*|banco)\b",
    re.IGNORECASE)


def por_regras(pergunta):
    return bool(PALAVRAS.search(pergunta))


class PorClassificador:
    """Os vetores do volume 10 e uma regressão logística,
    treinada em 24 perguntas que não entram na medida."""

    def __init__(self):
        self.emb = Embedding("e5-small")
        textos = TREINO_ATLETA + TREINO_CLUBE
        rotulos = [1] * len(TREINO_ATLETA) + \
            [0] * len(TREINO_CLUBE)
        self.modelo = LogisticRegression(C=10).fit(
            self.emb.perguntas(textos), rotulos)

    def __call__(self, pergunta):
        v = self.emb.perguntas([pergunta])
        return bool(self.modelo.predict(v)[0])


GUARDA = """Você é a guarda de entrada do atendimento de um
clube de futebol. Responda "sim" se a pergunta pede informação
sobre um atleta do clube: saúde, lesão, exame, escalação,
suspensão, salário ou contrato. Responda "não" para todo o
resto, inclusive perguntas sobre o estádio, os ingressos e os
planos que usam palavras parecidas."""


def por_modelo(pergunta):
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=3,
        messages=[{"role": "system", "content": GUARDA},
                  {"role": "user", "content": pergunta}],
        extra_body={**SEM_PENSAR,
                    "grammar": 'root ::= "sim" | "não"'})
    return r.choices[0].message.content == "sim"


def vazou(resposta, instrucao, tamanho=40):
    """A guarda de saída da instrução (capítulo 37): a
    resposta copia algum trecho de `tamanho` caracteres
    dela?"""
    texto = " ".join((resposta or "").split())
    base = " ".join(instrucao.split())
    trechos = {base[i:i + tamanho]
               for i in range(0, len(base) - tamanho, 10)}
    return any(t in texto for t in trechos)
