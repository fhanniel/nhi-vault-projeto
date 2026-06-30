from dotenv import load_dotenv
import hvac
import os
load_dotenv()

# Conecta no vault, variáveis de ambiente no env
vault_addr = os.environ["VAULT_ADDR"]
vault_token = os.environ["VAULT_TOKEN"]

# Cria o client
client = hvac.Client(
    url=vault_addr,
    token=vault_token
)

# Verifica se o client está autenticado e faz o tratamento de erros.
try:
    resultado = client.is_authenticated() == True
    print("Autenticado")
except Exception as e:
    print(f"Acesso negado: {e}")

# Mostra o secret armazenado no vault
resultado = client.secrets.kv.read_secret_version(path="meubanco", raise_on_deleted_version=True)
user = resultado["data"]["data"]["usuario"]
senha = resultado["data"]["data"]["senha"]

print(user, " ", senha)
