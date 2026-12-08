# comandos do capítulo — rode um a um, como no livro

docker build -t ai-one:v10 .
docker volume create ai-one-cache
docker compose run --rm app python baixar.py


docker compose up -d db llm


docker compose run --rm app python -m dados.gerar_dados
