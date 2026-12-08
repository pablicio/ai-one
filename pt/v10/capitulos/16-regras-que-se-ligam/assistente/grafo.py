"""Um grafo das regras: artigos ligados pelos conceitos que
dividem e pelas remissões ("o prazo do Capítulo II", "o artigo
anterior"). A busca começa nos achados por vetor e anda pelas
ligações."""
import re
from collections import defaultdict

CONCEITOS = {
    "remido": r"remid",
    "acompanhante": r"acompanhante",
    "clássico": r"cl[aá]ssico|Tucunaré",
    "check-in": r"check-in",
    "dependente": r"dependente|filho|neto",
    "ouro": r"\bouro\b",
    "prata": r"\bprata\b",
    "ingresso": r"ingresso",
    "desconto": r"desconto",
    "caravana": r"caravana",
    "meia": r"\bmeia",
    "setor": r"setor|cobert|cadeira",
    "pagamento": r"boleto|atras|mensalidade|pag",
    "transferência": r"transfer|passar",
    "copa": r"Série C|Copa do Brasil",
}


def conceitos(texto):
    return {c for c, p in CONCEITOS.items()
            if re.search(p, texto, re.I)}


class Grafo:
    def __init__(self, pedacos):
        self.pedacos = {p["id"]: p for p in pedacos}
        self.de = {i: conceitos(p["texto"])
                   for i, p in self.pedacos.items()}
        self.remete = defaultdict(set)   # remissões explícitas
        regs = [p for p in pedacos
                if p["documento"] == "regulamento"]
        for p in regs:
            for cap in re.findall(r"Capítulo ([IVX]+)\b",
                                  p["texto"]):
                inicio = f"Capítulo {cap} "
                self.remete[p["id"]] |= {
                    q["id"] for q in regs
                    if q["secao"].startswith(inicio)}
            if "artigo anterior" in p["texto"]:
                n = p["artigo"]
                self.remete[p["id"]].add(
                    p["id"].replace(f"art{n}", f"art{n - 1}"))

    def arestas(self):
        ligacoes = sum(len(v) for v in self.remete.values())
        pares = sum(len(self.de[a] & self.de[b]) >= 2
                    for a in self.de for b in self.de if a < b)
        return ligacoes, pares

    def expande(self, pergunta, ranking, k=6, sementes=3):
        """As sementes, os artigos a que elas remetem e os que
        dividem dois conceitos com a pergunta, na ordem da
        busca, até k pedaços."""
        escolhidos = list(ranking[:sementes])
        alvo = conceitos(pergunta) | self.de[ranking[0]]
        extra = set()
        for s in escolhidos:
            extra |= self.remete[s]
        extra |= {i for i in ranking
                  if len(self.de[i] & alvo) >= 2}
        for i in ranking:
            if len(escolhidos) == k:
                break
            if i in extra and i not in escolhidos:
                escolhidos.append(i)
        return escolhidos
