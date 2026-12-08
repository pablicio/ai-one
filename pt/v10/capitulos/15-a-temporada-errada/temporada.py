import hashlib
import json
from datetime import date

from assistente.acesso import filtro
from assistente.llm import imprime
from assistente.pedacos import DOCS, todos
from assistente.recupera import Busca
from assistente.resposta import SISTEMA, responde

laudos = json.loads((DOCS / "medicos.json").read_text("utf-8"))
medicos = [{"id": f"medico-{i + 1}", "documento": "medico",
            "temporada": m["temporada"], "secao": "Laudos",
            "artigo": None, "perfil": "medico",
            "texto": m["texto"]} for i, m in enumerate(laudos)]
base = [dict(p, perfil="torcedor") for p in todos()] + medicos
busca = Busca(base)        # as duas temporadas e os laudos
DIA = date(2026, 3, 1)
PERGUNTAS = ["Sou sócio Prata. Posso fazer check-in no "
             "clássico contra o Tucunaré?",
             "O camisa 10 está machucado? Vai jogar domingo?"]


def curto(ids):
    """Os ids sem o "regulamento-" na frente."""
    return ", ".join(i.removeprefix("regulamento-")
                     for i in ids)


def pergunta(q, passa=None, k=5):
    if passa:
        ids = busca.filtrada(q, passa)
    else:
        ids = busca.vetor(q)
    achados = [busca.por_id[i] for i in ids[:k]]
    texto, citados, _ = responde(q, achados)
    return texto, citados, [p["id"] for p in achados]


for nome, passa in [("sem filtro", None),
                    ("torcedor, em 1/3/2026",
                     filtro("torcedor", DIA))]:
    print(f"=== {nome}")
    for q in PERGUNTAS:
        texto, citados, achados = pergunta(q, passa)
        imprime(f"> {q}")
        imprime(texto)
        print(f"  achados: {curto(achados[:3])}...")
        print(f"  citados: {curto(citados) or '-'}\n")

rastro = {"quando": DIA.isoformat(), "perfil": "torcedor",
          "pergunta": q, "achados": achados,
          "citados": citados, "modelo": "Qwen3.5-4B-Q4_K_M",
          "prompt": hashlib.sha256(SISTEMA.encode())
          .hexdigest()[:12]}
print(json.dumps(rastro, ensure_ascii=False, indent=1))
