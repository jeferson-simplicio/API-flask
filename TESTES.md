# Registro de Testes — CRUD Persistido em SQLite

Testes executados pela Swagger UI (`/apidocs/`) validando a persistência real no banco `instance/chamados.db` após reinicializações do servidor Flask (`uv run app.py`).

---

### Teste 1 — Cadastro e persistência após reiniciar a API
* **Operação executada:** `POST /chamados`
* **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```
* **Resultado esperado:** Status `201 Created` com ID gerado pelo SQLite e `status: "aberto"`. Após parar e reiniciar a API, `GET /chamados/<id>` deve retornar `200 OK` com os mesmos dados.
* **Resultado observado:** Chamado criado com sucesso (`201`). Após reinicialização completa do servidor, o registro permaneceu disponível na consulta por ID (`200 OK`).
* **Status:** Sucesso

---

### Teste 2 — Atualização e persistência após reiniciar a API
* **Operação executada:** `PUT /chamados/<id>`
* **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão no lab 2",
    "descricao": "Cabo de rede desconectado e driver desatualizado.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em_andamento"
  }
  ```
* **Resultado esperado:** Status `200 OK` preservando o ID original e atualizando os campos. Após reiniciar a API, os novos valores devem permanecer gravados.
* **Resultado observado:** Registro atualizado (`200 OK`). Após reiniciar o servidor, `GET /chamados/<id>` retornou exatamente os dados atualizados.
* **Status:** Sucesso

---

### Teste 3 — Isolamento entre registros
* **Operação executada:** Cadastro de um segundo chamado (`POST /chamados`), seguido de atualização e exclusão do primeiro registro.
* **Resultado esperado:** O segundo chamado permanece intacto após alterações e exclusão do primeiro.
* **Resultado observado:** Listagem (`GET /chamados`) confirmou que o segundo chamado não sofreu nenhuma modificação.
* **Status:** Sucesso

---

### Teste 4 — Exclusão e persistência após reiniciar a API
* **Operação executada:** `DELETE /chamados/<id>` seguido de reinício da API e `GET /chamados/<id>`.
* **Resultado esperado:** Status `204 No Content` sem corpo na exclusão, e `404 Not Found` na consulta após reiniciar o servidor.
* **Resultado observado:** Exclusão retornou `204` sem corpo. Após reiniciar a API, a consulta retornou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.
* **Status:** Sucesso

---

### Teste 5 — Operações com ID inexistente
* **Operações executadas:** `GET /chamados/999`, `PUT /chamados/999` e `DELETE /chamados/999`.
* **Resultado esperado:** Status `404 Not Found` com mensagem JSON em todas as operações.
* **Resultado observado:** Todas retornaram `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.
* **Status:** Sucesso