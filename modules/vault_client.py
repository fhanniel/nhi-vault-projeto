from dotenv import load_dotenv
import hvac
import os
load_dotenv()

# Cria o Client
def createClient(token):
    return hvac.Client(url=os.environ["VAULT_ADDR"], token=token)

# Verifica a máquina (NHI), atribui o token e cria o client com base na mesma
def verify(name):
    if name == "nhi1":
        token = os.environ["VAULT_TOKEN_NHI1"]
    elif name == "nhi2":
        token = os.environ["VAULT_TOKEN_NHI2"]
    else:
        print("Máquina não reconhecida.")
        return None    
    print(f"A máquina é: {name}")
    return createClient(token)

# Lê as informações que estão no Vault
def readSecret(client, path):
    resultado = client.secrets.kv.read_secret_version(path=path, raise_on_deleted_version=True)
    print(resultado["data"]["data"])
    return resultado["data"]["data"]
