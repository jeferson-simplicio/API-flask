from flask import Flask, jsonify, request

app = Flask(__name__)

chamados = []
proximo_id = 1


@app.route("/", methods=["GET"])
def index():
    return jsonify({"mensagem": "API de Chamados está rodando!"})


@app.route("/chamados", methods=["POST"])
def criar_chamado():
    global proximo_id
    dados = request.get_json()

    novo_chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto",
    }

    chamados.append(novo_chamado)
    proximo_id += 1

    return jsonify(novo_chamado), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    return jsonify(chamados), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def buscar_chamado(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)