"""As métricas do assistente, no formato do Prometheus: o que
os painéis desenham e os alarmes vigiam. Os trabalhadores e o
webhook chamam estas funções; o Prometheus lê /metrics."""
from prometheus_client import Counter, Gauge, Histogram

MENSAGENS = Counter("mensagens_total",
                    "Mensagens recebidas", ["canal", "rota"])
SEM_RASCUNHO = Counter("sem_rascunho_total",
                       "Mensagens sem rascunho em 5 minutos")
RASCUNHO = Histogram("rascunho_segundos",
                     "Do recebimento ao rascunho pronto",
                     ["rota"],
                     buckets=[1, 5, 15, 30, 60, 120, 300])
ESPERANDO = Gauge("fila_esperando", "Mensagens na fila")


def registra(canal, rota, segundos):
    MENSAGENS.labels(canal, rota).inc()
    if segundos is None:
        SEM_RASCUNHO.inc()
    else:
        RASCUNHO.labels(rota).observe(segundos)
