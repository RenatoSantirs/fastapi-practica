from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base


class Restaurante(Base):
    __tablename__ = "restaurantes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    direccion = Column(String, nullable=False)

    reservas = relationship("Reserva", back_populates="restaurante")


class Comensal(Base):
    __tablename__ = "comensales"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    reservas = relationship("Reserva", back_populates="comensal")


class Reserva(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(DateTime, nullable=False)
    numero_personas = Column(Integer, nullable=False)

    restaurante_id = Column(Integer, ForeignKey("restaurantes.id"), nullable=False)

    comensal_id = Column(Integer, ForeignKey("comensales.id"), nullable=False)

    restaurante = relationship("Restaurante", back_populates="reservas")

    comensal = relationship("Comensal", back_populates="reservas")
