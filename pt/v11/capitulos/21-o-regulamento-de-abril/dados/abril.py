"""O regulamento de 2027 antes e depois da resolução de 12 de
abril: o artigo do plano Prata ganha uma exceção para a final.
O resto não muda."""
from assistente.recupera import base_atual

ANTIGO = "não dá direito a check-in nos clássicos"
EXCECAO = ("Na final do Campeonato Estadual de 2027, por "
           "resolução da diretoria de 12 de abril, o sócio "
           "Prata tem direito a check-in no setor C, "
           "limitado a 1.500 lugares, pela ordem de "
           "check-in.")


def marco():
    return base_atual()


def abril():
    pedacos = [dict(p) for p in base_atual()]
    for p in pedacos:
        if ANTIGO in p["texto"]:
            p["texto"] += " " + EXCECAO
    return pedacos
