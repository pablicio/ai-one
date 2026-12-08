"""O laço do agente: o modelo pede ferramentas, o programa as
executa e devolve o resultado, até uma resposta final ou um
limite de passos."""
import json

from assistente.ferramentas import esquemas, executa
from assistente.llm import SEM_PENSAR, cliente


def agente(mensagens, ferramentas, max_passos=6, guardas=(),
           executor=executa, ao_passo=lambda *a: None,
           salva=lambda msgs: None):
    """Devolve a resposta final e o rastro: (passo, ferramenta,
    argumentos, resultado) de cada chamada. `salva` recebe a
    conversa depois de cada passo (capítulo 24)."""
    msgs, rastro = list(mensagens), []
    for passo in range(1, max_passos + 1):
        r = cliente().chat.completions.create(
            model="local", temperature=0, max_tokens=300,
            messages=msgs, tools=esquemas(ferramentas),
            extra_body=SEM_PENSAR)
        m = r.choices[0].message
        if not m.tool_calls:                 # a resposta final
            return m.content, rastro
        msgs.append({"role": "assistant",
                     "content": m.content or "",
                     "tool_calls": [c.model_dump()
                                    for c in m.tool_calls]})
        for chamada in m.tool_calls:
            nome = chamada.function.name
            args = chamada.function.arguments
            for guarda in guardas:
                motivo = guarda(nome, args, rastro, mensagens)
                if motivo:
                    fim = f"[para uma pessoa: {motivo}]"
                    return fim, rastro
            resultado = executor(nome, args)
            rastro.append((passo, nome, args, resultado))
            ao_passo(passo, nome, args, resultado)
            msgs.append({"role": "tool",
                         "tool_call_id": chamada.id,
                         "content": json.dumps(
                             resultado, ensure_ascii=False)})
        salva(msgs)
    return "[para uma pessoa: limite de passos]", rastro
