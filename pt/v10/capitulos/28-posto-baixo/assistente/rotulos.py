"""O roteador como escolha entre três palavras, num modelo do
transformers: a mesma instrução do capítulo 24, e a rota com a
maior probabilidade de vir depois dela (capítulos 28 e 30)."""
import torch

INSTRUCAO = """Decida para onde vai a mensagem do torcedor da
Garça Real:
- fixo: pergunta sobre regras, preços, horários, planos ou o
  estádio, que o regulamento responde;
- agente: pede algo que exige consultar o cadastro do sócio,
  fazer uma conta de ingressos ou abrir um chamado (cobrança,
  check-in que não aparece, troca ou cancelamento de plano);
- pessoa: reclamação, elogio, opinião sobre o time, ou um
  problema urgente no portão do estádio.
Responda só com a rota."""
ROTAS = ["fixo", "agente", "pessoa"]


def pergunta(tok, texto):
    """Os ids da conversa até o ponto em que a rota começa."""
    msgs = [{"role": "system", "content": INSTRUCAO},
            {"role": "user", "content": texto}]
    return tok.apply_chat_template(
        msgs, add_generation_prompt=True, tokenize=True,
        enable_thinking=False, return_dict=False)


def exemplo(tok, texto, rota):
    """Ids e rótulos: só os tokens da rota contam no erro."""
    p = pergunta(tok, texto)
    r = tok(rota + tok.eos_token, add_special_tokens=False)
    r = r["input_ids"]
    return p + r, [-100] * len(p) + r


@torch.no_grad()
def classifica(modelo, tok, texto):
    """A rota cujos tokens o modelo acha mais prováveis."""
    p = pergunta(tok, texto)
    notas = []
    for rota in ROTAS:
        r = tok(rota, add_special_tokens=False)["input_ids"]
        ids = torch.tensor([p + r])
        logp = modelo(input_ids=ids).logits[0].log_softmax(-1)
        notas.append(sum(logp[len(p) - 1 + i, t].item()
                         for i, t in enumerate(r)))
    return ROTAS[max(range(3), key=notas.__getitem__)]
