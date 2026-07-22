"""
Sistema Web da Escola — FastAPI

- API JSON:        prefixo /api/...
- Páginas Web:      /, /login, /alunos, /professores, /relatorios/disciplinas, /relatorios/alunos
- Autenticação:     sessão via cookie assinado (Starlette SessionMiddleware) + senha em MD5
"""
import os
from fastapi import FastAPI, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy.orm import Session, joinedload

from .database import get_db, engine, Base
from .auth import get_usuario_logado
from . import models
from .routers import alunos, professores, disciplinas, relatorios, auth as auth_router

# Cria as tabelas automaticamente caso ainda não existam (opcional; o ideal é usar sql/schema.sql)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Escolar", description="API + Web da Escola", version="1.0.0")

# Chave de assinatura da sessão (troque em produção via variável de ambiente)
app.add_middleware(SessionMiddleware, secret_key=os.getenv("SECRET_KEY", "chave-secreta-troque-em-producao"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# ---------------------- Routers da API ----------------------
app.include_router(auth_router.router)
app.include_router(alunos.router)
app.include_router(professores.router)
app.include_router(disciplinas.router)
app.include_router(relatorios.router)


# ==========================================================
#                       PÁGINAS WEB
# ==========================================================
def _exige_login_web(request: Request):
    """Para páginas HTML: se não estiver logado, redireciona para /login."""
    usuario = get_usuario_logado(request)
    return usuario


@app.get("/login")
def pagina_login(request: Request, erro: int = 0):
    if get_usuario_logado(request):
        return RedirectResponse(url="/")
    return templates.TemplateResponse("login.html", {"request": request, "erro": erro})


@app.get("/")
def pagina_inicial(request: Request):
    usuario = _exige_login_web(request)
    if not usuario:
        return RedirectResponse(url="/login")
    return templates.TemplateResponse("index.html", {"request": request, "usuario": usuario})


@app.get("/alunos")
def pagina_alunos(request: Request, db: Session = Depends(get_db)):
    usuario = _exige_login_web(request)
    if not usuario:
        return RedirectResponse(url="/login")
    alunos_lista = db.query(models.Aluno).order_by(models.Aluno.nome).all()
    return templates.TemplateResponse("alunos.html", {"request": request, "usuario": usuario, "alunos": alunos_lista})


@app.get("/professores")
def pagina_professores(request: Request, db: Session = Depends(get_db)):
    usuario = _exige_login_web(request)
    if not usuario:
        return RedirectResponse(url="/login")
    professores_lista = db.query(models.Professor).order_by(models.Professor.nome).all()
    return templates.TemplateResponse("professores.html", {"request": request, "usuario": usuario, "professores": professores_lista})


@app.get("/relatorios/disciplinas")
def pagina_relatorio_disciplinas(request: Request, db: Session = Depends(get_db)):
    usuario = _exige_login_web(request)
    if not usuario:
        return RedirectResponse(url="/login")
    disciplinas_lista = (
        db.query(models.Disciplina)
        .options(joinedload(models.Disciplina.professor), joinedload(models.Disciplina.matriculas).joinedload(models.Matricula.aluno))
        .order_by(models.Disciplina.nome)
        .all()
    )
    return templates.TemplateResponse(
        "relatorio_disciplinas.html",
        {"request": request, "usuario": usuario, "disciplinas": disciplinas_lista},
    )


@app.get("/relatorios/alunos")
def pagina_relatorio_alunos(request: Request, db: Session = Depends(get_db), aluno_id: int | None = None):
    usuario = _exige_login_web(request)
    if not usuario:
        return RedirectResponse(url="/login")

    alunos_lista = db.query(models.Aluno).order_by(models.Aluno.nome).all()
    aluno_selecionado = None
    if aluno_id:
        aluno_selecionado = (
            db.query(models.Aluno)
            .options(joinedload(models.Aluno.matriculas).joinedload(models.Matricula.disciplina).joinedload(models.Disciplina.professor))
            .filter(models.Aluno.id == aluno_id)
            .first()
        )
    return templates.TemplateResponse(
        "relatorio_aluno.html",
        {"request": request, "usuario": usuario, "alunos": alunos_lista, "aluno": aluno_selecionado},
    )


@app.get("/health")
def health_check():
    """Endpoint simples para checar se a API está no ar."""
    return {"status": "ok"}
