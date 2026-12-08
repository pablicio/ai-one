"""Três versões da instrução do roteador, cada uma medida nas
cem mensagens da torcida do volume 10 e registrada no MLflow:
os parâmetros, o acerto, o tempo e a própria instrução."""
import hashlib
import json
import time

import mlflow

from assistente import rota
from assistente.llm import SEM_PENSAR, cliente
from dados.mensagens import mensagens

EXEMPLOS = """
Exemplos:
- "égua, meu check-in tá bloqueado, paguei ontem" -> agente
- "VAMO GARÇAAAA" -> pessoa
- "que horas abre o portão do Ninho?" -> fixo"""
VERSOES = {
    "v10": rota.INSTRUCAO,
    "v10 + exemplos": rota.INSTRUCAO.replace(
        "Responda só com o JSON.", EXEMPLOS + "\nResponda só "
        "com o JSON."),
    "curta": "Classifique a mensagem do torcedor em fixo "
             "(regra que o regulamento responde), agente "
             "(precisa do cadastro, de conta ou de chamado) "
             "ou pessoa (reclamação, elogio, urgência). "
             "Responda em JSON.",
}


def roteia(instrucao, texto):
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=20,
        messages=[{"role": "system", "content": instrucao},
                  {"role": "user", "content": texto}],
        response_format=rota.FORMATO, extra_body=SEM_PENSAR)
    return rota.Rota.model_validate_json(
        r.choices[0].message.content).rota


def mede(nome, instrucao):
    """Uma execução: roda as cem, registra, devolve o id."""
    with mlflow.start_run(run_name=nome) as execucao:
        impressao = hashlib.sha256(
            instrucao.encode()).hexdigest()
        mlflow.log_params({"modelo": "Qwen3.5-4B-Q4_K_M",
                           "temperatura": 0,
                           "instrucao": impressao[:12]})
        mlflow.log_text(instrucao, "instrucao.txt")
        inicio, erros = time.time(), []
        for m in mensagens():
            dada = roteia(instrucao, m["texto"])
            if dada != m["rota"]:
                erros.append({"texto": m["texto"], "certa":
                              m["rota"], "dada": dada})
        acerto = 1 - len(erros) / 100
        mlflow.log_metrics({"acerto": acerto, "segundos":
                            (time.time() - inicio) / 100})
        mlflow.log_text(json.dumps(erros, ensure_ascii=False,
                                   indent=1), "erros.json")
        return execucao.info.run_id


mlflow.set_tracking_uri("http://mlflow:5000")
mlflow.set_experiment("roteador")
for nome, instrucao in VERSOES.items():
    mede(nome, instrucao)

tabela = mlflow.search_runs(order_by=["metrics.acerto DESC"])
print("execução          acerto  s/msg  instrução")
for _, e in tabela.iterrows():
    print(f"{e['tags.mlflow.runName']:16s} "
          f"{e['metrics.acerto']:6.0%} "
          f"{e['metrics.segundos']:6.1f}  "
          f"{e['params.instrucao']}")

# refazer a melhor só com o que o registro guardou
melhor = tabela.iloc[0]
guardada = mlflow.artifacts.load_text(
    f"runs:/{melhor['run_id']}/instrucao.txt")
de_novo = mede("refeita", guardada)
refeita = mlflow.get_run(de_novo).data.metrics["acerto"]
print(f"\nrefeita a partir do registro: {refeita:.0%}")
