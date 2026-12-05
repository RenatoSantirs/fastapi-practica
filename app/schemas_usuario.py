from pydantic import BaseModel


class UsuarioCreate(BaseModel):
    email: str
    password: str


class UsuarioResponse(BaseModel):
    id: int
    email: str


class UsuarioLogin(BaseModel):
    email: str
    password: str
