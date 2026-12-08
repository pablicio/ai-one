# AI One, volume 11 — a imagem do leitor e do conferidor.
#   docker build -t ai-one:v11 books/ai-one-v11/tools
# As do volume 10 (01/11/2026) mais as do volume 11, fixadas em
# 04/11/2026 e conferidas contra a imagem em 06/11/2026 (pip freeze).
# As ferramentas do llama.cpp (quantize, bench, perplexity) vêm da mesma
# imagem do servidor de modelo, fixada pelo digest.
FROM ghcr.io/ggml-org/llama.cpp@sha256:e67d88af487390098c76d7982b1761484339fa147b7e41d3c64ae1318759f78b AS llama

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONHASHSEED=0 \
    MPLBACKEND=Agg OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 \
    HF_HOME=/cache/hf TORCH_HOME=/cache/torch \
    PATH=/opt/llama:$PATH LD_LIBRARY_PATH=/opt/llama
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 curl && rm -rf /var/lib/apt/lists/*
COPY --from=llama /app /opt/llama
# PyTorch só para CPU, do índice oficial (sem as bibliotecas de CUDA).
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu \
    torch==2.14.1
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
# o cache de fontes do matplotlib fica no volume (sem aviso a cada contêiner)
ENV MPLCONFIGDIR=/cache/matplotlib
WORKDIR /projeto
