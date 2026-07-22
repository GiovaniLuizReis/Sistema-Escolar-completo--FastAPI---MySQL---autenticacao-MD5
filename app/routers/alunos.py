from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..auth import login_obrigatorio
from .. import models, schemas

router = APIRouter(prefix="/api/alunos", tags=["Alunos"])


@router.get("", response_model=List[schemas.AlunoOut])
def listar_alunos(db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    """1. Listar todos os alunos cadastrados."""
    return db.query(models.Aluno).order_by(models.Aluno.nome).all()


@router.get("/{aluno_id}", response_model=schemas.AlunoOut)
def obter_aluno(aluno_id: int, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    return db.query(models.Aluno).filter(models.Aluno.id == aluno_id).first()


@router.post("", response_model=schemas.AlunoOut)
def criar_aluno(aluno: schemas.AlunoCreate, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    novo = models.Aluno(**aluno.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo
