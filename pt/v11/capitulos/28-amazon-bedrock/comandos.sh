# comandos do capítulo — rode um a um, como no livro

aws configure sso           # uma vez, com o usuário novo
aws sts get-caller-identity # confere quem você é


aws s3 rm s3://garca-real-desafio --recursive
aws s3 rb s3://garca-real-desafio
