import json

from openai import OpenAI

from assistente.servidor import servidor
from estruturado import rodada

proc = servidor("Qwen3.5-0.8B-Q4_K_M.gguf")
pequeno = OpenAI(base_url="http://localhost:8081/v1",
                 api_key="local")
print("0,8B, temperatura 0,8:")
falhas = rodada(["pedido", "gramática"], pequeno, 0.8)
proc.terminate()
for saida, erro in falhas.get("pedido", [])[:3]:
    print(f"\n{erro}:\n{saida[:200]}")
