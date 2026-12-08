"""Três perguntas pelo site, como o navegador faria: quanto
tempo até o primeiro evento, até o primeiro pedaço do texto e
até o fim."""
import time

from fastapi.testclient import TestClient

from assistente.fluxo import busca
from assistente.site import app

busca()                          # carrega a busca antes
cliente = TestClient(app)
perguntas = ["o check-in do clássico fecha quando?",
             "sócio prata tem check-in no clássico?",
             "quanto custa o plano ouro por mês?"]
print("pergunta                   início  1º pedaço   fim")
for texto in perguntas:
    marcas, partes = {}, []
    inicio = time.perf_counter()
    with cliente.stream("POST", "/pergunta",
                        json={"texto": texto}) as r:
        for linha in r.iter_lines():
            if linha.startswith("event: "):
                tipo = linha.removeprefix("event: ")
                agora = time.perf_counter() - inicio
                marcas.setdefault(tipo, agora)
            elif linha and tipo == "pedaco":   # o "data:"
                partes.append(linha)
    print(f"{texto[:24]:24s} {marcas['inicio']:7.2f} "
          f"{marcas['pedaco']:9.2f} {marcas['fim']:6.2f}  "
          f"({len(partes)} pedaços)")
