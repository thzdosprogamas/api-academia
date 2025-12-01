from pydantic import BaseModel
from typing import List

class Aluno(BaseModel):
    id: int
    nome: str
    idade: int
    aulas_inscritas: List[int] = []

class Instrutor(BaseModel):
    id: int
    nome: str
    especialidade: str
    aulas_ministradas: List[int] = []

class Aula(BaseModel):
    id: int
    nome: str
    descricao: str
    instrutor: int
    alunos_inscritos: List[int] = []
