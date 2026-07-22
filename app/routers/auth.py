from fastapi import APIRouter, Depends, Request, HTTPException, status, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import LoginRequest, UsuarioOut
from ..auth import autenticar_usuario

router = APIRouter(tags=["Autenticação"])


@router.post("/api/login", response_model=UsuarioOut)
def login_api(dados: LoginRequest, request: Request, db: Session = Depends(get_db)):
    """Login via API (JSON). Retorna os dados do usuário e cria sessão via cookie."""
    usuario = autenticar_usuario(db, dados.username, dados.password)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuário ou senha inválidos")

    request.session["usuario"] = {"id": usuario.id, "username": usuario.username, "nome": usuario.nome}
    return UsuarioOut(id=usuario.id, username=usuario.username, nome=usuario.nome)


@router.post("/api/logout")
def logout_api(request: Request):
    request.session.clear()
    return {"detail": "Logout efetuado com sucesso"}


@router.post("/login")
def login_web(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    """Login via formulário (usado pela interface web)."""
    usuario = autenticar_usuario(db, username, password)
    if not usuario:
        return RedirectResponse(url="/login?erro=1", status_code=status.HTTP_303_SEE_OTHER)

    request.session["usuario"] = {"id": usuario.id, "username": usuario.username, "nome": usuario.nome}
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/logout")
def logout_web(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)