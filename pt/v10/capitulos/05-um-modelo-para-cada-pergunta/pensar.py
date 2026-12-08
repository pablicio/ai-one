import httpx

from assistente.servidor import servidor
from dados.vinte import PERGUNTAS

URL = "http://localhost:8081/v1/chat/completions"
PENSAR = {"enable_thinking": True}
CONTAS = [p for p in PERGUNTAS if p[0] == "conta"][:3]
proc = servidor("Qwen3.5-2B-Q4_K_M.gguf")
print("conta  tokens  parou por  raciocínio  resposta  certa")
for i, (_, texto, chaves) in enumerate(CONTAS, 1):
    pedido = {"messages": [{"role": "user", "content": texto}],
              "temperature": 0, "max_tokens": 1500,
              "chat_template_kwargs": PENSAR}
    r = httpx.post(URL, json=pedido, timeout=900).json()
    escolha = r["choices"][0]
    resposta = escolha["message"].get("content") or ""
    pensou = escolha["message"].get("reasoning_content") or ""
    certa = any(c in resposta for c in chaves)
    print(f"{i:5d} {r['usage']['completion_tokens']:7d}"
          f"  {escolha['finish_reason']:9s}"
          f" {len(pensou):6d} car. {len(resposta):5d} car."
          f"  {'sim' if certa else 'não'}")
proc.terminate()
