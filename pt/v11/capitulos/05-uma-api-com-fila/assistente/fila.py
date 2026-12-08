"""A fila das mensagens, numa tabela do PostgreSQL: o webhook
põe, os trabalhadores tiram. A chave é o id que o provedor dá
à mensagem: a mesma mensagem entregue duas vezes entra uma."""
import psycopg
from psycopg.types.json import Jsonb

from assistente.conversa import BANCO

CRIA = """
CREATE TABLE IF NOT EXISTS fila (
    id text PRIMARY KEY,          -- o id do provedor
    corpo jsonb NOT NULL,
    estado text NOT NULL DEFAULT 'esperando',
    tentativas int NOT NULL DEFAULT 0,
    chegou timestamptz NOT NULL DEFAULT now(),
    pego timestamptz);
CREATE INDEX IF NOT EXISTS fila_espera
    ON fila (chegou) WHERE estado = 'esperando'"""

PEGA = """
UPDATE fila SET estado = 'trabalhando', pego = now(),
                tentativas = tentativas + 1
WHERE id = (SELECT id FROM fila
            WHERE estado = 'esperando'
            ORDER BY chegou
            LIMIT 1
            FOR UPDATE SKIP LOCKED)
RETURNING id, corpo"""


def conecta():
    db = psycopg.connect(BANCO, autocommit=True)
    db.execute(CRIA)
    return db


def poe(db, id, corpo):
    """Põe a mensagem na fila; devolve False se ela já estava
    (o provedor entregou de novo)."""
    r = db.execute(
        "INSERT INTO fila (id, corpo) VALUES (%s, %s) "
        "ON CONFLICT (id) DO NOTHING RETURNING id",
        (id, Jsonb(corpo))).fetchone()
    return r is not None


def pega(db):
    """A mensagem mais antiga que ninguém está trabalhando, ou
    None. Dois trabalhadores nunca pegam a mesma."""
    return db.execute(PEGA).fetchone()


def termina(db, id):
    db.execute("UPDATE fila SET estado = 'feito' "
               "WHERE id = %s", (id,))


def devolve_presas(db, segundos=120):
    """Devolve à fila o que um trabalhador pegou e não
    terminou: ele caiu no meio. Devolve quantas eram."""
    return db.execute(
        "UPDATE fila SET estado = 'esperando' "
        "WHERE estado = 'trabalhando' "
        "AND pego < now() - make_interval(secs => %s)",
        (segundos,)).rowcount
