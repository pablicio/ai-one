# comandos do capítulo — rode um a um, como no livro

docker run -d --name phoenix --network ai-one-v11_default \
  -p 6006:6006 -e PHOENIX_ENABLE_AUTH=false \
  arizephoenix/phoenix:version-21.0.0


python envia.py http://phoenix:6006/v1/traces


docker exec ai-one-v11-db-1 psql -U assistente -d clube \
  -c "CREATE DATABASE langfuse"


echo "CHAVE_LANGFUSE=$(openssl rand -hex 32)" > .env


docker stop ai-one-v11-llm-1
docker compose -f compose.langfuse.yaml up -d


python -c "import httpx; httpx.put('http://s3:8333/langfuse')"


CHAVE=$(printf 'pk-lf-livro:sk-lf-livro' | base64)
python envia.py http://web:3000/api/public/otel/v1/traces \
  "Authorization=Basic $CHAVE"
