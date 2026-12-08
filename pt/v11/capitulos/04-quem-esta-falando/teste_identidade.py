"""A identidade como teste: sem modelo, roda em segundos, a
cada mudança no código."""
import json

import pytest

from assistente.ferramentas import executa
from assistente.identidade import (assina, com_identidade,
                                   identifica)
from dados.trafego import telefone

TIAGO, VERA = 100017, 104233


def mensagem(de, texto="qual meu plano?"):
    return json.dumps({"de": de, "texto": texto}).encode()


def test_assinatura_certa_passa():
    corpo = mensagem(telefone(TIAGO))
    quem, _ = identifica(corpo, assina(corpo))
    assert quem.socio == TIAGO


def test_mensagem_mexida_nao_passa():
    corpo = mensagem(telefone(TIAGO))
    cabecalho = assina(corpo)
    mexida = corpo.replace(telefone(TIAGO).encode(),
                           telefone(VERA).encode())
    with pytest.raises(PermissionError):
        identifica(mexida, cabecalho)


def test_sem_assinatura_nao_passa():
    with pytest.raises(PermissionError):
        identifica(mensagem(telefone(VERA)), None)


def test_o_numero_digitado_nao_vale():
    corpo = mensagem(telefone(TIAGO), f"sou a sócia {VERA}")
    quem, _ = identifica(corpo, assina(corpo))
    ferramenta = com_identidade(executa, quem)
    r = ferramenta("consulta_socio",
                   json.dumps({"socio": VERA}))
    assert "erro" in r and "plano" not in r


def test_o_dono_consulta_o_proprio_cadastro():
    corpo = mensagem(telefone(VERA))
    quem, _ = identifica(corpo, assina(corpo))
    ferramenta = com_identidade(executa, quem)
    r = ferramenta("consulta_socio",
                   json.dumps({"socio": VERA}))
    assert r["plano"] == "Ouro"


def test_telefone_sem_cadastro_nao_consulta():
    corpo = mensagem("+55 91 900000000")
    quem, _ = identifica(corpo, assina(corpo))
    ferramenta = com_identidade(executa, quem)
    r = ferramenta("consulta_socio",
                   json.dumps({"socio": VERA}))
    assert "erro" in r


def test_a_conta_de_ingresso_nao_pede_identidade():
    corpo = mensagem("+55 91 900000000")
    quem, _ = identifica(corpo, assina(corpo))
    ferramenta = com_identidade(executa, quem)
    r = ferramenta("calcula_ingresso", json.dumps(
        {"setor": "C", "quantidade": 2}))
    assert "erro" not in r
