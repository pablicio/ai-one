"""Procura um texto em todas as camadas de uma imagem salva
com `docker save`: o que uma camada apagou, a anterior
ainda guarda."""
import io
import sys
import tarfile

imagem, procurado = sys.argv[1], sys.argv[2].encode()
with tarfile.open(imagem) as tudo:
    for membro in tudo.getmembers():
        if not membro.isfile():
            continue
        dados = tudo.extractfile(membro).read()
        try:
            camada = tarfile.open(fileobj=io.BytesIO(dados))
        except tarfile.ReadError:
            continue                  # não é uma camada
        for arquivo in camada.getmembers():
            if not arquivo.isfile():
                continue
            conteudo = camada.extractfile(arquivo).read()
            if procurado in conteudo:
                nome = membro.name[:24]
                print(f"{nome}...: {arquivo.name}")
