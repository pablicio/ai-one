"""As medidas da busca: revocação em k e posto recíproco."""


def revocacao(ranking, relevantes, k=5):
    """A fração dos pedaços relevantes entre os k primeiros."""
    achados = set(ranking[:k]) & set(relevantes)
    return len(achados) / len(relevantes)


def posto_reciproco(ranking, relevantes):
    """1 / a posição do primeiro relevante; 0 se não vier."""
    for posicao, pedaco in enumerate(ranking, 1):
        if pedaco in relevantes:
            return 1 / posicao
    return 0.0


def avalia(busca, perguntas, k=5):
    """Revocação em k e MRR médios de uma função de busca que
    recebe a pergunta e devolve os ids em ordem."""
    rev = mrr = 0
    for pergunta, relevantes in perguntas:
        ranking = busca(pergunta)
        rev += revocacao(ranking, relevantes, k)
        mrr += posto_reciproco(ranking, relevantes)
    return rev / len(perguntas), mrr / len(perguntas)
