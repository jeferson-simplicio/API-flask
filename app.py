import os
import sqlite3
from flask import Flask, jsonify, request, g
from flasgger import Swagger

app = Flask(__name__)

# Caminho do banco SQLite dentro da pasta instance/
DATABASE = os.path.join(app.instance_path, "chamados.db")

# Configuração do Swagger 2.0
app.config["SWAGGER"] = {
    "title": "API de Cadastro e Consulta de Chamados (SQLite)",
    "uiversion": 3,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Cadastro e Consulta de Chamados",
        "description": "API RESTful para gerenciamento de chamados de suporte com persistência em SQLite.",
        "version": "2.0.0",
    },
    "tags": [
        {"name": "Sistema", "description": "Verificação de status da API"},
        {"name": "Chamados", "description": "Operações CRUD persistidas em SQLite"},
    ],
}

swagger = Swagger(app, template=swagger_template)


# --- Funções de Conexão e Inicialização do SQLite ---

def get_db():
    if "db" not in g:
        os.makedirs(app.instance_path, exist_ok=True)
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    os.makedirs(app.instance_path, exist_ok=True)
    db = sqlite3.connect(DATABASE)
    with app.open_resource("schema.sql", mode="r", encoding="utf-8") as f:
        db.executescript(f.read())
    db.commit()
    db.close()


@app.cli.command("init-db")
def init_db_command():
    """Inicializa o banco de dados SQLite sem apagar registos existentes."""
    init_db()
    print("Banco de dados inicializado com sucesso em:", DATABASE)


def row_to_dict(row):
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "descricao": row["descricao"],
        "solicitante": row["solicitante"],
        "prioridade": row["prioridade"],
        "status": row["status"],
    }


# --- Rotas da API ---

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


@app.route("/chamados", methods=["POST"])
def criar_chamado():
    """
    Cadastra um novo chamado no banco de dados SQLite.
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
        description: Chamado cadastrado com sucesso no SQLite.
        examples:
          application/json:
            id: 1
            titulo: "Impressora sem conexão"
            descricao: "A impressora do laboratório não aparece na rede."
            solicitante: "Ana"
            prioridade: "media"
            status: "aberto"
      400:
        description: Campos obrigatórios ausentes ou inválidos.
        examples:
          application/json:
            erro: "Campos obrigatórios: titulo, descricao, solicitante, prioridade."
    """
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Corpo JSON inválido ou vazio."}), 400

    campos_obrigatorios = ("titulo", "descricao", "solicitante", "prioridade")
    for campo in campos_obrigatorios:
        if not dados.get(campo) or not str(dados.get(campo)).strip():
            return jsonify({"erro": f"O campo '{campo}' é obrigatório."}), 400

    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            dados["titulo"].strip(),
            dados["descricao"].strip(),
            dados["solicitante"].strip(),
            dados["prioridade"].strip(),
            "aberto",
        ),
    )
    db.commit()

    novo_id = cursor.lastrowid
    row = db.execute("SELECT * FROM chamados WHERE id = ?", (novo_id,)).fetchone()
    return jsonify(row_to_dict(row)), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Lista todos os chamados persistidos no SQLite.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Array de chamados (retorna [] se não houver registos).
        examples:
          application/json:
            - id: 1
              titulo: "Impressora sem conexão"
              descricao: "A impressora do laboratório não aparece na rede."
              solicitante: "Ana"
              prioridade: "media"
              status: "aberto"
    """
    db = get_db()
    rows = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return jsonify([row_to_dict(row) for row in rows]), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def buscar_chamado(id):
    """
    Consulta um chamado específico pelo seu identificador único no SQLite.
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
        description: Chamado não encontrado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    db = get_db()
    row = db.execute("SELECT * FROM chamados WHERE id = ?", (id,)).fetchone()
    if row is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(row_to_dict(row)), 200


@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """
    Atualiza título, descrição, solicitante, prioridade e status de um chamado no SQLite, preservando o ID.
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
            - prioridade
            - status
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
            prioridade:
              type: string
              example: "alta"
            status:
              type: string
              example: "em_andamento"
    responses:
      200:
        description: Chamado atualizado com sucesso.
        examples:
          application/json:
            id: 1
            titulo: "Impressora sem conexão no lab 2"
            descricao: "Cabo de rede desconectado e driver desatualizado."
            solicitante: "Ana"
            prioridade: "alta"
            status: "em_andamento"
      400:
        description: Campos obrigatórios ausentes ou inválidos.
        examples:
          application/json:
            erro: "Campos obrigatórios: titulo, descricao, solicitante, prioridade, status."
      404:
        description: Chamado não encontrado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Corpo JSON inválido ou vazio."}), 400

    campos_obrigatorios = ("titulo", "descricao", "solicitante", "prioridade", "status")
    for campo in campos_obrigatorios:
        if not dados.get(campo) or not str(dados.get(campo)).strip():
            return jsonify({"erro": f"O campo '{campo}' é obrigatório."}), 400

    db = get_db()
    cursor = db.execute(
        """
        UPDATE chamados
        SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
        WHERE id = ?
        """,
        (
            dados["titulo"].strip(),
            dados["descricao"].strip(),
            dados["solicitante"].strip(),
            dados["prioridade"].strip(),
            dados["status"].strip(),
            id,
        ),
    )
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    row = db.execute("SELECT * FROM chamados WHERE id = ?", (id,)).fetchone()
    return jsonify(row_to_dict(row)), 200


@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """
    Remove um chamado do banco de dados SQLite pelo seu identificador.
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
        description: Chamado não encontrado.
        examples:
          application/json:
            mensagem: "Chamado não encontrado"
    """
    db = get_db()
    cursor = db.execute("DELETE FROM chamados WHERE id = ?", (id,))
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)