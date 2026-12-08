"""Os modelos de embedding do livro, cada um com o prefixo que
pede para perguntas e para documentos."""
import torch
from sentence_transformers import SentenceTransformer

from assistente.modelos import pasta

MODELOS = {
    "e5-small": ("intfloat/multilingual-e5-small",
                 "query: ", "passage: "),
    "granite-97m": (
        "ibm-granite/granite-embedding-97m-multilingual-r2",
        "", ""),
    "qwen3-0.6b": ("Qwen/Qwen3-Embedding-0.6B",
                   "Instruct: Dada a pergunta de um torcedor,"
                   " ache o trecho que a responde\nQuery: ",
                   ""),
}


class Embedding:
    def __init__(self, nome):
        repo, self.p_pergunta, self.p_doc = MODELOS[nome]
        self.modelo = SentenceTransformer(
            pasta(repo), device="cpu",
            model_kwargs={"dtype": torch.float32})

    def perguntas(self, textos):
        return self.modelo.encode(
            [self.p_pergunta + t for t in textos],
            normalize_embeddings=True)

    def documentos(self, textos):
        return self.modelo.encode(
            [self.p_doc + t for t in textos], batch_size=16,
            normalize_embeddings=True)
