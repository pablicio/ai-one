"""O mesmo rastro com o OpenTelemetry, atravessando a fila: o
webhook abre o rastro e guarda o contexto dentro da mensagem;
o trabalhador, em outra linha de execução, continua o mesmo
rastro a partir dele."""
import threading

from opentelemetry import propagate, trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter \
    import InMemorySpanExporter

from assistente import resposta
from assistente.rastro import cascata
from assistente.recupera import Busca
from assistente.rota import roteia

guardados = InMemorySpanExporter()
provedor = TracerProvider()
provedor.add_span_processor(SimpleSpanProcessor(guardados))
trace.set_tracer_provider(provedor)
rastreador = trace.get_tracer("assistente")
busca, fila = Busca(), []


def webhook(texto):
    with rastreador.start_as_current_span("webhook"):
        contexto = {}
        propagate.inject(contexto)   # o traceparent, em texto
        fila.append({"texto": texto, "contexto": contexto})


def trabalhador():
    m = fila.pop(0)
    pai = propagate.extract(m["contexto"])
    with rastreador.start_as_current_span("rascunho",
                                          context=pai):
        with rastreador.start_as_current_span("roteador"):
            roteia(m["texto"])
        with rastreador.start_as_current_span("busca"):
            ids = busca.vetor(m["texto"])[:5]
        with rastreador.start_as_current_span("modelo") as t:
            achados = [busca.por_id[i] for i in ids]
            _, _, uso = resposta.responde(m["texto"], achados)
            t.set_attribute("gen_ai.request.model",
                            "Qwen3.5-4B-Q4_K_M")
            t.set_attribute("gen_ai.usage.input_tokens",
                            uso.prompt_tokens)
            t.set_attribute("gen_ai.usage.output_tokens",
                            uso.completion_tokens)


webhook("meu neto entra comigo pela carteirinha?")
print("na fila, o traceparent:")
print(" ", fila[0]["contexto"]["traceparent"])
linha = threading.Thread(target=trabalhador)
linha.start()
linha.join()

trechos = [{"rastro": f"{s.context.trace_id:032x}",
            "id": f"{s.context.span_id:016x}",
            "pai": s.parent and f"{s.parent.span_id:016x}",
            "nome": s.name, "inicio": s.start_time / 1e9,
            "fim": s.end_time / 1e9}
           for s in guardados.get_finished_spans()]
rastros = {t["rastro"] for t in trechos}
print("rastros diferentes:", len(rastros))
cascata(trechos)
modelo = [s for s in guardados.get_finished_spans()
          if s.name == "modelo"][0]
for chave, valor in modelo.attributes.items():
    print(f"  {chave} = {valor}")
