from flask import Flask, jsonify, request
from modules.vault_client import verify, readSecret
from modules.database import regAccess, searchLogs, createTable

app = Flask(__name__)

# Cria a tabela do SQLite
createTable()

# Criação das rotas
@app.route("/access")
def access():
    machine = request.args.get("maquina")
    client = verify(machine)
    try:
        resultado = readSecret(client, "nhi-credentials")
        regAccess(machine, "service-account", "Read")
        return jsonify({
            "Machine": machine,
            "Secret": str(resultado)
            })
    except Exception as e:
        regAccess(machine, "service-account", "Rejected")
        return jsonify({"Erro": str(e)})

@app.route("/logs")
def logs():
    logs = searchLogs()
    return jsonify({"logs": logs})

# Criação das rotas dos sites
from flask import Flask, jsonify, request, render_template

@app.route("/nhi1")
def page_nhi1():
    return render_template("nhi1.html")

@app.route("/nhi2")
def page_nhi2():
    return render_template("nhi2.html")

if __name__ == "__main__":
    app.run(debug=True)