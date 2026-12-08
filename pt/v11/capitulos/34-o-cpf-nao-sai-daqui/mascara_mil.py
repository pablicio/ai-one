"""Mil mensagens da temporada, 150 delas com um CPF plantado
em formatos diferentes, 80 com um telefone e 40 com um número
de pedido de 11 algarismos. Quantos CPFs cada detector acha,
quantos perde e quantas coisas que não são CPF ele chama de
CPF."""
import random

from assistente.dados_pessoais import (INGENUO, acha,
                                       cpf_valido)
from dados.trafego import temporada

sorte = random.Random(34)


def cpf_novo():
    """Um CPF inventado, com os verificadores certos."""
    while True:
        d = "".join(str(sorte.randrange(10))
                    for _ in range(11))
        if cpf_valido(d):
            return d


FORMATOS = [lambda d: f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}",
            lambda d: d,
            lambda d: f"{d[:3]} {d[3:6]} {d[6:9]} {d[9:]}"]
textos = [m["texto"] for m in sorte.sample(temporada(), 1000)]
plantados = []                        # (índice, cpf ou None)
for i in range(1000):
    if i < 150:
        d = cpf_novo()
        cpf = FORMATOS[i % 3](d)
        textos[i] += f" meu cpf é {cpf}"
        plantados.append(d)
    elif i < 230:
        numero = f"91 9{sorte.randrange(10**8):08d}"
        textos[i] += f" me liga no {numero}"
        plantados.append(None)
    elif i < 270:
        textos[i] += f" pedido {sorte.randrange(10**11):011d}"
        plantados.append(None)
    else:
        plantados.append(None)

print("detector     achou perdeu falso precisão revocação")
for nome, achou_cpf in [
        ("só formato", lambda t: bool(INGENUO.search(t))),
        ("com dígitos", lambda t: any(
            tipo == "cpf" for tipo, *_ in acha(t)))]:
    vp = fn = fp = 0
    for texto, cpf in zip(textos, plantados):
        disse = achou_cpf(texto)
        vp += disse and cpf is not None
        fn += not disse and cpf is not None
        fp += disse and cpf is None
    print(f"{nome:12s} {vp:5d} {fn:6d} {fp:5d} "
          f"{vp / (vp + fp):8.1%} {vp / (vp + fn):9.1%}")
