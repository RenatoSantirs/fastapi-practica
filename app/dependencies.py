from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.database import get_db
from app.models import Usuario
from app.security import verify_token

bearer = HTTPBearer()


def get_current_user(
    db: Session = Depends(get_db), token: HTTPAuthorizationCredentials = Depends(bearer)
):
    payload = verify_token(token.credentials)
    if not payload:
        raise HTTPException(status_code=401, detail="Token no valido")
    email_token = payload.get("sub")
    usuario = db.query(Usuario).filter(Usuario.email == email_token).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="User not exist")
    return usuario
