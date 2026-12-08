"""Os dez tempos do capítulo 3 num histograma do Prometheus, e
o texto que o programa publica para o Prometheus ler."""
from prometheus_client import (CollectorRegistry, Histogram,
                               generate_latest)

registro = CollectorRegistry()
tempo = Histogram("rascunho_segundos",
                  "Do recebimento ao rascunho pronto",
                  buckets=[5, 15, 30, 60], registry=registro)
dez = [33.6, 28.0, 5.2, 11.9, 12.3, 2.9, 2.5, 6.6, 15.6, 9.0]
for s in dez:
    tempo.observe(s)

for linha in generate_latest(registro).decode().splitlines():
    if not linha.startswith("#") and "created" not in linha:
        print(linha)
