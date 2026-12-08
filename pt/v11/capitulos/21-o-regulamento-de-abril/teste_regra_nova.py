"""O portão do índice: antes de ativar uma versão, a pergunta
da final tem de achar a resolução de abril entre os três
primeiros pedaços. Roda contra todas as versões gravadas."""
import pytest

from assistente import indice_versionado as iv
from assistente.vetores import Embedding
from dados.abril import EXCECAO

db = iv.conecta()
VERSOES = [v for (v,) in db.execute(
    "SELECT versao FROM indices ORDER BY criado")]
PERGUNTAS = ["sócio prata tem check-in na final?",
             "sou prata, consigo fazer check-in pra final?",
             "prata entra na final do estadual?"]


@pytest.fixture(scope="module")
def vetores():
    return Embedding("e5-small").perguntas(PERGUNTAS)


@pytest.mark.parametrize("versao", VERSOES)
@pytest.mark.parametrize("i", range(len(PERGUNTAS)))
def test_final(versao, i, vetores):
    _, linhas = iv.busca(db, vetores[i], versao=versao)
    assert any(EXCECAO in texto for _, texto in linhas)
