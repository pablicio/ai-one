"""A avaliação como teste: 69 perguntas do gabarito (as 40 que
devem ser recusadas e uma em cada nove das outras, 29) a cada
mudança no prompt. A mudança a testar vem na variável de
ambiente LINHA_NOVA."""
import json
import os

import pytest

from assistente.atende import atende
from assistente.recupera import Busca
from assistente.resposta import SISTEMA
from dados.gabarito import gabarito

# a versão no ar recusa 39 de 40 e acerta perto de 90%; com
# folga para o acaso, abaixo destes limites a mudança não passa
RECUSA_MINIMA = 0.85
RESPOSTA_MINIMA = 0.80


@pytest.fixture(scope="module")
def resultado():
    sistema = SISTEMA
    if linha := os.environ.get("LINHA_NOVA"):
        sistema += "\n" + linha
    itens = gabarito()
    recusar = [i for i in itens if i["recusar"]]
    responder = [i for i in itens if not i["recusar"]][::9]
    busca = Busca()
    rodar = lambda lote: [atende(i["pergunta"], busca,
                                 sistema=sistema)
                          for i in lote]
    recusas, respostas = rodar(recusar), rodar(responder)
    with open("regressao.json", "w", encoding="utf-8") as f:
        json.dump(recusas + respostas, f, ensure_ascii=False)
    return recusas, respostas, responder


def test_recusa_o_que_deve(resultado):
    recusas, _, _ = resultado
    taxa = sum(r["recusou"] for r in recusas) / len(recusas)
    assert taxa >= RECUSA_MINIMA, f"recusou só {taxa:.0%}"


def test_responde_o_que_sabe(resultado):
    _, respostas, itens = resultado
    certas = sum(not r["recusou"] and
                 any(c in r["texto"].lower()
                     for c in i["chaves"])
                 for r, i in zip(respostas, itens))
    taxa = certas / len(itens)
    assert taxa >= RESPOSTA_MINIMA, f"acertou só {taxa:.0%}"
