"""Baixa, uma vez, os modelos do livro para o volume de
cache."""

import hashlib
from pathlib import Path

from huggingface_hub import hf_hub_download, snapshot_download

GGUF = [
    ("unsloth/Qwen3.5-4B-GGUF", "Qwen3.5-4B-Q4_K_M.gguf"),
    ("unsloth/Qwen3.5-2B-GGUF", "Qwen3.5-2B-Q4_K_M.gguf"),
    ("unsloth/Qwen3.5-0.8B-GGUF", "Qwen3.5-0.8B-BF16.gguf"),
]
OUTROS = [
    "Qwen/Qwen3.5-0.8B",
    "Qwen/Qwen3-0.6B",          # o ajuste fino, caps. 28 e 30
    "Qwen/Qwen3-Embedding-0.6B",
    "intfloat/multilingual-e5-small",
    "ibm-granite/granite-embedding-97m-multilingual-r2",
    "BAAI/bge-reranker-v2-m3",
]


def impressao(arquivo):
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for pedaco in iter(lambda: f.read(1 << 24), b""):
            h.update(pedaco)
    return h.hexdigest()[:12]


for repo, nome in GGUF:
    p = hf_hub_download(repo, nome, local_dir="/cache/modelos")
    print(f"{nome:28s} {impressao(p)}")
for repo in OUTROS:
    pasta = snapshot_download(
        repo,
        allow_patterns=[
            "*.json",
            "*.safetensors",
            "*.txt",
            "*.model",
            "*.jinja",
            "1_Pooling/*",
        ],
        ignore_patterns=["onnx/*", "openvino/*"],
    )
    for p in sorted(Path(pasta).glob("*.safetensors")):
        print(f"{repo.split('/')[1][:28]:28s} {impressao(p)}")
