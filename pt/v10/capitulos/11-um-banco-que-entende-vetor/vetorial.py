import json
import random
import time

import numpy as np

from assistente import banco
from assistente.pedacos import DOCS, todos
from assistente.vetores import Embedding
from dados.perguntas_kelly import PERGUNTAS

pedacos = todos()
for p in pedacos:
    p["perfil"] = "torcedor"
fichas = [{"id": f"ficha-{i}", "documento": "observacao",
           "temporada": o["temporada"], "perfil": "comissao",
           "texto": o["texto"]}
          for i, o in enumerate(json.loads(
              (DOCS / "observacoes.json").read_text("utf-8")))]
base = pedacos + fichas

emb = Embedding("e5-small")
inicio = time.time()
vetores = emb.documentos([p["texto"] for p in base])
print(f"{len(base)} pedaços em vetores de {vetores.shape[1]} "
      f"números: {time.time() - inicio:.0f} s")
db = banco.conecta()
banco.cria(db, vetores.shape[1])
banco.guarda(db, base, vetores)

# as perguntas: as da Kelly e outras sobre as fichas
rng = random.Random(7)
consultas = [p for p, _ in PERGUNTAS] + [
    f"como jogou o camisa {rng.randint(1, 30)} contra o "
    f"{rng.choice(['Tapajós', 'Cametá', 'Marabá'])} em "
    f"{rng.randint(2017, 2026)}?" for _ in range(40)]
qs = emb.perguntas(consultas)


def rodada(k=10):
    """Os k primeiros de cada consulta e o tempo médio."""
    inicio = time.time()
    ids = [[i for i, _ in banco.busca(db, q, k)] for q in qs]
    return ids, (time.time() - inicio) / len(qs) * 1000


exatos, ms = rodada()
print(f"\nbusca exata: {ms:.1f} ms por consulta")
inicio = time.time()
db.execute("CREATE INDEX ON pedacos USING hnsw "
           "(vetor vector_cosine_ops) "
           "WITH (m = 16, ef_construction = 64)")
tamanho = db.execute("SELECT pg_size_pretty(pg_relation_size("
                     "'pedacos_vetor_idx'))").fetchone()[0]
print(f"índice HNSW: {time.time() - inicio:.1f} s, {tamanho}")


def revocacao(aprox, exatos):
    acertos = sum(len(set(a) & set(e))
                  for a, e in zip(aprox, exatos))
    return acertos / (10 * len(exatos))


print("               revocação@10")
print("ef_search   da Kelly  das fichas   ms por consulta")
for ef in (10, 40, 200):
    db.execute(f"SET hnsw.ef_search = {ef}")
    aprox, ms = rodada()
    kelly = revocacao(aprox[:60], exatos[:60])
    fichas = revocacao(aprox[60:], exatos[60:])
    print(f"{ef:9d} {kelly:10.3f} {fichas:11.3f} {ms:17.1f}")

# por que as fichas ficam baixo: quantas empatam com a 10ª?
notas = qs[60:] @ vetores.T
decima = np.sort(notas, axis=1)[:, -10:-9]
empates = (notas >= decima - 0.001).sum(axis=1).mean()
print(f"\nnas perguntas das fichas, {empates:.0f} pedaços")
print("ficam a menos de 0,001 do 10º colocado")

# o filtro depois do índice: quantos sobram?
db.execute("SET hnsw.ef_search = 40")
filtro = "documento = %s"
for modo in ("off", "relaxed_order"):
    db.execute(f"SET hnsw.iterative_scan = {modo}")
    n = [len(banco.busca(db, q, 5, filtro, ("guia",)))
         for q in qs[:60]]
    print(f"\nsó o guia, iterative_scan = {modo}:")
    print(f"  {sum(n) / len(n):.1f} de 5 resultados em média")

# o conserto: um índice para o que cada perfil lê
db.execute("DROP INDEX pedacos_vetor_idx")
for perfil in ("torcedor", "comissao"):
    db.execute("CREATE INDEX ON pedacos USING hnsw (vetor "
               f"vector_cosine_ops) WHERE perfil = '{perfil}'")
db.execute("SET hnsw.iterative_scan = off")


def do_torcedor():
    inicio = time.time()
    ids = [[i for i, _ in banco.busca(db, q, 10, "perfil = %s",
                                      ("torcedor",))]
           for q in qs[:60]]
    return ids, (time.time() - inicio) / 60 * 1000


db.execute("SET enable_indexscan = off")        # exata
exatos_t, _ = do_torcedor()
db.execute("SET enable_indexscan = on")
aprox_t, ms = do_torcedor()
print("\níndice só do torcedor, ef_search 40:")
print(f"  revocação {revocacao(aprox_t, exatos_t):.3f}, "
      f"{ms:.1f} ms")
plano = " ".join(l for l, in db.execute(
    "EXPLAIN SELECT id FROM pedacos WHERE perfil = 'torcedor' "
    "ORDER BY vetor <=> %s LIMIT 10", (qs[0],)))
print("o plano usa o índice:", "Index Scan" in plano)
