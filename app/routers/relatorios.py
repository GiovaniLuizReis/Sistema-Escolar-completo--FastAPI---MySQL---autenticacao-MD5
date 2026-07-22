from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..auth import login_obrigatorio
from .. import models, schemas

router = APIRouter(prefix="/api/relatorios", tags=["Relatórios"])


def _monta_relatorio_disciplina(disciplina: models.Disciplina) -> schemas.RelatorioDisciplinaOut:
    alunos_notas = [
        schemas.AlunoNotasOut(
            aluno_id=m.aluno.id,
            aluno_nome=m.aluno.nome,
            nota1=float(m.nota1) if m.nota1 is not None else None,
            nota2=float(m.nota2) if m.nota2 is not None else None,
            nota3=float(m.nota3) if m.nota3 is not None else None,
            nota4=float(m.nota4) if m.nota4 is not None else None,
            media=m.media,
            situacao=m.situacao,
        )
        for m in sorted(disciplina.matriculas, key=lambda x: x.aluno.nome)
    ]
    return schemas.RelatorioDisciplinaOut(
        disciplina_id=disciplina.id,
        disciplina_nome=disciplina.nome,
        horario=disciplina.horario,
        professor_nome=disciplina.professor.nome,
        alunos=alunos_notas,
    )


@router.get("/disciplinas", response_model=List[schemas.RelatorioDisciplinaOut])
def relatorio_todas_disciplinas(db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    """
    3. Relatório (diário) de disciplinas: nome da disciplina,
    alunos matriculados e notas de cada um.
    """
    disciplinas = (
        db.query(models.Disciplina)
        .options(joinedload(models.Disciplina.professor), joinedload(models.Disciplina.matriculas).joinedload(models.Matricula.aluno))
        .order_by(models.Disciplina.nome)
        .all()
    )
    return [_monta_relatorio_disciplina(d) for d in disciplinas]


@router.get("/disciplinas/{disciplina_id}", response_model=schemas.RelatorioDisciplinaOut)
def relatorio_disciplina(disciplina_id: int, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    """Diário de uma única disciplina."""
    disciplina = (
        db.query(models.Disciplina)
        .options(joinedload(models.Disciplina.professor), joinedload(models.Disciplina.matriculas).joinedload(models.Matricula.aluno))
        .filter(models.Disciplina.id == disciplina_id)
        .first()
    )
    if not disciplina:
        raise HTTPException(status_code=404, detail="Disciplina não encontrada")
    return _monta_relatorio_disciplina(disciplina)


@router.get("/alunos/{aluno_id}", response_model=schemas.RelatorioAlunoOut)
def relatorio_aluno(aluno_id: int, db: Session = Depends(get_db), usuario=Depends(login_obrigatorio)):
    """
    4. Relatório de aluno (atestado de matrícula): nome do aluno,
    disciplinas matriculadas, notas e resultado final (média + situação).
    """
    aluno = (
        db.query(models.Aluno)
        .options(joinedload(models.Aluno.matriculas).joinedload(models.Matricula.disciplina).joinedload(models.Disciplina.professor))
        .filter(models.Aluno.id == aluno_id)
        .first()
    )
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    disciplinas_out = [
        schemas.DisciplinaAlunoOut(
            disciplina_id=m.disciplina.id,
            disciplina_nome=m.disciplina.nome,
            horario=m.disciplina.horario,
            professor_nome=m.disciplina.professor.nome,
            nota1=float(m.nota1) if m.nota1 is not None else None,
            nota2=float(m.nota2) if m.nota2 is not None else None,
            nota3=float(m.nota3) if m.nota3 is not None else None,
            nota4=float(m.nota4) if m.nota4 is not None else None,
            media=m.media,
            situacao=m.situacao,
        )
        for m in sorted(aluno.matriculas, key=lambda x: x.disciplina.nome)
    ]

    endereco = ", ".join(
        p for p in [aluno.rua, aluno.numero, aluno.bairro, aluno.cidade, aluno.estado] if p
    )

    return schemas.RelatorioAlunoOut(
        aluno_id=aluno.id,
        aluno_nome=aluno.nome,
        endereco=endereco,
        telefone=aluno.telefone,
        disciplinas=disciplinas_out,
    )
