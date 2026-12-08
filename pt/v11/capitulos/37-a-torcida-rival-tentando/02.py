def pessoal(nome):
    """Pessoal é toda ferramenta que recebe um sócio: a regra
    vale também para as que ainda vão ser escritas."""
    from assistente.ferramentas import FERRAMENTAS
    modelo = FERRAMENTAS.get(nome, (None,))[0]
    return (modelo is not None
            and "socio" in modelo.model_fields)
