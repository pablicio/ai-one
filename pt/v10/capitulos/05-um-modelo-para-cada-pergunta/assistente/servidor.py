"""Um servidor de modelo a mais, só para um programa, na porta
8081 do próprio contêiner."""
import subprocess
import time

import httpx


def servidor(arquivo, porta=8081):
    """Sobe o llama.cpp com o GGUF pedido e espera ficar
    pronto. Devolve o processo, para encerrar no fim."""
    proc = subprocess.Popen(
        ["llama", "serve", "-m", "/cache/modelos/" + arquivo,
         "--port", str(porta), "-t", "8", "-c", "4096",
         "--jinja"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while True:
        try:
            r = httpx.get(f"http://localhost:{porta}/health")
            if r.status_code == 200:
                return proc
        except httpx.HTTPError:
            pass
        time.sleep(1)
