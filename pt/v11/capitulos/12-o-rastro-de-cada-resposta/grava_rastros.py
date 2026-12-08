"""Dez mensagens do caminho fixo do primeiro dia, com o modelo
de verdade, rastreadas e gravadas em rastros.json, para mandar
os mesmos rastros a duas ferramentas, uma de cada vez."""
import datetime as dt
import json
import time

from assistente import resposta
from assistente.recupera import Busca
from dados.trafego import do_dia

busca, rastros = Busca(), []
fixas = [m for m in do_dia(dt.date(2026, 3, 1))
         if m["rota"] == "fixo"][:10]
for m in fixas:
    comeco = time.time_ns()
    ids = busca.vetor(m["texto"])[:5]
    achou = time.time_ns()
    achados = [busca.por_id[i] for i in ids]
    texto, _, uso = resposta.responde(m["texto"], achados)
    fim = time.time_ns()
    modelo = {
        # as convenções do OpenTelemetry para modelos de IA...
        "gen_ai.request.model": "Qwen3.5-4B-Q4_K_M",
        "gen_ai.usage.input_tokens": uso.prompt_tokens,
        "gen_ai.usage.output_tokens": uso.completion_tokens,
        # ...e as do OpenInference, que o Phoenix lê
        "openinference.span.kind": "LLM",
        "llm.model_name": "Qwen3.5-4B-Q4_K_M",
        "llm.token_count.prompt": uso.prompt_tokens,
        "llm.token_count.completion": uso.completion_tokens,
        "input.value": m["texto"], "output.value": texto}
    rastros.append([
        {"nome": "mensagem", "inicio": comeco, "fim": fim,
         "pai": None, "atributos": {"mensagem.id": m["id"]}},
        {"nome": "busca", "inicio": comeco, "fim": achou,
         "pai": 0, "atributos": {"busca.trechos": len(ids)}},
        {"nome": "modelo", "inicio": achou, "fim": fim,
         "pai": 0, "atributos": modelo}])
    print(f"{m['id']}  {(fim - comeco) / 1e9:5.1f} s  "
          f"{uso.prompt_tokens} lidos, "
          f"{uso.completion_tokens} escritos")

with open("rastros.json", "w", encoding="utf-8") as f:
    json.dump(rastros, f, ensure_ascii=False)
