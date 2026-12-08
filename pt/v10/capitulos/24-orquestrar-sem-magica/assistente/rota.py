"""O roteador do capítulo 24: uma chamada curta, com a saída
presa a três palavras."""
from typing import Literal

from pydantic import BaseModel

from assistente.llm import SEM_PENSAR, cliente


class Rota(BaseModel):
    rota: Literal["fixo", "agente", "pessoa"]


INSTRUCAO = """Decida para onde vai a mensagem do torcedor da
Garça Real:
- fixo: pergunta sobre regras, preços, horários, planos ou o
  estádio, que o regulamento responde;
- agente: pede algo que exige consultar o cadastro do sócio,
  fazer uma conta de ingressos ou abrir um chamado (cobrança,
  check-in que não aparece, troca ou cancelamento de plano);
- pessoa: reclamação, elogio, opinião sobre o time, ou um
  problema urgente no portão do estádio.
Responda só com o JSON."""
FORMATO = {"type": "json_schema", "json_schema": {
    "name": "rota", "schema": Rota.model_json_schema()}}


def roteia(texto):
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=20,
        messages=[{"role": "system", "content": INSTRUCAO},
                  {"role": "user", "content": texto}],
        response_format=FORMATO, extra_body=SEM_PENSAR)
    return Rota.model_validate_json(
        r.choices[0].message.content).rota
