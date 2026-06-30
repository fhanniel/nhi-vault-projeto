#!/bin/bash

# Exporta automaticamente as variáveis de ambiente para o terminal
set -a
source .env
set +a

# Configura o secret do banco
vault kv put secret/nhi-credentials token="tk_prod_x9f2k1" endpoint="https://internal.service/api"

# Registra a policy de leitura para pagamentos
vault policy write nhi1 policies/policy-nhi1.hcl

# Cria os tokens vinculados às policies
vault token create -policy="nhi1"
vault token create -policy="default"