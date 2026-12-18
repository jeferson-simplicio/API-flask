# API RESTful de Cadastro e Consulta de Chamados (SQLite)

**Estudante:** Jeferson Simplício  
**Disciplina:** Desenvolvimento Web / Programação para WEB  

## Requisitos e Instalação

* Python 3.10 ou superior
* Gerenciador de pacotes **`uv`**

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/jeferson-simplicio/API-flask.git](https://github.com/jeferson-simplicio/API-flask.git)
   cd API-flask
   ```
2. Instale e sincronize as dependências com `uv`:
   ```bash
   uv sync
   ```

## Inicialização do Banco de Dados (SQLite)

Execute o comando abaixo para criar a pasta `instance/` e inicializar o banco `instance/chamados.db` a partir do arquivo `schema.sql` (não apaga registros já existentes):

```bash
uv run flask --app app init-db
```

## Execução da API

```bash
uv run app.py
```

A API estará disponível em `http://127.0.0.1:5000`.

## Documentação Swagger

Com o servidor em execução:
* **Swagger UI:** `http://127.0.0.1:5000/apidocs/`
* **Especificação JSON:** `http://127.0.0.1:5000/apispec_1.json`

## Endpoints Disponíveis

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está online (`200 OK`) |
| `POST` | `/chamados` | Cadastra um novo chamado no SQLite (`201 Created` / `400`) |
| `GET` | `/chamados` | Lista todos os chamados (`200 OK`) |
| `GET` | `/chamados/<id>` | Consulta chamado por ID (`200 OK` / `404 Not Found`) |
| `PUT` | `/chamados/<id>` | Atualiza um chamado preservando o ID (`200 OK` / `400` / `404`) |
| `DELETE` | `/chamados/<id>` | Remove um chamado do SQLite (`204 No Content` / `404`) |

## Exemplos de JSON

### Cadastro (`POST /chamados`)
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização (`PUT /chamados/<id>`)
```json
{
  "titulo": "Impressora sem conexão no lab 2",
  "descricao": "Cabo de rede desconectado e driver desatualizado.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

## Registro de Testes

Os testes de persistência e CRUD estão documentados em [`TESTES.md`](./TESTES.md).