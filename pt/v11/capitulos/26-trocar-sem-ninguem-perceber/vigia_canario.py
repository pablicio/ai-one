"""O vigia do canário: a cada 2 segundos, olha os erros da
versão nova no porteiro; passou de 5% em pelo menos 5 pedidos,
fecha o canário. Imprime em quantos segundos voltou."""
import time

import httpx

PORTEIRO = "http://porteiro:8000"
LIMITE, MINIMO = 0.05, 5

inicio = time.time()
while time.time() - inicio < 120:
    s = httpx.get(f"{PORTEIRO}/situacao").json()
    nova = s["estado"]["nova"]
    total, erros = s["placar"].get(nova, [0, 0])
    if total >= MINIMO and erros / total > LIMITE:
        httpx.post(f"{PORTEIRO}/alvo",
                   json={"nova": None, "fracao": 0.0})
        segundos = time.time() - inicio
        print(f"canário fechado em {segundos:.0f} s: "
              f"{erros} erros em {total} pedidos")
        break
    time.sleep(2)
