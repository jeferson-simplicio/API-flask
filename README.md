# API RESTful de Cadastro e Consulta de Chamados

**Time / Integrantes:** Jeferson Simplício [e nomes dos demais membros do grupo]  
**Disciplina Integrada:** Programação para WEB  

---

## Sobre o Projeto

API RESTful desenvolvida em Python com **Flask** e documentada com **Flasgger (Swagger 2.0)** para gerenciamento de chamados de suporte técnico (abertura, listagem, consulta individual, atualização de estado/dados e exclusão) com armazenamento em memória.

---

## Instruções de Instalação e Execução Local

1. Certifique-se de ter o **Python 3.10+** e o gerenciador **`uv`** instalados no ambiente.
2. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/jeferson-simplicio/API-flask.git](https://github.com/jeferson-simplicio/API-flask.git)
   cd API-flask
   ```
3. Instale e sincronize as dependências (`Flask` e `Flasgger`):
   ```bash
   uv sync
   ```
4. Inicie o servidor local:
   ```bash
   uv run app.py
   ```
   A API estará em execução no endereço `http://127.0.0.1:5000`.

---

## Link da Documentação Interativa (Swagger 2.0)

Com o servidor em execução localmente, acesse a documentação completa das rotas, parâmetros e esquemas JSON através dos links:

* **Interface Swagger UI (testes interativos):** [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)
* **Especificação OpenAPI / Swagger JSON:** [http://127.0.0.1:5000/apispec_1.json](http://127.0.0.1:5000/apispec_1.json)

---

## Rotas Disponíveis e Como Testar

| Método HTTP | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está online e operacional | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo ID | `200 OK` / `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os dados e o status de um chamado | `200 OK` / `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente | `204 No Content` / `404 Not Found` |

### Exemplos de Requisição e Resposta (`curl`)

#### 1. Cadastrar um Chamado (`POST /chamados`)
**Requisição:**
```bash
curl -X POST [http://127.0.0.1:5000/chamados](http://127.0.0.1:5000/chamados) \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```
**Resposta (`201 Created`):**
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```

#### 2. Listar Todos os Chamados (`GET /chamados`)
**Requisição:**
```bash
curl -X GET [http://127.0.0.1:5000/chamados](http://127.0.0.1:5000/chamados)
```
**Resposta (`200 OK`):**
```json
[
  {
    "descricao": "A impressora do laboratório não aparece na rede.",
    "id": 1,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
]
```

#### 3. Consultar Chamado por ID (`GET /chamados/1`)
**Requisição:**
```bash
curl -X GET [http://127.0.0.1:5000/chamados/1](http://127.0.0.1:5000/chamados/1)
```
**Resposta (`200 OK`):**
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```

#### 4. Atualizar Chamado (`PUT /chamados/1`)
**Requisição:**
```bash
curl -X PUT [http://127.0.0.1:5000/chamados/1](http://127.0.0.1:5000/chamados/1) \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão no lab 2",
    "descricao": "Cabo de rede desconectado e driver desatualizado.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }'
```
**Resposta (`200 OK`):**
```json
{
  "descricao": "Cabo de rede desconectado e driver desatualizado.",
  "id": 1,
  "prioridade": "alta",
  "solicitante": "Ana",
  "status": "em_andamento",
  "titulo": "Impressora sem conexão no lab 2"
}
```

#### 5. Excluir Chamado (`DELETE /chamados/1`)
**Requisição:**
```bash
curl -X DELETE [http://127.0.0.1:5000/chamados/1](http://127.0.0.1:5000/chamados/1)
```
**Resposta (`204 No Content`):**
*(Corpo vazio)*

---

## Possíveis usos da nossa API

No mundo real, pequenos negócios, instituições de ensino, clínicas e prestadores de serviços locais costumam registrar solicitações de manutenção e atendimento de forma informal (por mensagens de texto, bilhetes em papel ou planilhas desatualizadas), o que gera perda de prazos e falta de visibilidade sobre o que ainda precisa ser resolvido.

Esta API pode servir como o núcleo (back-end) de um sistema leve de **Help Desk / Ordem de Serviço** para:
* **Laboratórios de informática e escolas públicas/universidades:** professores e técnicos podem registrar equipamentos com defeito (`POST /chamados`), priorizar urgências (`alta`, `media`, `baixa`) e acompanhar o andamento dos reparos (`status: aberto` para `em_andamento`).
* **Pequenas assistências técnicas e comércios locais:** atendentes podem cadastrar ordens de serviço de clientes, consultar rapidamente o histórico pelo identificador (`GET /chamados/{id}`) e atualizar o estado do atendimento em tempo real sem depender de sistemas pagos complexos.
* **Condomínios e associações comunitárias:** moradores podem abrir chamados de manutenção predial (iluminação, encanamento, limpeza), permitindo que a administração liste e organize as demandas por ordem de prioridade.