"""Mil mensagens pela porta nova. O webhook confirma, quatro
trabalhadores escrevem, um deles cai no meio, e o provedor
entrega 5% das mensagens duas vezes. No lugar do modelo, uma
espera do tamanho dos tempos medidos, cem vezes menor."""
import json
import random
import threading
import time

from fastapi.testclient import TestClient

from assistente import fila, trabalhador
from assistente.api import app
from assistente.identidade import assina
from dados.trafego import temporada

with open("tempos.json", encoding="utf-8") as f:
    tempos = [t["total"] for t in json.load(f)]
db = fila.conecta()
db.execute(trabalhador.CRIA)
db.execute("TRUNCATE fila, rascunhos")


def processa(corpo):
    time.sleep(random.choice(tempos) / 100)
    return f"rascunho de {corpo['id']}"


class Queda(Exception):
    """O processo do trabalhador morreu."""


feitas = []


def processa_e_cai(corpo):
    feitas.append(corpo["id"])
    if len(feitas) == 50:              # cai na 50ª mensagem
        raise Queda
    return processa(corpo)


acabou = threading.Event()


def roda(f):
    try:
        trabalhador.trabalha(f, parar=acabou.is_set)
    except Queda:
        pass                  # a mensagem ficou presa


def vigia(devolvidas):
    conexao = fila.conecta()
    while not acabou.is_set():
        devolvidas.append(fila.devolve_presas(conexao, 2))
        time.sleep(1)


devolvidas = []
linha = threading.Thread
linhas = [linha(target=roda, args=(processa_e_cai,))]
linhas += [linha(target=roda, args=(processa,))
           for _ in range(3)]
linhas.append(linha(target=vigia, args=(devolvidas,)))
for t in linhas:
    t.start()

cliente, sorteio = TestClient(app), random.Random(7)
confirma, reentregas, reconhecidas = [], 0, 0
for m in temporada()[:1000]:
    corpo = json.dumps({"id": m["id"], "de": m["telefone"],
                        "texto": m["texto"]}).encode()
    cabecalho = {"X-Hub-Signature-256": assina(corpo)}
    inicio = time.perf_counter()
    cliente.post("/webhook", content=corpo, headers=cabecalho)
    confirma.append((time.perf_counter() - inicio) * 1000)
    if sorteio.random() < 0.05:   # o provedor entrega de novo
        reentregas += 1
        r = cliente.post("/webhook", content=corpo,
                         headers=cabecalho)
        reconhecidas += not r.json()["nova"]
falsa = cliente.post("/webhook", content=b'{"id": "x"}')

while db.execute("SELECT count(*) FROM fila WHERE estado "
                 "<> 'feito'").fetchone()[0]:
    time.sleep(0.5)
acabou.set()
for t in linhas:
    t.join()

confirma.sort()
conta = lambda sql: db.execute(sql).fetchone()[0]
print(f"mensagens enviadas:      {len(confirma)}")
print(f"reentregas do provedor:  {reentregas} "
      f"(reconhecidas: {reconhecidas})")
print("pedido sem assinatura:   recusado,", falsa.status_code)
print(f"confirmação ao provedor: p50 {confirma[499]:.1f} ms, "
      f"p99 {confirma[989]:.1f} ms")
print(f"devolvidas pela vigia:   {sum(devolvidas)}")
print("na fila, feitas:        ",
      conta("SELECT count(*) FROM fila "
            "WHERE estado = 'feito'"))
print("rascunhos gravados:     ",
      conta("SELECT count(*) FROM rascunhos"))
print("trabalhadas duas vezes: ",
      conta("SELECT count(*) FROM fila WHERE tentativas > 1"))
