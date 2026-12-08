import platform
import subprocess
from importlib.metadata import version

import httpx

print("Python", platform.python_version())
for pacote in [
    "torch",
    "transformers",
    "sentence-transformers",
    "peft",
    "openai",
    "psycopg",
    "pgvector",
    "pypdf",
]:
    print(f"{pacote:22s}{version(pacote)}")
r = subprocess.run(
    ["llama", "version"], capture_output=True, text=True
)
build = (r.stdout + r.stderr).split("(")[1].split(",")[0]
print("llama.cpp".ljust(22) + build)
props = httpx.get("http://llm:8080/props").json()
modelo = props["model_path"].split("/")[-1]
contexto = props["default_generation_settings"]["n_ctx"]
print(
    f"servidor de modelo    {modelo}, contexto de {contexto}"
)
