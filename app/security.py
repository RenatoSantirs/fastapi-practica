from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta, timezone

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)


SECRET_KEY = "yw6Y7Hb5U-CJV1mkdZnV1Ue391GhetL-XH7PGSuCqSo"  # secrets.token_urlsafe(32)
ALGORITHM = "HS256"


def create_access_token(data: dict) -> str:
    datos = data.copy()
    expiracion = datetime.now(timezone.utc) + timedelta(minutes=30)

    datos.update({"exp": expiracion})

    token = jwt.encode(datos, SECRET_KEY, algorithm=ALGORITHM)

    return token


def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        return None
