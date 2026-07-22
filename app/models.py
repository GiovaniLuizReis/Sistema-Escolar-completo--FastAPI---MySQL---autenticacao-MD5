"""
Modelos ORM (SQLAlchemy) — espelham as tabelas criadas em sql/schema.sql
"""
from sqlalchemy import (
    Column, Integer, String, Numeric, ForeignKey, UniqueConstraint, Boolean
)
from sqlalchemy.orm import relationship
from .database import Base


class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    rua = Column(String(150))
    numero = Column(String(10))
    bairro = Column(String(100))
    cidade = Column(String(100))
    estado = Column(String(2))
    telefone = Column(String(20))

    matriculas = relationship("Matricula", back_populates="aluno")


class Professor(Base):
    __tablename__ = "professores"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    rua = Column(String(150))
    numero = Column(String(10))
    bairro = Column(String(100))
    cidade = Column(String(100))
    estado = Column(String(2))
    telefone = Column(String(20))

    disciplinas = relationship("Disciplina", back_populates="professor")


class Disciplina(Base):
    __tablename__ = "disciplinas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    horario = Column(String(50))
    professor_id = Column(Integer, ForeignKey("professores.id"), nullable=False)

    professor = relationship("Professor", back_populates="disciplinas")
    matriculas = relationship("Matricula", back_populates="disciplina")


class Matricula(Base):
    __tablename__ = "matriculas"
    __table_args__ = (UniqueConstraint("aluno_id", "disciplina_id", name="uq_aluno_disciplina"),)

    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"), nullable=False)
    disciplina_id = Column(Integer, ForeignKey("disciplinas.id"), nullable=False)
    nota1 = Column(Numeric(4, 2))
    nota2 = Column(Numeric(4, 2))
    nota3 = Column(Numeric(4, 2))
    nota4 = Column(Numeric(4, 2))

    aluno = relationship("Aluno", back_populates="matriculas")
    disciplina = relationship("Disciplina", back_populates="matriculas")

    @property
    def media(self):
        notas = [n for n in (self.nota1, self.nota2, self.nota3, self.nota4) if n is not None]
        if not notas:
            return None
        return round(float(sum(notas)) / len(notas), 2)

    @property
    def situacao(self):
        media = self.media
        if media is None:
            return "Sem notas"
        return "Aprovado" if media >= 6.0 else "Reprovado"


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    senha_md5 = Column(String(32), nullable=False)
    nome = Column(String(150))
    ativo = Column(Boolean, default=True)
