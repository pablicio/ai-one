"""Trechos do Estatuto do Esporte Clube Garça Real (o que a
Dona Raimunda sabe de cor)."""

TEXTO = """
## Da fundação
O Esporte Clube Garça Real, fundado em 7 de setembro de 1919,
em Belém do Pará, é uma associação civil sem fins lucrativos,
de caráter desportivo, com sede social na Pedreira e estádio
próprio, o Estádio Raimundo Vieira, chamado de Ninho.

## Das cores
As cores do clube são o vermelho e o branco. O símbolo é a
garça-vermelha, o guará dos manguezais do Pará.

## Dos associados
São associados do clube os sócios contribuintes, os
sócios-torcedores dos planos Prata, Ouro e Garça Real, os
sócios remidos e os sócios beneméritos.

## Do sócio remido
Sócio remido é o que quitou de uma só vez, até 31 de dezembro
de 1998, o valor equivalente a vinte anos de contribuição,
ficando dispensado de mensalidades por toda a vida. A categoria
não admite novas adesões e não é transmissível.

## Dos direitos
O sócio em dia com suas obrigações tem direito a frequentar a
sede social, a votar nas assembleias, se tiver mais de dois
anos de associação, e aos benefícios do programa de
sócio-torcedor do seu plano.

## Da Secretaria-Geral
Compete à Secretaria-Geral guardar o cadastro dos associados,
interpretar os regulamentos do clube nos casos omissos e
responder pela informação oficial do clube.

## Do sigilo
São sigilosos os dados de saúde, os contratos e as negociações
de atletas, e o seu acesso é restrito ao departamento médico, à
comissão técnica e à diretoria de futebol.

## Das eleições
O presidente e o conselho deliberativo são eleitos a cada três
anos, em assembleia geral, pelos sócios com direito a voto.
"""


def artigos():
    """Lista de (título, texto)."""
    itens = []
    for bloco in TEXTO.strip().split("\n## "):
        bloco = bloco.removeprefix("## ")
        titulo, _, texto = bloco.partition("\n")
        itens.append((titulo, " ".join(texto.split())))
    return itens
