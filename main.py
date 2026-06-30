from dotenv import load_dotenv
from modules.vault_client import createClient, readSecret, verify
from modules.database import createTable, regAccess, searchLogs
import os
import hvac
load_dotenv()

# Seleciona a máquina
machine = "nhi1"

# Cria o banco de dados
createTable()
client = verify(machine)

# Tenta acesso ao secret no vault, se não, trata o erro.
try:
    resultado = readSecret(client, "nhi-credentials")
    regAccess(machine, "service-account", "Read")
    print("Acesso concedido")
except Exception as e:
    regAccess(machine, "service-account", "Rejected")
    print(f"Acesso negado: {e}")
