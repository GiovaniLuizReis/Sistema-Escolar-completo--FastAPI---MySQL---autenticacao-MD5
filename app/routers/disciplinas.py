from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..auth import login_obrigatorio
from .. import models, schemas

router = APIRouter(prefix="/api/disciplinas", tags=["Disciplinas"])


@router.get("", response_model=List[schemas.DisciplinaOut])
def listar_disciplinas(db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    disciplinas = db.query(models.Disciplina).order_by(models.Disciplina.nome).all()
    return [
        schemas.DisciplinaOut(
            id=d.id,
            nome=d.nome,
            horario=d.horario,
            professor_id=d.professor_id,
            professor_nome=d.professor.nome if d.professor else None,
        )
        for d in disciplinas
    ]


@router.post("", response_model=schemas.DisciplinaOut)
def criar_disciplina(disciplina: schemas.DisciplinaCreate, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    nova = models.Disciplina(**disciplina.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return schemas.DisciplinaOut(
        id=nova.id, nome=nova.nome, horario=nova.horario,
        professor_id=nova.professor_id, professor_nome=nova.professor.nome,
    )
