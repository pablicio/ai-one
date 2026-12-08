"""Dos PDFs do clube aos pedaços que a busca consulta:
extrair, limpar e dividir."""
import re
from pathlib import Path

from pypdf import PdfReader

DOCS = Path(__file__).parent.parent / "dados" / "documentos"
ARQUIVOS = {"regulamento_2026.pdf": ("regulamento", 2026),
            "regulamento_2026.pdf": ("regulamento", 2026),
            "estatuto.pdf": ("estatuto", None),
            "guia_do_ninho.pdf": ("guia", None)}
NOVO = re.compile(r"Art\. \d+\.|Capítulo [IVXL]+ —")


def extrai(arquivo):
    """O texto das páginas, uma depois da outra."""
    paginas = PdfReader(DOCS / arquivo).pages
    return "\n".join(p.extract_text() for p in paginas)


def titulo(linha):
    """Um título de seção: curto e sem ponto final."""
    return len(linha) < 50 and not linha.endswith((".", ","))


def limpa(texto):
    """Desfaz as quebras de linha do PDF: devolve um bloco por
    título, artigo ou parágrafo."""
    blocos = []
    for linha in texto.splitlines()[1:]:      # sem o título
        linha = " ".join(linha.split())       # espaços duplos
        if not linha:
            continue
        comeca = (NOVO.match(linha) or titulo(linha) or
                  not blocos or titulo(blocos[-1]))
        if comeca:
            blocos.append(linha)
        else:
            blocos[-1] += " " + linha
    return blocos


def por_artigo(arquivo):
    """Um pedaço por artigo (ou por seção), com metadados."""
    documento, temporada = ARQUIVOS[arquivo]
    pedacos, secao = [], None
    for bloco in limpa(extrai(arquivo)):
        if titulo(bloco) or bloco.startswith("Capítulo"):
            secao = bloco
            continue
        achou = re.match(r"Art\. (\d+)\. ", bloco)
        artigo = int(achou.group(1)) if achou else None
        nome = (f"{documento}-{temporada}-art{artigo}" if achou
                else f"{documento}-{len(pedacos) + 1}")
        pedacos.append({"id": nome, "documento": documento,
                        "temporada": temporada, "secao": secao,
                        "artigo": artigo, "texto": bloco})
    return pedacos


def todos():
    """Os pedaços dos quatro documentos."""
    return [p for a in ARQUIVOS for p in por_artigo(a)]
