"""Onde estão os modelos baixados: no volume de cache, sem
rede."""
import os

from huggingface_hub import try_to_load_from_cache
from transformers.utils import logging

GGUF = "/cache/modelos"
logging.disable_progress_bar()          # sem barras na saída
logging.set_verbosity_error()


def pasta(repo):
    """A pasta local de um modelo do Hugging Face baixado."""
    arquivo = try_to_load_from_cache(repo, "config.json")
    return os.path.dirname(arquivo)
