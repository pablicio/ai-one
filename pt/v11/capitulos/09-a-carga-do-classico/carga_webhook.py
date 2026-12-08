"""Sobe o webhook e dispara o Locust contra ele por 30
segundos, com 50 torcedores de mentira. Lê o resumo que o
Locust grava e imprime o que importa."""
import csv
import subprocess
import time

import httpx

from assistente import fila

fila.conecta().execute("TRUNCATE fila")
api = subprocess.Popen(
    ["uvicorn", "assistente.api:app", "--port", "8000",
     "--workers", "2", "--log-level", "warning"])
while True:
    try:
        httpx.get("http://localhost:8000/saude")
        break
    except httpx.HTTPError:
        time.sleep(0.5)

subprocess.run(["locust", "-f", "locustfile.py", "--headless",
                "-u", "50", "-r", "50", "-t", "30s",
                "--host", "http://localhost:8000",
                "--csv", "carga", "--only-summary"],
               capture_output=True)
api.terminate()

with open("carga_stats.csv", encoding="utf-8") as f:
    linha = next(r for r in csv.DictReader(f)
                 if r["Name"] == "Aggregated")
print(f"pedidos:          {int(linha['Request Count'])}")
print(f"falhas:           {int(linha['Failure Count'])}")
print(f"por segundo:      {float(linha['Requests/s']):.0f}")
print(f"mediana:          {linha['50%']} ms")
print(f"p99:              {linha['99%']} ms")
na_fila = fila.conecta().execute(
    "SELECT count(*) FROM fila").fetchone()[0]
print(f"na fila, depois:  {na_fila}")
