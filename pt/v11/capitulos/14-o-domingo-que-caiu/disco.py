"""O disco do servidor, hora a hora, de 1º de março até
encher. Dois registros em nível de depuração, esquecidos
ligados desde o capítulo 5: cada trabalhador anota cada
consulta à fila vazia, cinco por segundo; e cada mensagem é
anotada por completo, com o pedido."""
import datetime as dt
from collections import Counter

from dados.trafego import temporada

LIVRE = 5.845e9               # bytes livres em 1º de março
TRABALHADORES, POR_SEGUNDO = 4, 5   # consultas à fila vazia
LINHA_VAZIA = 120             # bytes por linha "fila vazia"
POR_MENSAGEM = 4_800          # bytes do pedido e da resposta

por_hora = Counter(m["quando"].replace(minute=0, second=0)
                   for m in temporada())
hora, usado = dt.datetime(2026, 3, 1), 0.0
fixo_hora = TRABALHADORES * POR_SEGUNDO * 3600 * LINHA_VAZIA
while usado < LIVRE:
    antes = usado
    usado += fixo_hora + por_hora[hora] * POR_MENSAGEM
    if usado >= LIVRE:
        falta = (LIVRE - antes) / (usado - antes)
        cheio = hora + dt.timedelta(hours=falta)
    hora += dt.timedelta(hours=1)
dia_vazia = fixo_hora * 24 / 1e6
dia_msgs = sum(por_hora.values()) * POR_MENSAGEM / 63 / 1e6
print(f"por dia, só da fila vazia: {dia_vazia:.0f} MB")
print(f"por dia, das mensagens (média): {dia_msgs:.0f} MB")
print(f"o disco enche em {cheio:%d/%m às %Hh%M}")
