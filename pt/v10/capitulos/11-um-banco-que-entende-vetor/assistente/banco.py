"""Os pedaços e os vetores no PostgreSQL, com o pgvector."""
import psycopg
from pgvector.psycopg import register_vector

from assistente.conversa import BANCO

CRIA = """
CREATE EXTENSION IF NOT EXISTS vector;
DROP TABLE IF EXISTS pedacos;
CREATE TABLE pedacos (
    id text PRIMARY KEY,
    documento text,        -- regulamento, guia, observacao...
    temporada int,         -- NULL: vale para todas
    secao text,
    artigo int,
    perfil text,           -- quem pode ler: torcedor, ...
    texto text,
    vetor vector({dim}))"""


def conecta():
    db = psycopg.connect(BANCO, autocommit=True)
    db.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(db)
    return db


def cria(db, dim):
    db.execute(CRIA.format(dim=dim))


def guarda(db, pedacos, vetores):
    """Insere os pedaços com os vetores, de uma vez só."""
    colunas = ["id", "documento", "temporada", "secao",
               "artigo", "perfil", "texto"]
    copia = ("COPY pedacos (" + ", ".join(colunas)
             + ", vetor) FROM STDIN WITH (FORMAT BINARY)")
    with db.cursor() as cur, cur.copy(copia) as cp:
        cp.set_types(["text", "text", "int4", "text", "int4",
                      "text", "text", "vector"])
        for p, v in zip(pedacos, vetores):
            cp.write_row([p.get(c) for c in colunas] + [v])


def busca(db, vetor, k=5, onde="TRUE", parametros=()):
    """Os k pedaços mais próximos pelo cosseno, com filtro."""
    return db.execute(
        f"SELECT id, 1 - (vetor <=> %s) AS nota FROM pedacos"
        f" WHERE {onde} ORDER BY vetor <=> %s LIMIT %s",
        (vetor, *parametros, vetor, k)).fetchall()
