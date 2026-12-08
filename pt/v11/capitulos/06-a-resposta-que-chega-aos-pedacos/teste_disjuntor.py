"""O disjuntor com um relógio de mentira: o teste anda o tempo
na mão, em vez de esperar trinta segundos de verdade."""
import pytest

from assistente.disjuntor import Aberto, Disjuntor


class Relogio:
    def __init__(self):
        self.agora = 0.0

    def __call__(self):
        return self.agora


def falha():
    raise ConnectionError("servidor de modelo fora")


def funciona():
    return "ok"


def tenta(d, f):
    try:
        return d.chama(f)
    except (ConnectionError, Aberto) as e:
        return type(e).__name__


def test_abre_depois_de_cinco_falhas_seguidas():
    d = Disjuntor(falhas=5, pausa=30, relogio=Relogio())
    resultados = [tenta(d, falha) for _ in range(6)]
    assert resultados == ["ConnectionError"] * 5 + ["Aberto"]
    assert d.estado == "aberto"


def test_um_sucesso_zera_a_conta():
    d = Disjuntor(falhas=5, pausa=30, relogio=Relogio())
    for _ in range(4):
        tenta(d, falha)
    tenta(d, funciona)
    for _ in range(4):
        tenta(d, falha)
    assert d.estado == "fechado"


def test_meio_aberto_fecha_se_o_teste_passa():
    relogio = Relogio()
    d = Disjuntor(falhas=5, pausa=30, relogio=relogio)
    for _ in range(5):
        tenta(d, falha)
    relogio.agora = 31
    assert d.estado == "meio-aberto"
    assert tenta(d, funciona) == "ok"
    assert d.estado == "fechado"


def test_meio_aberto_abre_de_novo_se_o_teste_falha():
    relogio = Relogio()
    d = Disjuntor(falhas=5, pausa=30, relogio=relogio)
    for _ in range(5):
        tenta(d, falha)
    relogio.agora = 31
    assert tenta(d, falha) == "ConnectionError"
    assert d.estado == "aberto"
