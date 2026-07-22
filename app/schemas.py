
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


# ---------------------- Alunos ----------------------
class AlunoBase(BaseModel):
    nome: str
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    telefone: Optional[str] = None


class AlunoCreate(AlunoBase):
    pass


class AlunoOut(AlunoBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


# ---------------------- Professores ----------------------
class ProfessorBase(BaseModel):
    nome: str
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    telefone: Optional[str] = None


class ProfessorCreate(ProfessorBase):
    pass


class ProfessorOut(ProfessorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


# ---------------------- Disciplinas ----------------------
class DisciplinaBase(BaseModel):
    nome: str
    horario: Optional[str] = None
    professor_id: int


class DisciplinaCreate(DisciplinaBase):
    pass


class DisciplinaOut(DisciplinaBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    professor_nome: Optional[str] = None


# ---------------------- Relatórios ----------------------
class AlunoNotasOut(BaseModel):
    aluno_id: int
    aluno_nome: str
    nota1: Optional[float] = None
    nota2: Optional[float] = None
    nota3: Optional[float] = None
    nota4: Optional[float] = None
    media: Optional[float] = None
    situacao: Optional[str] = None


class RelatorioDisciplinaOut(BaseModel):
    disciplina_id: int
    disciplina_nome: str
    horario: Optional[str] = None
    professor_nome: str
    alunos: List[AlunoNotasOut]


class DisciplinaAlunoOut(BaseModel):
    disciplina_id: int
    disciplina_nome: str
    horario: Optional[str] = None
    professor_nome: str
    nota1: Optional[float] = None
    nota2: Optional[float] = None
    nota3: Optional[float] = None
    nota4: Optional[float] = None
    media: Optional[float] = None
    situacao: Optional[str] = None


class RelatorioAlunoOut(BaseModel):
    aluno_id: int
    aluno_nome: str
    endereco: str
    telefone: Optional[str] = None
    disciplinas: List[DisciplinaAlunoOut]


# ---------------------- Autenticação ----------------------
class LoginRequest(BaseModel):
    username: str
    password: str


class UsuarioOut(BaseModel):
    id: int
    username: str
    nome: Optional[str] = None
