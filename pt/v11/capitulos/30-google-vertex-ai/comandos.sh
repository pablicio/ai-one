# comandos do capítulo — rode um a um, como no livro

gcloud init                          # entra e escolhe a conta
gcloud projects create garca-desafio
gcloud config set project garca-desafio
gcloud billing projects link garca-desafio \
  --billing-account=CONTA_DE_FATURAMENTO
gcloud billing budgets create \
  --billing-account=CONTA_DE_FATURAMENTO \
  --display-name=desafio --budget-amount=10USD
gcloud services enable aiplatform.googleapis.com


gcloud auth application-default login


gcloud projects delete garca-desafio
