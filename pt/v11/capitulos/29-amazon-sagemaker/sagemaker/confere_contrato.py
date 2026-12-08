"""Confere o contêiner de inferência como o SageMaker faria:
espera o /ping dar 200, manda as cem mensagens para
/invocations e compara com a medida do capítulo 20."""
import sys
import time

import httpx

from dados.mensagens import mensagens

URL = "http://roteador-sm:8080"
inicio = time.time()
while True:
    try:
        if httpx.get(f"{URL}/ping").status_code == 200:
            break
    except httpx.TransportError:
        pass
    if time.time() - inicio > 300:   # o SageMaker desiste
        sys.exit("/ping não respondeu 200 em 5 minutos")
    time.sleep(0.5)
print(f"/ping respondeu 200 em {time.time() - inicio:.1f} s")

teste, certas, tempos = mensagens(), 0, []
for m in teste:
    r = httpx.post(f"{URL}/invocations",
                   json={"texto": m["texto"]}).json()
    certas += r["rota"] == m["rota"]
    tempos.append(r["segundos"])
print(f"/invocations: {certas}/{len(teste)} certas, "
      f"{sum(tempos) / len(tempos):.2f} s cada")
