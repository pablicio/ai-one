import json
import random
import time
from pathlib import Path

import torch
import torch.nn.functional as F
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

from dados.pares_raimunda import PARES, SO_PERGUNTAS

torch.manual_seed(0)
random.seed(0)
NOME = "Qwen/Qwen3-0.6B"
BETA = 0.1
SISTEMA = """Você é o atendimento ao sócio da Garça Real, pelo
WhatsApp. Responda em até duas frases."""
tok = AutoTokenizer.from_pretrained(NOME)
modelo = get_peft_model(
    AutoModelForCausalLM.from_pretrained(NOME,
                                         dtype=torch.float32),
    LoraConfig(r=8, lora_alpha=16, target_modules=[
        "q_proj", "k_proj", "v_proj", "o_proj"]))


def prompt(pergunta):
    return tok.apply_chat_template(
        [{"role": "system", "content": SISTEMA},
         {"role": "user", "content": pergunta}],
        add_generation_prompt=True, tokenize=True,
        enable_thinking=False, return_dict=False)


def logp(pergunta, resposta):
    """Soma do log da probabilidade de cada token da resposta,
    e o número de tokens."""
    p = prompt(pergunta)
    r = tok(resposta + tok.eos_token,
            add_special_tokens=False)["input_ids"]
    saida = modelo(input_ids=torch.tensor([p + r]))
    lp = saida.logits[0, len(p) - 1:-1].log_softmax(-1)
    return lp.gather(1, torch.tensor(r)[:, None]).sum(), len(r)


@torch.no_grad()
def prefere(pares):
    """Em quantos pares o modelo dá à escolhida mais
    probabilidade por token que à rejeitada."""
    certos = 0
    for q, boa, ruim in pares:
        (a, na), (b, nb) = logp(q, boa), logp(q, ruim)
        certos += a / na > b / nb
    return certos


@torch.no_grad()
def gera(pergunta):
    p = torch.tensor([prompt(pergunta)])
    saida = modelo.generate(p, max_new_tokens=60,
                            do_sample=False)
    return tok.decode(saida[0, p.shape[1]:],
                      skip_special_tokens=True).strip()


random.shuffle(PARES)
treino, guardados = PARES[:30], PARES[30:]
perguntas = [q for q, _, _ in guardados] + SO_PERGUNTAS
modelo.eval()
with modelo.disable_adapter():
    print(f"antes: prefere a escolhida em "
          f"{prefere(guardados)}/{len(guardados)} guardados")
    antes = [gera(q) for q in perguntas]
    # o modelo de referência não muda: guarde as contas dele
    ref = [(logp(q, b)[0].item(), logp(q, r)[0].item())
           for q, b, r in treino]

modelo.train()
otimizador = torch.optim.AdamW(
    [p for p in modelo.parameters() if p.requires_grad],
    lr=5e-5)
inicio = time.time()
for epoca in range(1, 4):
    ordem = list(range(len(treino)))
    random.shuffle(ordem)
    soma = 0.0
    for i in ordem:
        q, boa, ruim = treino[i]
        ref_boa, ref_ruim = ref[i]
        pol_boa, pol_ruim = logp(q, boa)[0], logp(q, ruim)[0]
        margem = ((pol_boa - ref_boa) - (pol_ruim - ref_ruim))
        perda = -F.logsigmoid(BETA * margem)
        perda.backward()
        otimizador.step()
        otimizador.zero_grad()
        soma += perda.item()
    media = soma / len(treino)
    print(f"época {epoca}: perda média {media:.3f}")
print(f"treino: {(time.time() - inicio) / 60:.1f} min")

modelo.eval()
print(f"depois: prefere a escolhida em "
      f"{prefere(guardados)}/{len(guardados)} guardados")
depois = [gera(q) for q in perguntas]
Path("respostas_tom.json").write_text(json.dumps(
    [{"pergunta": q, "antes": a, "depois": d}
     for q, a, d in zip(perguntas, antes, depois)],
    ensure_ascii=False, indent=1), encoding="utf-8")
modelo.save_pretrained("adaptador_tom")
