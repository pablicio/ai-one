"""O laço de retreino do tom, de ponta a ponta para um
candidato: junta os dados, treina com DPO, avalia e registra a
tentativa no MLflow. O portão vem depois, em portao_tom.py.
uso: python retreino.py v10 | marco | minimo"""
import hashlib
import json
import random
import sys
import time

import mlflow
import torch
import torch.nn.functional as F
from peft import LoraConfig, get_peft_model

from tom import base, com_emoji, gera, logp, prefere, separa

BETA, TAXA, EPOCAS = 0.1, 5e-5, 3
nome = sys.argv[1]

# 1. os dados: os pares do v10 e, nos candidatos novos, as
#    correções de março (pares_marco ou pares_minimo)
treino, guardados, perguntas = separa()
pares = list(treino)
if nome != "v10":
    with open(f"pares_{nome}.json", encoding="utf-8") as f:
        pares += [tuple(p) for p in json.load(f)]
conteudo = json.dumps(sorted(pares), ensure_ascii=False)
impressao = hashlib.sha256(conteudo.encode()).hexdigest()[:12]

# 2. o treino: DPO com LoRA, como no capítulo 30 do volume 10
torch.manual_seed(0)
random.seed(0)
modelo = get_peft_model(base(), LoraConfig(
    r=8, lora_alpha=16, target_modules=[
        "q_proj", "k_proj", "v_proj", "o_proj"]))
modelo.eval()
with modelo.disable_adapter(), torch.no_grad():
    antes = [gera(modelo, q) for q in perguntas]
    ref = [(logp(modelo, q, b)[0].item(),
            logp(modelo, q, r)[0].item())
           for q, b, r in pares]
modelo.train()
otimizador = torch.optim.AdamW(
    [p for p in modelo.parameters() if p.requires_grad],
    lr=TAXA)
inicio = time.time()
for _ in range(EPOCAS):
    ordem = list(range(len(pares)))
    random.shuffle(ordem)
    for i in ordem:
        q, boa, ruim = pares[i]
        margem = ((logp(modelo, q, boa)[0] - ref[i][0])
                  - (logp(modelo, q, ruim)[0] - ref[i][1]))
        (-F.logsigmoid(BETA * margem)).backward()
        otimizador.step()
        otimizador.zero_grad()
minutos = (time.time() - inicio) / 60

# 3. a avaliação: pares guardados, emojis e as respostas
modelo.eval()
acertos = prefere(modelo, guardados)
depois = [gera(modelo, q) for q in perguntas]
emojis = com_emoji(depois)
arquivo = f"respostas_{nome}.json"
with open(arquivo, "w", encoding="utf-8") as f:
    json.dump([{"pergunta": q, "antes": a, "depois": d}
               for q, a, d in zip(perguntas, antes, depois)],
              f, ensure_ascii=False, indent=1)
modelo.save_pretrained(f"/cache/ai-one-v11/tom-{nome}")

# 4. o registro da tentativa
mlflow.set_tracking_uri("http://mlflow:5000")
mlflow.set_experiment("tom")
with mlflow.start_run(run_name=nome):
    mlflow.log_params({"dados": impressao,
                       "pares": len(pares), "beta": BETA,
                       "taxa": TAXA, "epocas": EPOCAS})
    mlflow.log_metrics({"prefere": acertos / len(guardados),
                        "emoji": emojis / len(perguntas),
                        "minutos": minutos})
    mlflow.log_artifact(arquivo)
print(f"{nome}: {len(pares)} pares (dados {impressao}), "
      f"treino {minutos:.1f} min")
print(f"  prefere a escolhida em {acertos}/{len(guardados)} "
      f"guardados; com emoji: {emojis} de {len(perguntas)}")
