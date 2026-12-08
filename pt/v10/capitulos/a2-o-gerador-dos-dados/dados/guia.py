"""O guia do torcedor no Ninho."""

TEXTO = """
## Portões
Os portões abrem duas horas antes do início do jogo. O portão
7, na Rua Pedro Miranda, é exclusivo de sócios; os portões 1 a
4 atendem os ingressos avulsos dos setores A, B e C; o portão 9
é do setor D, dos visitantes.

## Setores
O setor A tem as cadeiras numeradas, cobertas, de frente para o
campo. Os setores B1 e B2 são a arquibancada coberta, atrás dos
bancos de reservas. O setor C é a arquibancada descoberta,
atrás do gol da Pedro Miranda. O setor D, atrás do outro gol, é
dos visitantes.

## Capacidade
O Ninho tem 22 mil lugares: 2 mil no setor A, 8 mil nos setores
B1 e B2, 9 mil no setor C e 3 mil no setor D.

## Acessibilidade
Há lugares para cadeirantes e acompanhantes nos setores A e B1,
com acesso pelo portão 2 e rampa até a arquibancada.

## Crianças
Crianças menores de 3 anos não pagam se ficarem no colo.
Menores de 12 anos só entram acompanhados de um responsável
maior de idade.

## Chuva
Em dia de chuva, o setor C fica descoberto: leve capa, porque
guarda-chuva não entra.

## Alimentação
Os bares do setor A e dos setores B funcionam desde a abertura
dos portões. É proibida a venda de bebida alcoólica no estádio.

## Saída
Ao fim do jogo, a torcida visitante sai primeiro, pelo portão
9, escoltada; os outros portões abrem quinze minutos depois.
"""


def itens():
    """Lista de (título, texto)."""
    itens = []
    for bloco in TEXTO.strip().split("\n## "):
        bloco = bloco.removeprefix("## ")
        titulo, _, texto = bloco.partition("\n")
        itens.append((titulo, " ".join(texto.split())))
    return itens
