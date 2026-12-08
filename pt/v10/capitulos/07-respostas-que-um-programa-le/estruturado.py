import json
import time
from typing import Literal

from pydantic import BaseModel, ValidationError

from assistente.llm import SEM_PENSAR, cliente
from dados.mensagens import mensagens


class Chamado(BaseModel):
    assunto: Literal["atleta", "check-in", "dependente",
                     "estadio", "ingresso", "outro",
                     "pagamento", "plano"]
    sentimento: Literal["positivo", "neutro", "negativo"]
    urgente: bool
    socio: int | None


INSTRUCAO = """Classifique a mensagem do torcedor da Garça.
Responda só com um objeto JSON com os campos:
- assunto: atleta, check-in, dependente, estadio, ingresso,
  outro, pagamento ou plano;
- sentimento: positivo, neutro ou negativo;
- urgente: true se o torcedor precisa da resposta hoje, para um
  jogo de hoje ou amanhã, ou se está no estádio; senão false;
- socio: o número de sócio de 6 dígitos, se aparecer; senão
  null."""
ESQUEMA = json.dumps(Chamado.model_json_schema(),
                     ensure_ascii=False)
GRAMATICA = {"type": "json_schema", "json_schema": {
    "name": "chamado", "schema": Chamado.model_json_schema()}}


def classifica(texto, modo, erro=None, llm=None,
               temperatura=0):
    sistema = INSTRUCAO
    if modo == "esquema":
        sistema += "\n\nO JSON segue este esquema:\n" + ESQUEMA
    msgs = [{"role": "system", "content": sistema},
            {"role": "user", "content": texto}]
    if erro:                       # a segunda tentativa
        saida, motivo = erro
        pedido = (f"Esse JSON tem um erro: {motivo}. "
                  "Mande o JSON corrigido.")
        msgs += [{"role": "assistant", "content": saida},
                 {"role": "user", "content": pedido}]
    extra = {}
    if modo == "gramática":
        extra["response_format"] = GRAMATICA
    r = (llm or cliente()).chat.completions.create(
        model="local", messages=msgs, temperature=temperatura,
        max_tokens=120, extra_body=SEM_PENSAR, **extra)
    return r.choices[0].message.content


def valida(saida):
    """Devolve (Chamado, None) ou (None, o erro)."""
    try:
        return Chamado.model_validate_json(saida), None
    except ValidationError as e:
        return None, e.errors()[0]["msg"]


def rodada(modos, llm=None, temperatura=0):
    """Uma linha da tabela por modo; devolve as falhas."""
    lote, falhas = mensagens(), {}
    print("modo       válido  2ª  assunto  sentim.  urgente"
          "  sócio     s")
    for modo in modos:
        validos = segunda = 0
        certos = dict.fromkeys(["assunto", "sentimento",
                                "urgente", "socio"], 0)
        inicio = time.time()
        for m in lote:
            def pede(erro=None):
                return classifica(m["texto"], modo, erro, llm,
                                  temperatura)
            saida = pede()
            chamado, erro = valida(saida)
            if chamado:
                validos += 1
            else:
                falhas.setdefault(modo, []).append(
                    [saida, erro])
                chamado, _ = valida(pede((saida, erro)))
                segunda += chamado is not None
            for campo in certos:
                certos[campo] += bool(chamado) and (
                    getattr(chamado, campo) == m[campo])
        s = (time.time() - inicio) / len(lote)
        print(f"{modo:10s} {validos:6d} {segunda:3d}"
              + "".join(f" {certos[c]:8d}" for c in certos)
              + f" {s:5.1f}")
    return falhas


if __name__ == "__main__":
    falhas = rodada(["pedido", "esquema", "gramática"])
    with open("falhas_json.json", "w") as f:
        json.dump(falhas, f, ensure_ascii=False, indent=1)
