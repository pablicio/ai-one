"""Quem pode ler o quê, e o regulamento de que temporada."""

# cada perfil lê os pedaços do próprio perfil e dos de baixo
PODE_LER = {"torcedor": {"torcedor"},
            "comissao": {"torcedor", "comissao"},
            "medico": {"torcedor", "comissao", "medico"}}


def temporada(dia):
    """A temporada vigente: o regulamento novo vale a partir
    de 1º de janeiro."""
    return dia.year


def filtro(perfil, dia):
    """A função que diz se um pedaço pode ir para a resposta
    de quem tem esse perfil, nesse dia."""
    ano = temporada(dia)

    def passa(pedaco):
        if pedaco["perfil"] not in PODE_LER[perfil]:
            return False
        if pedaco["documento"] == "regulamento":
            return pedaco["temporada"] == ano
        return True

    return passa
