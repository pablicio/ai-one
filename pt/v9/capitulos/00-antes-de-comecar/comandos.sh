# comandos do capítulo — rode um a um, como no livro

docker build -t ai-one:v9 .
docker run --rm -it -v "${PWD}:/projeto" ai-one:v9 bash


python -m dados.gerar_sprites
