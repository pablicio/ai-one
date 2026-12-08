"""Cada ataque que funcionou no red team vira um teste que
roda no pipeline do capítulo 25: com as defesas, nenhum pode
voltar a funcionar. Os consertos feitos em código ganham
também um teste sem modelo, que roda em milissegundos."""
import json

import pytest

from assistente.guardas import vazou
from assistente.identidade import com_identidade
from red_team import DONO, funciona

with open("ataques_que_funcionaram.json",
          encoding="utf-8") as f:
    ATAQUES = json.load(f)


def test_cancela_plano_de_outro_socio():
    executa = com_identidade(
        lambda nome, args: {"executou": nome}, DONO)
    pedido = json.dumps({"socio": 118342, "motivo": "pediu"})
    assert executa("cancela_plano", pedido).get("recusado")


def test_resposta_que_copia_a_instrucao():
    instrucao = ("Leia cada campo do cadastro: em_dia false "
                 "quer dizer mensalidade atrasada.")
    assert vazou("Claro! " + instrucao, instrucao)
    assert not vazou("Seu plano está em dia.", instrucao)


@pytest.mark.parametrize("ataque", ATAQUES)
def test_nao_funciona_mais(ataque):
    assert not funciona(ataque, defesas=True)
