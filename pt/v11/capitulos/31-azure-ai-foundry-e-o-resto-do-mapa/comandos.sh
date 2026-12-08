# comandos do capítulo — rode um a um, como no livro

az login
az group create --name garca-desafio --location brazilsouth


az cognitiveservices account create --name garca-foundry \
  --resource-group garca-desafio --kind AIServices \
  --sku S0 --location brazilsouth


az group delete --name garca-desafio --yes
