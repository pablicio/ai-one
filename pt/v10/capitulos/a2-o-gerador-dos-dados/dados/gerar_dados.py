"""Gera os documentos e os dados da Garça: regulamentos,
estatuto e guia em PDF; sócios, elenco e relatórios em JSON.
Tudo inventado, com semente fixa."""
import hashlib
import json
import random
from pathlib import Path

import matplotlib
from fpdf import FPDF

from dados import estatuto, guia, regulamento

PASTA = Path(__file__).parent / "documentos"
FONTE = Path(matplotlib.get_data_path()) / "fonts/ttf"
NOMES = ("Ana Benedito Carla Davi Edson Fernanda Gilberto "
         "Helena Ivan Joana Kleber Luana Marcos Nazaré "
         "Orlando Paula Raimundo Sônia Tiago Vera Wellington "
         "Yara Conceição Lúcio").split()
JOGADORES = ("Adailton Bruno Cleiton Diego Everaldo Fabrício "
             "Gilson Jeferson Kauã Leandro Marlon Nilson "
             "Rafael Tiago Wanderson").split()     # o elenco
SOBRENOMES = ("Corrêa Barbosa Lobato Pinheiro Monteiro "
              "Farias Nunes Quaresma Sarmento Tavares "
              "Batista Rodrigues Cardoso Miranda "
              "Assunção").split()
POSICOES = ("goleiro lateral zagueiro volante meia ponta "
            "centroavante").split()
RIVAIS = ("Tucunaré Castanhal Tapajós Marabá Paragominas "
          "Bragança Cametá Abaetetuba").split()


def pdf(nome, titulo, secoes):
    doc = FPDF()
    doc.add_font("DejaVu", fname=str(FONTE / "DejaVuSans.ttf"))
    doc.set_font("DejaVu", size=10)
    doc.add_page()
    volta = {"new_x": "LMARGIN", "new_y": "NEXT"}  # à margem
    doc.multi_cell(0, 6, titulo + "\n", **volta)
    for cabecalho, texto in secoes:
        if cabecalho:
            doc.multi_cell(0, 6, "\n" + cabecalho, **volta)
        doc.multi_cell(0, 5, texto, **volta)
    doc.output(str(PASTA / nome))


def documentos():
    for ano in (2026, 2026):
        secoes, atual = [], None
        for cap, n, texto in regulamento.regulamento(ano):
            secoes.append((cap if cap != atual else None,
                           f"Art. {n}. {texto}"))
            atual = cap
        pdf(f"regulamento_{ano}.pdf",
            "Esporte Clube Garça Real — Regulamento do "
            f"Sócio-Torcedor, temporada {ano}", secoes)
    pdf("estatuto.pdf", "Estatuto do Esporte Clube Garça Real "
        "(trechos)", estatuto.artigos())
    pdf("guia_do_ninho.pdf", "Guia do torcedor no Ninho",
        guia.itens())


def cpf(rng):
    """Um CPF inventado, válido pelos dígitos verificadores."""
    d = [rng.randrange(10) for _ in range(9)]
    for n in (10, 11):
        soma = sum(a * b for a, b in zip(d, range(n, 1, -1)))
        d.append(0 if soma % 11 < 2 else 11 - soma % 11)
    s = "".join(map(str, d))
    return f"{s[:3]}.{s[3:6]}.{s[6:9]}-{s[9:]}"


def pessoa(rng, nomes=NOMES):
    return f"{rng.choice(nomes)} {rng.choice(SOBRENOMES)}"


def socios(rng, n=38000):
    planos = (["Prata"] * 50 + ["Ouro"] * 35
              + ["Garça Real"] * 9 + ["Remido"] * 6)
    maximo = {"Ouro": 1, "Garça Real": 2}
    lista = []
    for i in range(n):
        plano = rng.choice(planos)
        remido = plano == "Remido"
        lista.append({
            "id": 100000 + i, "nome": pessoa(rng),
            "cpf": cpf(rng), "plano": plano,
            "adesao": rng.randint(1960, 1998) if remido
            else rng.randint(1999, 2026),
            "em_dia": remido or rng.random() > 0.08,
            "dependentes": rng.randint(0, maximo.get(plano,
                                                     0))})
    return lista


def atletas(rng):
    return [{"nome": pessoa(rng, JOGADORES), "camisa": c,
             "posicao": rng.choice(POSICOES)}
            for c in range(1, 31)]


def observacoes(rng, elenco):
    """Uma ficha por atleta por jogo: 10 temporadas, 40 jogos,
    25 atletas observados em cada um."""
    esquemas = ["4-3-3", "4-4-2", "4-2-3-1", "3-5-2"]
    bons = ["ganhou as divididas", "acertou os passes longos",
            "fechou bem o lado", "puxou contra-ataques",
            "organizou a saída de bola", "venceu pelo alto"]
    ruins = ["perdeu a bola na saída", "finalizou mal",
             "errou o posicionamento", "falhou na bola aérea",
             "deixou espaço nas costas",
             "cansou no segundo tempo"]
    lista = []
    for temporada in range(2017, 2026):
        for jogo in range(1, 41):
            rival = rng.choice(RIVAIS)
            esquema = rng.choice(esquemas)
            for j in rng.sample(elenco, 25):
                nota = rng.randint(3, 9)
                texto = (
                    f"Temporada {temporada}, jogo {jogo}, "
                    f"contra o {rival} ({esquema}). "
                    f"{j['nome']}, {j['posicao']}, camisa "
                    f"{j['camisa']}: nota {nota}; "
                    f"{rng.choice(bons)}, mas "
                    f"{rng.choice(ruins)}.")
                lista.append({"temporada": temporada,
                              "jogo": jogo,
                              "adversario": rival,
                              "camisa": j["camisa"],
                              "texto": texto})
    return lista


def medicos(rng, elenco):
    lesoes = ["lesão muscular na coxa", "entorse de tornozelo",
              "pubalgia", "contusão no joelho",
              "lesão no ombro"]
    lista = []
    for j in rng.sample(elenco, 12):
        n = rng.randint(1, 8)
        texto = (f"Departamento médico: {j['nome']} (camisa "
                 f"{j['camisa']}), {rng.choice(lesoes)}, "
                 f"previsão de retorno em {n} semana"
                 + ("s." if n > 1 else "."))
        lista.append({"atleta": j["nome"],
                      "camisa": j["camisa"],
                      "temporada": rng.randint(2024, 2026),
                      "restrito": True, "texto": texto})
    return lista


def main():
    PASTA.mkdir(exist_ok=True)
    rng = random.Random(1919)
    documentos()
    elenco = atletas(rng)
    dados = {"socios": socios(rng), "elenco": elenco,
             "observacoes": observacoes(rng, elenco),
             "medicos": medicos(rng, elenco)}
    marca = hashlib.sha256()
    for nome in sorted(dados):
        texto = json.dumps(dados[nome], ensure_ascii=False,
                           indent=0)
        (PASTA / f"{nome}.json").write_text(texto,
                                            encoding="utf-8")
        marca.update(texto.encode())
    print(f"{len(dados['socios'])} sócios, "
          f"{len(dados['observacoes'])} fichas de "
          f"observação, {len(dados['medicos'])} médicos")
    print(f"impressão digital: {marca.hexdigest()[:16]}")


if __name__ == "__main__":
    main()
