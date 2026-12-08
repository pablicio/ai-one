# AI One, volume 9 — a imagem do leitor e do conferidor.
#   docker build -t ai-one:v9 books/ai-one-v9/tools
# Versões fixadas em 30/10/2026 (PyPI), no dia em que a escrita deste
# volume começou; registradas no ROTEIRO.md.
FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONHASHSEED=0 \
    MPLBACKEND=Agg OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 \
    HF_HOME=/cache/hf TORCH_HOME=/cache/torch
RUN apt-get update && apt-get install -y --no-install-recommends libsndfile1 && rm -rf /var/lib/apt/lists/*
# PyTorch só para CPU, do índice oficial (sem as bibliotecas de CUDA).
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu \
    torch==2.14.1 torchvision==0.29.1
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
WORKDIR /projeto
