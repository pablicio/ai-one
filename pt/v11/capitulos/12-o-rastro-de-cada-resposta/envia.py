"""Manda os rastros de rastros.json, com os tempos de quando
foram gravados, a uma ferramenta que fala OTLP. Uso:
    python envia.py URL [cabeçalho=valor ...]"""
import json
import sys

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter \
    import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

url = sys.argv[1]
cabecalhos = dict(a.split("=", 1) for a in sys.argv[2:])
provedor = TracerProvider(resource=Resource.create(
    {"service.name": "assistente-garca"}))
provedor.add_span_processor(BatchSpanProcessor(
    OTLPSpanExporter(endpoint=url, headers=cabecalhos)))
rastreador = provedor.get_tracer("assistente")

with open("rastros.json", encoding="utf-8") as f:
    rastros = json.load(f)
for trechos in rastros:
    abertos = []
    for t in trechos:
        pai = None
        if t["pai"] is not None:
            pai = trace.set_span_in_context(abertos[t["pai"]])
        s = rastreador.start_span(t["nome"], context=pai,
                                  start_time=t["inicio"],
                                  attributes=t["atributos"])
        abertos.append(s)
    for s, t in reversed(list(zip(abertos, trechos))):
        s.end(end_time=t["fim"])
provedor.force_flush()
print(f"{sum(len(t) for t in rastros)} trechos de "
      f"{len(rastros)} rastros mandados a {url}")
