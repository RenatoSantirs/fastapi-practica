from sqlalchemy import Column, Integer, String
from app.database import Base
from pydantic import ConfigDict, BaseModel


class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    stock = Column(Integer, nullable=False)
    categoria = Column(String, nullable=True)
    descripcion = Column(String, nullable=True)
    precio = Column(Integer, nullable=True)


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
