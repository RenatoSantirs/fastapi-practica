from pydantic import BaseModel, ConfigDict


class ClienteCreate(BaseModel):
    nombre: str


class PedidoCreate(BaseModel):
    producto: str


###------PRODUCTOS#####


class ProductoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    stock: int


class ProductoCreate(BaseModel):
    nombre: str
    stock: int


class ProductoUpdate(BaseModel):
    nombre: str
    stock: int


class ProductoPatch(BaseModel):
    nombre: str | None = None
    stock: int | None = None
