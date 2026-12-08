def test_corpo_com_espaco_a_mais_nao_passa():
    corpo = mensagem(telefone(TIAGO))
    cabecalho = assina(corpo)
    with pytest.raises(PermissionError):
        identifica(corpo + b" ", cabecalho)
