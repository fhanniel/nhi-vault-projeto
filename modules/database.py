import sqlite3

# Cria o banco de dados
def createTable():
    conn = sqlite3.connect("nhi-credentials")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nhi_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_maquina TEXT,
            tipo TEXT,
            permissao TEXT
        )
    """)
    conn.commit()
    conn.close()

# Registra o acesso no banco de dados, disponível no /logs ou na página de acesso da NHI1
def regAccess(nome_maquina, tipo, permissao):
    conn = sqlite3.connect("nhi-credentials")
    cursor = conn.cursor()
    cursor.execute ("""
        INSERT INTO nhi_logs (nome_maquina, tipo, permissao)
        VALUES (?, ?, ?)""", (nome_maquina, tipo, permissao))
    conn.commit()
    conn.close()

# Puxa os logs no banco
def searchLogs():
    conn = sqlite3.connect("nhi-credentials")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM nhi_logs 
    """)
    return cursor.fetchall()
    conn.close()

