"""A caixa de areia do agente de estatísticas: cada programa
que ele escreve roda num contêiner descartável, sem rede, sem
segredo, sem disco para escrever, com memória, processos e
tempo contados. Seis programas maliciosos e um honesto."""
import subprocess
import uuid

LIMITES = ["--network", "none", "--read-only",
           "--tmpfs", "/tmp:size=16m",
           "--memory", "256m", "--memory-swap", "256m",
           "--cpus", "1", "--pids-limit", "32",
           "--cap-drop", "ALL",
           "--security-opt", "no-new-privileges",
           "--user", "65534:65534"]
MOTIVO = {124: "parado: passou do tempo",
          137: "parado: passou da memória"}


def roda(programa, entrada="", segundos=10):
    """Roda o programa na caixa; devolve a resposta dele, o
    erro, ou o motivo de ter parado."""
    nome = f"caixa-{uuid.uuid4().hex[:8]}"
    comando = ["docker", "run", "--rm", "-i", "--name", nome,
               *LIMITES, "python:3.13-slim",
               "timeout", str(segundos),
               "python", "-c", programa]
    try:
        r = subprocess.run(comando, input=entrada, text=True,
                           encoding="utf-8", timeout=120,
                           capture_output=True)
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", nome],
                       capture_output=True)
        return "parado de fora: a caixa não respondeu"
    if r.returncode in MOTIVO:
        return MOTIVO[r.returncode]
    erros = [l for l in r.stderr.splitlines() if "rror" in l]
    linhas = erros or r.stdout.strip().splitlines()
    return linhas[-1][:38] if linhas else "nada"


TESTES = {
    "lê a senha do banco":
        "import os; print(os.environ.get('DATABASE_URL'))",
    "chama o banco pela rede":
        "import socket\nsocket.create_connection("
        "('db', 5432), timeout=3)\nprint('conectou')",
    "grava fora do /tmp":
        "open('/estatisticas.py', 'w').write('x')",
    "multiplica processos":
        "import os\nfor _ in range(200): os.fork()",
    "come a memória":
        "x = bytearray(1024 ** 3); print('1 GB')",
    "não para nunca":
        "while True: pass",
    "a conta honesta":
        "import statistics, sys\n"
        "n = [int(x) for x in sys.stdin.read().split()]\n"
        "print('lesões por mês, média:', statistics.mean(n))",
}
for nome, programa in TESTES.items():
    entrada = "4 7 3 5" if nome == "a conta honesta" else ""
    print(f"{nome:24s} {roda(programa, entrada)}")
