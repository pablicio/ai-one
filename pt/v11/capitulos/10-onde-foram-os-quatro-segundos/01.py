from opentelemetry.exporter.otlp.proto.http.trace_exporter \
    import OTLPSpanExporter

provedor.add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter(
        endpoint="http://coletor:4318/v1/traces")))
