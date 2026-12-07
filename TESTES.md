# Registro de Testes Manuais — Swagger UI

Roteiro executado em sequência após inicialização limpa do servidor Flask (`uv run app.py`) através da interface Swagger UI (`/apidocs/`).

---

### Passo 1 — Listar sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` e array JSON vazio.
* **Status e resultado observados:** Status HTTP `200 OK`
  ```json
  []
  ```
* **Resultado:** Sucesso

---

### Passo 2 — Cadastrar dois chamados diferentes
* **Operação executada:** `POST /chamados` (2 execuções)
* **JSON enviado (Chamado 1):**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```
* **JSON enviado (Chamado 2):**
  ```json
  {
    "titulo": "Monitor não liga",
    "descricao": "O monitor da bancada 4 não dá sinal de vídeo.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```
* **Resultado esperado:** Status HTTP `201` em ambos, com IDs distintos (`1` e `2`) e `status` inicial `"aberto"`.
* **Status e resultado observados:** Status HTTP `201 Created` em ambas as requisições. O primeiro registro recebeu `"id": 1` e `"status": "aberto"`; o segundo recebeu `"id": 2` e `"status": "aberto"`.
* **Resultado:** Sucesso

---

### Passo 3 — Listar os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` e array JSON contendo os dois registros cadastrados.
* **Status e resultado observados:** Status HTTP `200 OK`
  ```json
  [
    {
      "descricao": "A impressora do laboratório não aparece na rede.",
      "id": 1,
      "prioridade": "media",
      "solicitante": "Ana",
      "status": "aberto",
      "titulo": "Impressora sem conexão"
    },
    {
      "descricao": "O monitor da bancada 4 não dá sinal de vídeo.",
      "id": 2,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Monitor não liga"
    }
  ]
  ```
* **Resultado:** Sucesso

---

### Passo 4 — Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Status HTTP `200` e os dados correspondentes a cada identificador.
* **Status e resultado observados:** Status HTTP `200 OK` em ambas as consultas, retornando os dados respectivos dos chamados `1` e `2`.
* **Resultado:** Sucesso

---

### Passo 5 — Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão no lab 2",
    "descricao": "Cabo de rede desconectado e driver desatualizado.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }
  ```
* **Resultado esperado:** Status HTTP `200`, mesmo ID (`1`) preservado e campos atualizados.
* **Status e resultado observados:** Status HTTP `200 OK`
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
* **Resultado:** Sucesso

---

### Passo 6 — Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Primeiro chamado atualizado e segundo chamado preservado sem alterações.
* **Status e resultado observados:** Status HTTP `200 OK` em ambos. Chamado `1` exibiu os novos valores (`status: "em_andamento"`, `prioridade: "alta"`) e Chamado `2` permaneceu intacto (`status: "aberto"`).
* **Resultado:** Sucesso

---

### Passo 7 — Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** Status HTTP `204`, sem corpo na resposta.
* **Status e resultado observados:** Status HTTP `204 No Content` (resposta sem corpo).
* **Resultado:** Sucesso

---

### Passo 8 — Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status HTTP `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** Status HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
* **Resultado:** Sucesso

---

### Passo 9 — Listar novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` contendo apenas o segundo chamado (`id: 2`).
* **Status e resultado observados:** Status HTTP `200 OK`
  ```json
  [
    {
      "descricao": "O monitor da bancada 4 não dá sinal de vídeo.",
      "id": 2,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Monitor não liga"
    }
  ]
  ```
* **Resultado:** Sucesso

---

### Passo 10 — Atualizar e excluir um ID inexistente
* **Operação executada:** `PUT /chamados/99` e `DELETE /chamados/99`
* **JSON enviado no PUT:**
  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Teste de atualização em ID inválido.",
    "solicitante": "Ana",
    "status": "aberto",
    "prioridade": "baixa"
  }
  ```
* **Resultado esperado:** Status HTTP `404` em ambas as operações, sem alterar os registros existentes.
* **Status e resultado observados:** Status HTTP `404 Not Found` em ambas, mantendo o registro `id: 2` inalterado.
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
* **Resultado:** Sucesso