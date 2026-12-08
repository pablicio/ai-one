"""As notas da Dona Raimunda: 100 respostas do gabarito,
sorteadas, corrigidas à mão contra a referência, com o
critério da secretaria — informação inventada a mais é erro, e
recusar o que tem resposta também. No livro, quem leu as 100
respostas foi o autor, com esse critério."""
import random

AMOSTRA = sorted(random.Random(18).sample(range(300), 100))
ERRADAS = {1, 3, 37, 52, 66, 74, 104, 131, 155, 187, 224, 240,
           244, 245, 247, 248, 252, 253, 254, 255}
NOTAS = {i: "errada" if i in ERRADAS else "certa"
         for i in AMOSTRA}
