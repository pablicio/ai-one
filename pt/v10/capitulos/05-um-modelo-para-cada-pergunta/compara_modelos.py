import httpx

from assistente.servidor import servidor
from dados.vinte import PERGUNTAS

MODELOS = {"0.8B": "Qwen3.5-0.8B-Q4_K_M.gguf",
           "2B": "Qwen3.5-2B-Q4_K_M.gguf",
           "4B": None}                  # o 4B já está no ar
TOTAL = {"clube": 6, "futebol": 7, "conta": 7}


def pergunta(url, texto, pensar):
    r = httpx.post(url + "/v1/chat/completions", timeout=900,
                   json={
        "messages": [{"role": "user", "content": texto}],
        "temperature": 0,
        "max_tokens": 1500 if pensar else 250,
        "chat_template_kwargs": {"enable_thinking": pensar},
    }).json()
    t = r["timings"]
    saida = r["choices"][0]["message"]["content"] or ""
    return saida, (t["prompt_ms"] + t["predicted_ms"]) / 1000


def acertou(resposta, chaves):
    return any(c.lower() in resposta.lower() for c in chaves)


print("modelo  pensar  clube  futebol  conta"
      "   segundos/pergunta")
for nome, arquivo in MODELOS.items():
    proc = servidor(arquivo) if arquivo else None
    url = ("http://localhost:8081" if arquivo
           else "http://llm:8080")
    for pensar in (False, True):
        acertos = dict.fromkeys(TOTAL, 0)
        tempo = n = 0
        for categoria, texto, chaves in PERGUNTAS:
            if pensar and categoria != "conta":
                continue                # pensar só nas contas
            resposta, segundos = pergunta(url, texto, pensar)
            acertos[categoria] += acertou(resposta, chaves)
            tempo, n = tempo + segundos, n + 1
        celulas = [f"{acertos[c]}/{TOTAL[c]}"
                   if not pensar or c == "conta" else "-"
                   for c in TOTAL]
        print(f"{nome:6s}  {'sim' if pensar else 'não':6s} "
              f"{celulas[0]:>5s} {celulas[1]:>8s} "
              f"{celulas[2]:>6s} {tempo / n:12.1f}")
    if proc:
        proc.terminate()
        proc.wait()
