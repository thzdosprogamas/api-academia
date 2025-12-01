from fastapi import FastAPI, HTTPException
from model import Aluno, Instrutor, Aula

app = FastAPI()

alunos = []
instrutores = []
aulas = []

@app.get("/alunos", response_model=list[Aluno])
def listar_alunos():
    return alunos

@app.get("/alunos/{aluno_id}", response_model=Aluno)
def obter_aluno(aluno_id: int):
    for aluno in alunos:
        if aluno.id == aluno_id:
            return aluno
    raise HTTPException(status_code=404, detail="Aluno não encontrado")

@app.post("/alunos", response_model=Aluno)
def criar_aluno(aluno: Aluno):
    alunos.append(aluno)
    return aluno

@app.put("/alunos/{aluno_id}", response_model=Aluno)
def atualizar_aluno(aluno_id: int, aluno_atualizado: Aluno):    
    for index, aluno in enumerate(alunos):
        if aluno.id == aluno_id:
            alunos[index] = aluno_atualizado
            return aluno_atualizado
    raise HTTPException(status_code=404, detail="Aluno não encontrado")

@app.delete("/alunos/{aluno_id}")
def deletar_aluno(aluno_id: int):
    for index, aluno in enumerate(alunos):
        if aluno.id == aluno_id:
            del alunos[index]
            return {"detail": "Aluno deletado com sucesso"}
    raise HTTPException(status_code=404, detail="Aluno não encontrado")

@app.get("/instrutores", response_model=list[Instrutor])
def listar_instrutores():
    return instrutores

@app.post("/instrutores", response_model=Instrutor)
def criar_instrutor(instrutor: Instrutor):
    instrutores.append(instrutor)
    return instrutor

@app.get("/aulas", response_model=list[Aula])
def listar_aulas(): 
    return aulas

@app.post("/aulas", response_model=Aula)
def criar_aula(aula: Aula):
    aulas.append(aula)
    return aula