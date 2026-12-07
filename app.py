from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

# Configuração do Swagger 2.0
app.config["SWAGGER"] = {
    "title": "API de Cadastro e Consulta de Chamados",
    "uiversion": 3,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Cadastro e Consulta de Chamados",
        "description": "API REST em memória para gerenciamento de chamados de suporte.",
        "version": "1.0.0",
    },
    "tags": [
        {"name": "Sistema", "description": "Verificação de status da API"},
        {"name": "Chamados", "description": "Operações CRUD de chamados"},
    ],
}

swagger = Swagger(app, template=swagger_template)

# Armazenamento em memoria
chamados = []
proximo_id = 1


# Rota inicial — GET /
@app.route("/", methods=["GET"])
def index():
    """
    Verifica se a API está em execução.
    ---
    tags:
      - Sistema
    responses:
      200:
        description: API online e funcionando corretamente.
        examples:
          application/json:
            mensagem: "API de Chamados está rodando!"
    """
    return jsonify({"mensagem": "API de Chamados está rodando!"}), 200


# 1. Cadastrar um chamado — POST /chamados
@app.route("/chamados", methods=["POST"])
def criar_chamado():
    """
    Cadastra um novo chamado em memória.
    ---
    tags:
      - Chamados
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do novo chamado a ser cadastrado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "media"
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        examples:
          application/json:
            id: 1
            titulo: "Impressora sem conexão"
            descricao: "A impressora do laboratório não aparece na rede."
            solicitante: "Ana"
            prioridade: "media"
            status: "aberto"
    """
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


# 2. Listar os chamados — GET /chamados
@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Lista todos os chamados cadastrados em memória.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados (retorna array vazio se não houver registros).
        examples:
          application/json:
            - id: 1
              titulo: "Impressora sem conexão"
              descricao: "A impressora do laboratório não aparece na rede."
              solicitante: "Ana"
              prioridade: "media"
              status: "aberto"
    """
    return jsonify(chamados), 200


# 3. Consultar por identificador — GET /chamados/{id}
@app.route("/chamados/<int:id>", methods=["GET"])
def buscar_chamado(id):
    """
    Consulta um chamado específico pelo seu identificador único.
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador inteiro do chamado.
    responses:
      200:
        description: Dados do chamado encontrado.
        examples:
          application/json:
            id: 1
            titulo: "Impressora sem conexão"
            descricao: "A impressora do laboratório não aparece na rede."
            solicitante: "Ana"
            prioridade: "media"
            status: "aberto"
      404:
        description: Chamado não encontrado para o ID informado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


# 4. Atualizar um chamado — PUT /chamados/{id}
@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """
    Atualiza os campos editáveis de um chamado existente, preservando seu ID.
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador inteiro do chamado a ser atualizado.
      - in: body
        name: body
        required: true
        description: Novos dados do chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão no lab 2"
            descricao:
              type: string
              example: "Cabo de rede desconectado e driver desatualizado."
            solicitante:
              type: string
              example: "Ana"
            status:
              type: string
              example: "em_andamento"
            prioridade:
              type: string
              example: "alta"
    responses:
      200:
        description: Chamado atualizado com sucesso.
        examples:
          application/json:
            id: 1
            titulo: "Impressora sem conexão no lab 2"
            descricao: "Cabo de rede desconectado e driver desatualizado."
            solicitante: "Ana"
            status: "em_andamento"
            prioridade: "alta"
      404:
        description: Chamado não encontrado para o ID informado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados.get("titulo", chamado["titulo"])
            chamado["descricao"] = dados.get("descricao", chamado["descricao"])
            chamado["solicitante"] = dados.get("solicitante", chamado["solicitante"])
            chamado["status"] = dados.get("status", chamado["status"])
            chamado["prioridade"] = dados.get("prioridade", chamado["prioridade"])
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


# 5. Excluir um chamado — DELETE /chamados/{id}
@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """
    Remove um chamado existente da memória pelo seu identificador.
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: Identificador inteiro do chamado a ser excluído.
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo na resposta).
      404:
        description: Chamado não encontrado para o ID informado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    for i, chamado in enumerate(chamados):
        if chamado["id"] == id:
            chamados.pop(i)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)