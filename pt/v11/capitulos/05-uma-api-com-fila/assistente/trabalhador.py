"""O trabalhador: tira uma mensagem da fila, escreve o
rascunho, grava e marca como feita. Vários rodam ao mesmo
tempo, cada um com a sua conexão."""
import time

from assistente import fila

CRIA = """CREATE TABLE IF NOT EXISTS rascunhos (
    id text PRIMARY KEY,          -- o mesmo id da fila
    texto text NOT NULL,
    feito timestamptz NOT NULL DEFAULT now())"""


def grava(db, id, texto):
    """Grava o rascunho uma vez só: se a mensagem for
    trabalhada de novo, o segundo rascunho é ignorado."""
    return db.execute(
        "INSERT INTO rascunhos (id, texto) VALUES (%s, %s) "
        "ON CONFLICT (id) DO NOTHING", (id, texto)).rowcount


def trabalha(processa, parar=lambda: False, espera=0.2):
    """O laço de um trabalhador. `processa` recebe o corpo da
    mensagem e devolve o texto do rascunho."""
    db = fila.conecta()
    db.execute(CRIA)
    while not parar():
        item = fila.pega(db)
        if item is None:               # fila vazia: espera
            time.sleep(espera)
            continue
        id, corpo = item
        grava(db, id, processa(corpo))
        fila.termina(db, id)
