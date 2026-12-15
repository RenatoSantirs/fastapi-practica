from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Usuario
from app.schemas_usuario import UsuarioCreate, UsuarioLogin, UsuarioResponse
from app.security import (
    create_access_token,
    hash_password,
    verify_password,
)

router = APIRouter()


@router.post("/registro", response_model=UsuarioResponse)
def registrar_usuario(user: UsuarioCreate, db: Session = Depends(get_db)):  # noqa: B008
    usercrear = db.query(Usuario).filter(Usuario.email == user.email).first()

    if usercrear:
        raise HTTPException(status_code=400, detail="El email ya está registrado")

    passwordencrp = hash_password(user.password)

    nuevousuario = Usuario(email=user.email, hashed_password=passwordencrp)

    db.add(nuevousuario)
    db.commit()
    db.refresh(nuevousuario)

    return nuevousuario


@router.post("/login")
def iniciarsesion(user: UsuarioLogin, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.email == user.email).first()

    if not usuario or not verify_password(user.password, usuario.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    token = create_access_token({"sub": user.email})

    return {"access_token": token, "token_type": "bearer"}


# bearer = HTTPBearer()


# @router.get("/perfil")
# def validarJWT(token: HTTPAuthorizationCredentials = Depends(bearer)):
#     payload = verify_token(token.credentials)

#     if not payload:
#         raise HTTPException(status_code=401, detail="Token invalido")

#     return payload.get("sub")


# @router.get("/perfil")
# def validarJWT(user=Depends(get_current_user)):
#     return user


@router.get("/usuarios/sesion")
def obtenerusuario(user=Depends(get_current_user)):  # noqa: B008
    return user


# PRIVADO
router_protegido = APIRouter(dependencies=[Depends(get_current_user)])


@router_protegido.get("/privado")
def MensajeProte():
    return {"mensaje": "Acceso autorizado"}


# ----------------


@router.get("/perfil")
def perfil(usuario: Usuario = Depends(get_current_user)):
    return {"id": usuario.id, "email": usuario.email}
