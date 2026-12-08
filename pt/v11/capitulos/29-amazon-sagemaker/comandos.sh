# comandos do capítulo — rode um a um, como no livro

CONTA=$(aws sts get-caller-identity --query Account \
  --output text)
ECR=$CONTA.dkr.ecr.sa-east-1.amazonaws.com
aws ecr get-login-password --region sa-east-1 \
  | docker login --username AWS --password-stdin $ECR
docker tag roteador-sm $ECR/roteador:0572acd7dda9
docker push $ECR/roteador:0572acd7dda9


aws sagemaker delete-endpoint --endpoint-name roteador
aws sagemaker delete-endpoint-config \
  --endpoint-config-name roteador-v2-tempo-real
aws sagemaker delete-model --model-name roteador-v2
aws s3 rm s3://garca-real-modelos --recursive
aws s3 rb s3://garca-real-modelos
