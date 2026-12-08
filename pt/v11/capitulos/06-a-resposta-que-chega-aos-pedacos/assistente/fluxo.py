"""Respostas em fluxo para o site e o aplicativo: o caminho
fixo do volume 10 (busca, trechos, modelo), com a resposta
mandada aos pedaços, no formato Server-Sent Events."""
import json
from functools import cache

from assistente import resposta
from assistente.llm import SEM_PENSAR, cliente
from assistente.recupera import Busca


@cache
def busca():
    return Busca()


def evento(tipo, dados):
    """Um evento: o tipo, os dados em JSON e uma linha
    vazia."""
    texto = json.dumps(dados, ensure_ascii=False)
    return f"event: {tipo}\ndata: {texto}\n\n"


def responde_em_fluxo(pergunta):
    """Gera os eventos, um de cada vez, enquanto o modelo
    escreve."""
    ids = busca().vetor(pergunta)[:5]
    achados = [busca().por_id[i] for i in ids]
    yield evento("inicio", {"trechos": ids})
    pedido = (f"Trechos:\n\n{resposta.trechos(achados)}\n\n"
              f"Pergunta: {pergunta}")
    fluxo = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=150,
        stream=True, extra_body=SEM_PENSAR,
        messages=[{"role": "system",
                   "content": resposta.SISTEMA},
                  {"role": "user", "content": pedido}])
    for parte in fluxo:
        pedaco = parte.choices[0].delta.content
        if pedaco:
            yield evento("pedaco", {"texto": pedaco})
    yield evento("fim", {})
