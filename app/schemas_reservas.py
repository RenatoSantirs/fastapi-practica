from pydantic import BaseModel, ConfigDict
from datetime import datetime


class RestauranteCreate(BaseModel):
    nombre: str
    direccion: str


class RestauranteResponse(BaseModel):
    id: int
    nombre: str
    direccion: str

    model_config = ConfigDict(from_attributes=True)


class ComensalCreate(BaseModel):
    nombre: str
    email: str


class ComensalResponse(BaseModel):
    id: int
    nombre: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class ReservaCreate(BaseModel):
    fecha: datetime
    numero_personas: int
    restaurante_id: int
    comensal_id: int


class ReservaResponse(BaseModel):
    id: int
    fecha: datetime
    numero_personas: int
    restaurante_id: int
    comensal_id: int

    model_config = ConfigDict(from_attributes=True)


class RestauranteMiniResponse(BaseModel):
    id: int
    nombre: str

    model_config = ConfigDict(from_attributes=True)


class ReservaConRestauranteResponse(BaseModel):
    id: int
    fecha: datetime
    numero_personas: int
    restaurante: RestauranteMiniResponse

    model_config = ConfigDict(from_attributes=True)


class ComensalMiniResponse(BaseModel):
    id: int
    nombre: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class ReservaCompletResponse(BaseModel):
    id: int
    fecha: datetime
    numero_personas: int

    restaurante: RestauranteMiniResponse
    comensal: ComensalMiniResponse

    model_config = ConfigDict(from_attributes=True)
