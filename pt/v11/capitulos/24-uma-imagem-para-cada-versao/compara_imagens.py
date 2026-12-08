"""Duas construções da mesma imagem, salvas com docker save:
os arquivos de cada uma, com o conteúdo (SHA-256), o modo e a
data. Se só as datas diferem, a construção é reproduzível no
que importa, e o resumo diferente vem das datas.
uso: python compara_imagens.py a.tar b.tar"""
import hashlib
import io
import sys
import tarfile


def arquivos(imagem):
    """{caminho: (resumo do conteúdo, modo, data)}"""
    vistos = {}
    with tarfile.open(imagem) as tudo:
        for membro in tudo.getmembers():
            if not membro.isfile():
                continue
            dados = tudo.extractfile(membro).read()
            try:
                camada = tarfile.open(
                    fileobj=io.BytesIO(dados))
            except tarfile.ReadError:
                continue                  # não é uma camada
            for a in camada.getmembers():
                if a.isfile():
                    corpo = camada.extractfile(a).read()
                    resumo = hashlib.sha256(corpo).hexdigest()
                    vistos[a.name] = (resumo, a.mode, a.mtime)
    return vistos


a, b = arquivos(sys.argv[1]), arquivos(sys.argv[2])
print(f"arquivos: {len(a)} e {len(b)}")
so_um = a.keys() ^ b.keys()
comuns = a.keys() & b.keys()
conteudo = [n for n in comuns if a[n][0] != b[n][0]]
modo = [n for n in comuns if a[n][1] != b[n][1]]
data = [n for n in comuns if a[n][2] != b[n][2]]
print(f"só numa das duas: {len(so_um)}")
print(f"conteúdo diferente: {len(conteudo)}")
print(f"modo diferente: {len(modo)}")
print(f"data diferente: {len(data)}")
for n in sorted(conteudo)[:5]:
    print(f"  conteúdo: {n}")
