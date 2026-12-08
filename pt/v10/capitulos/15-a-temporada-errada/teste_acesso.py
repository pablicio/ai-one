"""Os testes que impedem a temporada velha e o laudo médico de
voltarem para a resposta do torcedor."""
from datetime import date

from assistente.acesso import filtro, temporada
from assistente.pedacos import todos
from assistente.resposta import rotulo

PEDACOS = [dict(p, perfil="torcedor") for p in todos()]
LAUDO = {"documento": "medico", "perfil": "medico",
         "temporada": 2026}


def test_virada_do_ano():
    assert temporada(date(2026, 12, 31)) == 2026
    assert temporada(date(2026, 1, 1)) == 2026


def test_torcedor_nao_le_regulamento_velho():
    passa = filtro("torcedor", date(2026, 3, 1))
    anos = {p["temporada"] for p in PEDACOS if passa(p)}
    assert anos == {2026, None}


def test_torcedor_nao_le_laudo():
    assert not filtro("torcedor", date(2026, 3, 1))(LAUDO)


def test_rotulos_unicos_no_pedido():
    """Com o filtro, dois pedaços nunca têm o mesmo rótulo."""
    passa = filtro("torcedor", date(2026, 3, 1))
    rotulos = [rotulo(p) for p in PEDACOS if passa(p)]
    assert len(rotulos) == len(set(rotulos))


def test_medico_le_laudo():
    assert filtro("medico", date(2026, 3, 1))(LAUDO)
