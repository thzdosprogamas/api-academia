API de Academia — FastAPI

API simples construída com FastAPI, focada em estudo e prática de back-end.
Permite gerenciar alunos, instrutores e aulas usando operações CRUD.

📌 Endpoints
Alunos

GET /alunos — lista todos os alunos

GET /alunos/{id} — retorna um aluno específico

POST /alunos — cria um novo aluno

PUT /alunos/{id} — atualiza um aluno

DELETE /alunos/{id} — remove um aluno

Instrutores

GET /instrutores — lista todos

POST /instrutores — cria um instrutor

Aulas

GET /aulas — lista todas

POST /aulas — cria uma aula

▶️ Como rodar
uvicorn main:app --reload


Acesse:

http://127.0.0.1:8000/docs

🎯 Objetivo do projeto

Praticar:

Estrutura de API

CRUD completo

Modelos com Pydantic

Rotas organizadas

Teste no Swagger UI
