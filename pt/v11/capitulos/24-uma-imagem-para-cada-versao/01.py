import subprocess
import sys

subprocess.run(["docker", "save", "assistente", "-o",
                "imagem.tar"], check=True)
achados = subprocess.run(
    [sys.executable, "camada/procura_segredo.py",
     "imagem.tar", "sk-ant-"],
    capture_output=True, text=True).stdout
if achados:
    print(achados)
    sys.exit(1)
