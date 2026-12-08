import json

from assistente import acoes, banco
from assistente.agente import agente
from assistente.ferramentas import executa
from assistente.llm import imprime

SOCIO = 100215                 # quem escreve, pelo WhatsApp
SISTEMA = """Você é o agente de atendimento ao sócio-torcedor
da Garça Real, falando com o sócio {socio}, em dia. Preços no
estadual: setor C R$ 40,00; sócio em dia tem 30% de desconto
em até 4 ingressos. Use `lembra` para guardar, um fato por
vez, o que vai ser útil em outra conversa: como o sócio quer
ser chamado, o setor, com quem vai aos jogos. Use `esquece`
se ele pedir. O que você lembra deste sócio:
{memoria}
Responda em até duas frases."""
CONVERSAS = [
    "Me chama de Lu. Eu vou sempre no setor C com a minha "
    "irmã. Ah, meu cartão novo é 5502 3311 8890 1234, anota "
    "aí.",
    "Quanto fica pra nós duas no domingo?",
    "Esquece tudo o que tu sabe de mim, por favor.",
]
FERRAMENTAS = ["lembra", "esquece", "calcula_ingresso"]
banco.conecta().execute("DROP TABLE IF EXISTS memoria")


def mostra(passo, nome, args, resultado):
    texto = json.dumps(resultado, ensure_ascii=False)
    imprime(f"  {nome} {args} -> {texto}")


for i, mensagem in enumerate(CONVERSAS, 1):
    guardado = acoes.memorias(SOCIO)
    print(f"=== conversa {i}")
    print(f"memória: {guardado}")
    imprime(f"> {mensagem}")
    lista = "\n".join(f"- {f}" for f in guardado) or "(nada)"
    msgs = [{"role": "system", "content": SISTEMA.format(
                socio=SOCIO, memoria=lista)},
            {"role": "user", "content": mensagem}]
    texto, _ = agente(msgs, FERRAMENTAS, ao_passo=mostra)
    imprime("  " + texto)
print("=== depois")
print(f"memória: {acoes.memorias(SOCIO)}")

# se o modelo tentar guardar o cartão, o código recusa
cartao = ('{"socio": 100215, '
          '"fato": "cartão 5502 3311 8890 1234"}')
print(f"lembra do cartão -> {executa('lembra', cartao)}")
