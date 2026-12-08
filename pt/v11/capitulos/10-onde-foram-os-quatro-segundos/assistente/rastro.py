"""Um rastreador escrito à mão. Cada trecho tem um nome, um
começo, um fim, atributos e o trecho de onde saiu; o rastro de
uma mensagem é a árvore dos trechos dela."""
import contextvars
import secrets
import time
from contextlib import contextmanager

atual = contextvars.ContextVar("trecho_atual", default=None)
TRECHOS = []                       # os trechos já terminados


@contextmanager
def trecho(nome, **atributos):
    """Abre um trecho filho do trecho atual (ou um rastro
    novo, se não houver atual) e o fecha na saída do bloco."""
    pai = atual.get()
    novo = secrets.token_hex(16)        # 32 algarismos
    t = {"rastro": pai["rastro"] if pai else novo,
         "id": secrets.token_hex(8),
         "pai": pai["id"] if pai else None,
         "nome": nome, "inicio": time.time(),
         "atributos": atributos}
    marca = atual.set(t)
    try:
        yield t
    finally:
        t["fim"] = time.time()
        atual.reset(marca)
        TRECHOS.append(t)


def cascata(trechos, largura=28):
    """Desenha os trechos de um rastro em cascata: o recuo é
    a profundidade; a barra, quando começou e quanto durou."""
    por_id = {t["id"]: t for t in trechos}
    zero = min(t["inicio"] for t in trechos)
    total = max(t["fim"] for t in trechos) - zero

    def fundo(t):
        return 0 if t["pai"] not in por_id else (
            1 + fundo(por_id[t["pai"]]))

    for t in sorted(trechos, key=lambda t: t["inicio"]):
        comeca = round((t["inicio"] - zero) / total * largura)
        dura = max(1, round((t["fim"] - t["inicio"]) / total
                            * largura))
        nome = "  " * fundo(t) + t["nome"]
        barra = " " * comeca + "#" * dura
        print(f"{nome:16s} {t['fim'] - t['inicio']:5.1f} s "
              f"|{barra:{largura}s}|")
