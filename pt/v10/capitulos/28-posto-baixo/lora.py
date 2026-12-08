import random
import time
from collections import Counter

import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

from assistente.rotulos import classifica, exemplo
from dados.mensagens import mensagens
from dados.treino_rotas import treino

torch.manual_seed(0)
random.seed(0)
NOME = "Qwen/Qwen3-0.6B"
tok = AutoTokenizer.from_pretrained(NOME)
modelo = AutoModelForCausalLM.from_pretrained(
    NOME, dtype=torch.float32)
teste = mensagens()


def mede(rotulo):
    inicio = time.time()
    previstas = [classifica(modelo, tok, m["texto"])
                 for m in teste]
    s = (time.time() - inicio) / len(teste)
    pares = list(zip(previstas, teste))
    certas = sum(p == m["rota"] for p, m in pares)
    erros = Counter((m["rota"], p) for p, m in pares
                    if p != m["rota"])
    print(f"{rotulo}: {certas}/{len(teste)} certas, "
          f"{s:.2f} s cada")
    for (certa, prevista), n in erros.most_common():
        print(f"  {n:2d} de {certa} mandadas para {prevista}")


modelo.eval()
mede("0,6B antes")

config = LoraConfig(r=8, lora_alpha=16, lora_dropout=0.05,
                    target_modules=["q_proj", "k_proj",
                                    "v_proj", "o_proj"])
modelo = get_peft_model(modelo, config)
treinaveis = sum(p.numel() for p in modelo.parameters()
                 if p.requires_grad)
total = sum(p.numel() for p in modelo.parameters())
print(f"\nparâmetros treinados: {treinaveis:,} de {total:,} "
      f"({100 * treinaveis / total:.2f}%)".replace(",", "."))

lote = [exemplo(tok, t, r) for t, r in treino()]
otimizador = torch.optim.AdamW(
    [p for p in modelo.parameters() if p.requires_grad],
    lr=2e-4)
modelo.train()
inicio = time.time()
for epoca in range(1, 4):
    random.shuffle(lote)
    soma = 0.0
    for ids, rotulos in lote:          # um exemplo por passo
        saida = modelo(input_ids=torch.tensor([ids]),
                       labels=torch.tensor([rotulos]))
        saida.loss.backward()
        otimizador.step()
        otimizador.zero_grad()
        soma += saida.loss.item()
    print(f"época {epoca}: erro médio {soma / len(lote):.3f}")
print(f"treino: {(time.time() - inicio) / 60:.1f} min")

modelo.eval()
mede("\n0,6B com LoRA")
modelo.save_pretrained("adaptador_rotas")
