"""Confere a pilha do volume: o servidor de modelo, o banco,
os documentos da Garça e o tráfego da temporada."""
import httpx
import psycopg

from assistente.conversa import BANCO
from assistente.llm import URL
from assistente.pedacos import DOCS
from dados.trafego import temporada

saude = httpx.get(URL.removesuffix("/v1") + "/health").json()
print("servidor de modelo:", saude["status"])
with psycopg.connect(BANCO) as db:
    versao = db.execute("SHOW server_version").fetchone()[0]
print("banco: PostgreSQL", versao.split()[0])
arquivos = sorted(p.name for p in DOCS.iterdir())
print(f"documentos da Garça: {len(arquivos)} arquivos")
print(f"tráfego da temporada: {len(temporada())} mensagens")
