"""O disjuntor: depois de falhas seguidas, para de chamar o
servidor por um tempo e responde na hora que ele está fora,
em vez de esperar o tempo limite de cada pedido."""
import time


class Aberto(Exception):
    """O disjuntor está aberto: nem tente agora."""


class Disjuntor:
    def __init__(self, falhas=5, pausa=30.0,
                 relogio=time.monotonic):
        self.limite, self.pausa = falhas, pausa
        self.relogio = relogio
        self.falhas, self.abriu = 0, None

    @property
    def estado(self):
        if self.abriu is None:
            return "fechado"            # tudo passa
        if self.relogio() - self.abriu < self.pausa:
            return "aberto"             # nada passa
        return "meio-aberto"            # passa um, de teste

    def chama(self, funcao, *args, **kw):
        if self.estado == "aberto":
            raise Aberto("servidor de modelo fora")
        try:
            resultado = funcao(*args, **kw)
        except Exception:
            self.falhas += 1
            if (self.estado == "meio-aberto"
                    or self.falhas >= self.limite):
                self.abriu = self.relogio()   # abre (de novo)
            raise
        self.falhas, self.abriu = 0, None     # fecha
        return resultado
