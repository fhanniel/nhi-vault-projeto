# Nota:
# Visto que o objetivo era apenas demonstrar credendicais expostas, o sistema de autenticação não se faz necessário.

# Credenciais da NHI hardcoded
Machine = "NHI1"
TokenMaquina = "123qwerty"

# Lista de acessos para o sistema de autenticação
whitelist = ["NHI1"]

# Cria os tokens
class Token:
    def __init__(self, token):
        self.token = token

tokens = []
tokens.append(Token("123qwerty"))


# Autenticação baseado na máquina e no token
def auth():
    for m in whitelist:
        for t in tokens:
            if m == Machine and t.token == TokenMaquina:
                print("Autenticado.")
            else:
                print("Não autenticado.")

auth()