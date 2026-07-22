from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..auth import login_obrigatorio
from .. import models, schemas

router = APIRouter(prefix="/api/professores", tags=["Professores"])


@router.get("", response_model=List[schemas.ProfessorOut])
def listar_professores(db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    """2. Listar todos os professores cadastrados."""
    return db.query(models.Professor).order_by(models.Professor.nome).all()


@router.get("/{professor_id}", response_model=schemas.ProfessorOut)
def obter_professor(professor_id: int, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    return db.query(models.Professor).filter(models.Professor.id == professor_id).first()


@router.post("", response_model=schemas.ProfessorOut)
def criar_professor(professor: schemas.ProfessorCreate, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    novo = models.Professor(**professor.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo
