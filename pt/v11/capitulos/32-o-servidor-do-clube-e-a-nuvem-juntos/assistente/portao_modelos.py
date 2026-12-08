"""O portão de modelos: para cada mensagem, decide se ela vai
ao servidor do clube ou à nuvem, e a que nuvem. Só pergunta
de regra pública sai de casa; só sai quando a fila do clube
passa do limite; e nunca depois que o teto de gasto acaba."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Nuvem:
    nome: str
    lidos: float          # R$ por milhão de tokens lidos
    escritos: float       # R$ por milhão de tokens escritos
    no_ar: bool = True


class Portao:
    def __init__(self, nuvens, limite_fila=120, teto=50.0,
                 cota_hora=6, so_regras=True):
        self.nuvens = nuvens          # em ordem: principal, …
        self.so_regras = so_regras    # só regra pública sai
        self.limite_fila = limite_fila  # segundos de espera
        self.teto, self.gasto = teto, 0.0
        self.cota_hora = cota_hora
        self.por_fone = defaultdict(int)  # (fone, hora): n

    def decide(self, msg, espera_local):
        """O destino de uma mensagem: "clube" ou uma nuvem."""
        if self.so_regras and msg["rota"] != "fixo":
            return "clube"        # cadastro e pessoa: em casa
        if espera_local <= self.limite_fila:
            return "clube"        # o clube dá conta
        if self.gasto >= self.teto:
            return "clube"        # o teto acabou: espera
        chave = (msg["telefone"], msg["quando"].hour)
        if self.por_fone[chave] >= self.cota_hora:
            return "clube"        # o mesmo torcedor, de novo
        for nuvem in self.nuvens:
            if nuvem.no_ar:
                self.por_fone[chave] += 1
                return nuvem.nome
        return "clube"            # todas fora do ar

    def cobra(self, nome, lidos, escritos):
        n = next(n for n in self.nuvens if n.nome == nome)
        custo = (lidos * n.lidos
                 + escritos * n.escritos) / 1e6
        self.gasto += custo
        return custo
