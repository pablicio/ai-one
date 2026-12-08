FROM ghcr.io/ggml-org/llama.cpp:server AS llama

FROM python:3.13-slim
ENV PYTHONHASHSEED=0 MPLBACKEND=Agg OMP_NUM_THREADS=4 \
    HF_HOME=/cache/hf MPLCONFIGDIR=/cache/matplotlib \
    PATH=/opt/llama:$PATH LD_LIBRARY_PATH=/opt/llama
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=llama /app /opt/llama
RUN pip install --no-cache-dir torch==2.14.1 \
    --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
WORKDIR /projeto
