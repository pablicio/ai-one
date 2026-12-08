espera = rastreador.start_span("fila", context=pai,
                               start_time=m["entrou"])
espera.end()
