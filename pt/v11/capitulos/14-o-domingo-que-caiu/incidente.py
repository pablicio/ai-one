"""O domingo do segundo clássico, 28 de março: a linha do
tempo do incidente, as mensagens que chegaram com o banco
parado e o pedaço do orçamento de erro do mês que gastaram."""
import datetime as dt

from dados.trafego import temporada

d = lambda h, m: dt.datetime(2026, 3, 28, h, m)
LINHA = [(d(15, 45), "o disco enche; o banco para de gravar"),
         (d(15, 50), "o alarme de queima toca no celular"),
         (d(16, 5), "o Rômulo vê o alarme e corre"),
         (d(16, 12), "diagnóstico: disco cheio de log"),
         (d(16, 20), "log antigo apagado; o banco volta"),
         (d(16, 22), "o webhook volta a aceitar"),
         (d(16, 41), "a fila esvazia")]
for (antes, _), (depois, o_que) in zip([LINHA[0]] + LINHA,
                                       LINHA):
    passou = (depois - antes).seconds // 60
    print(f"{depois:%Hh%M}  +{passou:2d} min  {o_que}")

fora, volta = LINHA[0][0], LINHA[5][0]
marco = [m for m in temporada() if m["quando"].month == 3]
atingidas = [m for m in marco if fora <= m["quando"] < volta]
print(f"\nfora do ar: {(volta - fora).seconds // 60} minutos")
print(f"mensagens que chegaram nesse tempo: {len(atingidas)}")
print(f"mensagens em março: {len(marco)}")
gasto = len(atingidas) / (0.01 * len(marco))
print(f"orçamento do mês (1%) gasto: {gasto:.0%}")
print(f"tempo para detectar: "
      f"{(LINHA[1][0] - fora).seconds // 60} min; para "
      f"recuperar: {(volta - fora).seconds // 60} min")
