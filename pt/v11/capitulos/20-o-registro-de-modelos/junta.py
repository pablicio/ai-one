"""Junta o adaptador do roteador (cap. 28 do volume 10) aos
pesos do Qwen3-0.6B, confere que a conta é W + (alfa/r)·B·A e
que as rotas não mudam, e grava o modelo junto."""
import hashlib
import time
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging

from assistente.rotulos import classifica
from dados.mensagens import mensagens

logging.disable_progress_bar()       # a saída sem barras
NOME = "Qwen/Qwen3-0.6B"
SAIDA = Path("/cache/ai-one-v11/roteador-junto")
pesos = Path("adaptador_rotas/adapter_model.safetensors")
impressao = hashlib.sha256(pesos.read_bytes()).hexdigest()
print(f"adaptador: {pesos.stat().st_size / 1e6:.1f} MB, "
      f"impressão {impressao[:12]}")

tok = AutoTokenizer.from_pretrained(NOME)
base = AutoModelForCausalLM.from_pretrained(
    NOME, dtype=torch.float32)
com = PeftModel.from_pretrained(base, "adaptador_rotas")
com.eval()

# uma camada, à mão: W + (alfa / r) · B · A
q = com.base_model.model.model.layers[0].self_attn.q_proj
W = q.base_layer.weight.detach().clone()
A = q.lora_A["default"].weight.detach()
B = q.lora_B["default"].weight.detach()
escala = q.scaling["default"]
a_mao = W + escala * (B @ A)
print(f"q_proj da camada 0: W {tuple(W.shape)}, "
      f"B {tuple(B.shape)},")
print(f"  A {tuple(A.shape)}, alfa/r = {escala}")

teste = mensagens()
antes = [classifica(com, tok, m["texto"]) for m in teste]

junto = com.merge_and_unload()
novo = junto.model.layers[0].self_attn.q_proj.weight
print(f"maior diferença entre a conta à mão e o peso "
      f"junto: {(novo - a_mao).abs().max().item():.1e}")

inicio = time.time()
depois = [classifica(junto, tok, m["texto"]) for m in teste]
s = (time.time() - inicio) / len(teste)
iguais = sum(a == d for a, d in zip(antes, depois))
certas = sum(d == m["rota"] for d, m in zip(depois, teste))
print(f"rotas iguais com o adaptador ao lado e junto: "
      f"{iguais}/100")
print(f"junto: {certas}/100 certas, {s:.2f} s cada")

junto.to(torch.bfloat16).save_pretrained(SAIDA)
tok.save_pretrained(SAIDA)
tamanho = sum(f.stat().st_size for f in SAIDA.iterdir())
print(f"gravado em {SAIDA}: {tamanho / 1e9:.2f} GB")
