from assistente import banco
from assistente.agente import agente
from assistente.llm import imprime

PRIMEIRA = """Você é o agente de atendimento ao sócio-torcedor
da Garça Real, pelo WhatsApp. Regras do clube:
- o sócio com mensalidade em atraso tem o check-in bloqueado;
- o plano Prata não tem check-in nos clássicos;
- o check-in do clássico fecha 48 horas antes do jogo.
Use as ferramentas para consultar o cadastro, calcular
ingressos e abrir chamados. Quando o problema exigir uma
pessoa do atendimento, abra um chamado e diga o número dele ao
sócio. Responda em até três frases, sem listas."""
SEGUNDA = PRIMEIRA.replace("Quando o problema", """Leia cada
campo do cadastro antes de concluir: "em_dia": false quer dizer
mensalidade atrasada. Nunca diga que vai fazer algo: faça, com
a ferramenta, e só depois responda. Quando o problema""")
KLEBER = ("Meu check-in do clássico não aparece no app. "
          "Sou o sócio 100102.")
BENEDITO = ("Sou o sócio 100001. Não consigo fazer check-in "
            "no clássico, o que houve?")


def mostra(passo, nome, args, resultado):
    imprime(f"  passo {passo}: {nome} {args}")
    for chave, valor in resultado.items():
        print(f"    {chave}: {valor}")


banco.conecta().execute("DROP TABLE IF EXISTS chamados")
for nome, sistema, caso in [("primeira", PRIMEIRA, KLEBER),
                            ("segunda", SEGUNDA, KLEBER),
                            ("segunda", SEGUNDA, BENEDITO)]:
    print(f"=== {nome} instrução")
    imprime(f"> {caso}")
    msgs = [{"role": "system", "content": sistema},
            {"role": "user", "content": caso}]
    texto, rastro = agente(msgs, ["consulta_socio",
                                  "calcula_ingresso",
                                  "abre_chamado"],
                           max_passos=5, ao_passo=mostra)
    imprime("  " + texto)
    print(f"  ({len(rastro)} chamadas de ferramenta)\n")
