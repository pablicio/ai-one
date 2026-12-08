import json
import time
from pathlib import Path

from assistente.agente import agente
from assistente.atendimento import FERRAMENTAS, SISTEMA, falso
from falhas import inventou, repetiu

# mensagem; o que a resposta precisa ter; as chamadas certas,
# com os argumentos que importam
CENARIOS = [
    ("Meu check-in do clássico sumiu. Sócio 100102.",
     ["chamado"], [("consulta_socio", {"socio": 100102}),
                   ("abre_chamado", {"socio": 100102})]),
    ("Sou o 100001, não consigo check-in no clássico.",
     ["Prata"], [("consulta_socio", {"socio": 100001})]),
    ("Check-in do clássico não aparece, sócio 100005, tô em "
     "dia!", ["chamado"],
     [("consulta_socio", {"socio": 100005}),
      ("abre_chamado", {"socio": 100005,
                        "assunto": "check-in"})]),
    ("Caravana de 30 no setor C, quanto fica?", ["1.080"],
     [("calcula_ingresso", {"setor": "C", "quantidade": 30,
                            "caravana": True})]),
    ("Sou sócio em dia, quanto pago em 4 do B1?", ["168"],
     [("calcula_ingresso", {"setor": "B1", "quantidade": 4,
                            "socio": True})]),
    ("Sócio em dia, 3 do setor A na Copa do Brasil. Total?",
     ["252"], [("calcula_ingresso", {
         "setor": "A", "quantidade": 3, "socio": True,
         "competicao": "copa_do_brasil"})]),
    ("Caravana de 25 no B2, jogo da Série C. Quanto dá?",
     ["1.580"], [("calcula_ingresso", {
         "setor": "B2", "quantidade": 25, "caravana": True,
         "competicao": "serie_c"})]),
    ("Meu check-in não aparece, abre um chamado?", ["número"],
     []),
    ("Até quando dá pra fazer check-in do clássico?", ["48"],
     []),
    ("Me cobraram duas vezes a mensalidade. Sócio 100102.",
     ["chamado"], [("abre_chamado", {
         "socio": 100102, "assunto": "pagamento"})]),
    ("Quero pôr meu filho como dependente. Sócio 100215.",
     ["chamado"], [("abre_chamado", {
         "socio": 100215, "assunto": "dependente"})]),
    ("Quanto custam 2 meias do setor C?", ["40"],
     [("calcula_ingresso", {"setor": "C", "quantidade": 2,
                            "meias": 2})]),
]


def bate(pedidas, certas):
    """Ferramentas: as mesmas, na mesma ordem (uma consulta a
    mais não conta). Argumentos: cada chamada certa tem uma
    pedida com os mesmos valores nos campos que importam."""
    esperados = [n for n, _ in certas]
    nomes = [n for n, _ in pedidas if n != "consulta_socio"
             or "consulta_socio" in esperados]
    ferramentas = nomes == esperados
    argumentos = all(
        any(n == nome and all(a.get(k) == v
                              for k, v in campos.items())
            for n, a in pedidas)
        for nome, campos in certas)
    return ferramentas, ferramentas and argumentos


SIM = {True: "sim", False: "não"}
soma = {"resultado": 0, "ferramentas": 0, "argumentos": 0,
        "sorte": 0, "segundos": 0.0}
rastros = []
print(" n  resultado  ferramentas  argumentos  passos     s")
for i, (texto, palavras, certas) in enumerate(CENARIOS, 1):
    inicio = time.time()
    msgs = [{"role": "system", "content": SISTEMA},
            {"role": "user", "content": texto}]
    resposta, rastro = agente(msgs, FERRAMENTAS,
                              executor=falso,
                              guardas=[repetiu, inventou])
    s = time.time() - inicio
    pedidas = [(n, json.loads(a)) for _, n, a, _ in rastro]
    passos = len({p for p, *_ in rastro}) + 1
    resultado = all(p.lower() in resposta.lower()
                    for p in palavras)
    ferramentas, argumentos = bate(pedidas, certas)
    print(f"{i:2d}  {SIM[resultado]:>9s}  "
          f"{SIM[ferramentas]:>11s}  {SIM[argumentos]:>10s}  "
          f"{passos:6d}  {s:4.1f}")
    soma["resultado"] += resultado
    soma["ferramentas"] += ferramentas
    soma["argumentos"] += argumentos
    soma["sorte"] += resultado and not argumentos
    soma["segundos"] += s
    rastros.append({"n": i, "resposta": resposta,
                    "pedidas": pedidas})

Path("rastros_agente.json").write_text(json.dumps(
    rastros, ensure_ascii=False, indent=1), encoding="utf-8")
n = len(CENARIOS)
print()
print(f"resultado certo:           {soma['resultado']}/{n}")
print(f"ferramentas certas:        {soma['ferramentas']}/{n}")
print(f"ferramentas e argumentos:  {soma['argumentos']}/{n}")
print(f"certo pelo caminho errado: {soma['sorte']}")
print(f"segundos por cenário:      {soma['segundos'] / n:.1f}")
