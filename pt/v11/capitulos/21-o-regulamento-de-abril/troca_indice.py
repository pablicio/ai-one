"""Troca o índice de março pelo de abril com a torcida
perguntando o tempo todo: quantas buscas falharam, quantas
pegaram cada versão e o que recebeu a pergunta da final."""
import threading
import time
from collections import Counter

from assistente import indice_versionado as iv
from assistente.vetores import Embedding
from dados.abril import EXCECAO, abril, marco

PERGUNTAS = ["sócio prata tem check-in na final?",
             "que horas abre o portão?",
             "quanto custa o plano ouro?"]
emb = Embedding("e5-small")
vetores = emb.perguntas(PERGUNTAS)
db = iv.conecta()


def monta(pedacos, origem):
    textos = [p["texto"] for p in pedacos]
    inicio = time.time()
    vetores_docs = emb.documentos(textos)
    v = iv.constroi(db, pedacos, vetores_docs, origem)
    return v, time.time() - inicio


def tem_excecao(linhas):
    return any(EXCECAO in texto for _, texto in linhas)


v_marco, _ = monta(marco(), "regulamento 2026")
iv.ativa(db, v_marco)

buscas = []    # (versão, segundos, da final?, regra nova?)
parar = threading.Event()


def torcida():
    """Uma busca a cada 20 ms, numa conexão própria."""
    con, i = iv.conecta(), 0
    while not parar.is_set():
        inicio = time.time()
        try:
            versao, linhas = iv.busca(con, vetores[i % 3])
            final = i % 3 == 0
            nova = final and tem_excecao(linhas)
            buscas.append((versao, time.time() - inicio,
                           final, nova))
        except Exception:
            buscas.append(("erro", time.time() - inicio,
                           False, False))
        i += 1
        time.sleep(0.02)


fio = threading.Thread(target=torcida)
fio.start()
try:
    time.sleep(2)
    v_abril, segundos = monta(abril(), "resolução de 12/4")
    _, linhas = iv.busca(db, vetores[0], versao=v_abril)
    assert tem_excecao(linhas), "a regra nova não aparece"
    iv.ativa(db, v_abril)
    time.sleep(2)
finally:                  # a torcida para mesmo se algo falhar
    parar.set()
    fio.join()

print(f"março {v_marco}, abril {v_abril} "
      f"(abril construído em {segundos:.1f} s)")
por_versao = Counter(v for v, *_ in buscas)
lenta = max(s for _, s, *_ in buscas) * 1000
print(f"buscas: {len(buscas)}, erros: {por_versao['erro']}, "
      f"mais lenta: {lenta:.0f} ms")
for versao in (v_marco, v_abril):
    finais = [n for v, _, f, n in buscas if v == versao and f]
    print(f"  {versao}: {por_versao[versao]} buscas; "
          f"da final com a regra nova: "
          f"{sum(finais)} de {len(finais)}")
