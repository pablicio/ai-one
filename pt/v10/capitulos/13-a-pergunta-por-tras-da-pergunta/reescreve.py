import time

from assistente.llm import imprime, responde
from assistente.medidas import avalia
from assistente.recupera import Busca, base_atual, rrf
from dados.perguntas_kelly import PERGUNTAS

REESCREVE = ("Reescreva a mensagem do torcedor como uma "
             "pergunta formal sobre o regulamento do sócio-"
             "torcedor, com as palavras que o regulamento "
             "usaria. Responda só com a pergunta.")
VARIAS = ("Escreva três perguntas diferentes, uma por linha, "
          "que um regulamento de sócio-torcedor responderia, "
          "para entender a mensagem do torcedor. Só as "
          "perguntas.")
HIPOTESE = ("Escreva um artigo curto, de uma ou duas frases, "
            "de um regulamento de sócio-torcedor que "
            "responderia a mensagem do torcedor. Só o artigo.")


def pede(instrucao, pergunta):
    msgs = [{"role": "system", "content": instrucao},
            {"role": "user", "content": pergunta}]
    texto, _ = responde(msgs, temperature=0, max_tokens=120)
    return texto.strip()


def com_contexto(p):
    """O pedaço com o documento e a seção na frente."""
    ano = p["temporada"] or ""
    origem = f"{p['documento'].capitalize()} {ano}"
    return dict(p, texto=f"{origem.strip()} — {p['secao']}. "
                         + p["texto"])


busca = Busca()
busca_ctx = Busca([com_contexto(p) for p in base_atual()])


def tres(q):
    variantes = [v for v in pede(VARIAS, q).splitlines()
                 if v.strip()][:3]
    return rrf(busca.vetor(q),
               *[busca.vetor(v) for v in variantes])


tecnicas = {
    "pergunta crua": busca.vetor,
    "reescrita": lambda q: busca.vetor(pede(REESCREVE, q)),
    "três consultas": tres,
    "documento hipotético": lambda q: rrf(
        busca.vetor(q), busca.vetor(pede(HIPOTESE, q))),
    "pedaços com contexto": busca_ctx.vetor,
}
print("técnica               revocação@5    MRR  s/pergunta")
for nome, tecnica in tecnicas.items():
    inicio = time.time()
    rev, mrr = avalia(tecnica, PERGUNTAS)
    s = (time.time() - inicio) / len(PERGUNTAS)
    print(f"{nome:21s} {rev:12.2f} {mrr:6.2f} {s:11.1f}")

pergunta = ("égua, dá pra levar a mana no clássico se eu for "
            "de cadeira?")
print(f"\n{pergunta}")
imprime(f"  reescrita: {pede(REESCREVE, pergunta)}")
