
import hashlib
from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session

from .database import get_db
from .models import Usuario


def md5_hash(texto: str) -> str:
    """Gera o hash MD5 (hexadecimal, 32 caracteres) de uma string."""
    return hashlib.md5(texto.encode("utf-8")).hexdigest()


def autenticar_usuario(db: Session, username: str, password: str) -> Usuario | None:
    """Verifica usuário/senha comparando o MD5 da senha informada com o do banco."""
    usuario = db.query(Usuario).filter(Usuario.username == username, Usuario.ativo == True).first()  # noqa: E712
    if not usuario:
        return None
    if usuario.senha_md5 != md5_hash(password):
        return None
    return usuario


def get_usuario_logado(request: Request) -> dict | None:
    """Lê os dados do usuário logado a partir da sessão (cookie)."""
    return request.session.get("usuario")


def login_obrigatorio(request: Request):
    """Dependency para proteger endpoints/páginas que exigem login."""
    usuario = get_usuario_logado(request)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário não autenticado. Faça login para continuar.",
        )
    return usuario
