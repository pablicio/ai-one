"""O assistente de ponta a ponta: busca por vetor, os cinco
trechos no pedido, a resposta com citação e a nota da busca."""
import time

from assistente import resposta


def atende(pergunta, busca, k=5, sistema=None):
    """Devolve um dicionário com tudo o que a avaliação usa."""
    inicio = time.time()
    ids = busca.vetor(pergunta)[:k]
    q = busca.emb.perguntas([pergunta])[0]
    nota = float((busca.docs @ q).max())   # o maior cosseno
    achados = [busca.por_id[i] for i in ids]
    texto, citados, uso = resposta.responde(
        pergunta, achados, sistema=sistema)
    return {"pergunta": pergunta, "texto": texto,
            "achados": ids, "citados": citados,
            "nota_busca": round(nota, 4),
            "recusou": resposta.NAO_SEI[:14] in texto,
            "lidos": uso.prompt_tokens,
            "segundos": round(time.time() - inicio, 1)}
