FROM python:3.13-slim
ENV PYTHONHASHSEED=0 MPLBACKEND=Agg OMP_NUM_THREADS=4 \
    HF_HOME=/cache/hf
RUN apt-get update && apt-get install -y \
    --no-install-recommends libsndfile1 \
    && rm -rf /var/lib/apt/lists/*
# o PyTorch e o torchvision só para processador
RUN pip install --no-cache-dir \
    --index-url https://download.pytorch.org/whl/cpu \
    torch==2.14.1 torchvision==0.29.1
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
WORKDIR /projeto
