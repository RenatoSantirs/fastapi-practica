from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import (
    Session,
    joinedload,
    relationship,
    selectinload,
    sessionmaker,
    declarative_base,
)

DATABASE_URL = "sqlite:///./prueba.db"
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}, echo=True
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 15
class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True)
    nombre = Column(String)

    reservas = relationship("Reserva", back_populates="cliente")


class Restaurante(Base):
    __tablename__ = "restaurantes"

    id = Column(Integer, primary_key=True)
    nombre = Column(String)

    reservas = relationship("Reserva", back_populates="restaurante")


class Reserva(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    restaurante_id = Column(Integer, ForeignKey("restaurantes.id"))
    personas = Column(Integer)
    estado = Column(String)

    cliente = relationship("Cliente", back_populates="reservas")
    restaurante = relationship("Restaurante", back_populates="reservas")


class ReservaResponse(BaseModel):
    cliente_id: int
    restaurante_id: int
    personas: int
    estado: str


class ClienteCreate(BaseModel):
    nombre: str


# def seed():
#     with SessionLocal() as db:
#         if not db.query(Reserva).first():
#             db.merge(Cliente(id=1, nombre="Renato"))
#             db.merge(Cliente(id=2, nombre="Carlos"))
#             db.merge(Cliente(id=3, nombre="Maria"))

#             db.merge(Restaurante(id=1, nombre="La Mar"))
#             db.merge(Restaurante(id=2, nombre="Central"))
#             db.add_all(
#                 [
#                     Reserva(
#                         cliente_id=1,
#                         restaurante_id=1,
#                         personas=4,
#                         estado="confirmada",
#                     ),
#                     Reserva(
#                         cliente_id=2,
#                         restaurante_id=1,
#                         personas=2,
#                         estado="pendiente",
#                     ),
#                     Reserva(
#                         cliente_id=1,
#                         restaurante_id=2,
#                         personas=5,
#                         estado="confirmada",
#                     ),
#                     Reserva(
#                         cliente_id=3,
#                         restaurante_id=2,
#                         personas=3,
#                         estado="cancelada",
#                     ),
#                 ]
#             )
#             db.commit()


Base.metadata.create_all(bind=engine)
# seed()


app = FastAPI()

# 30

# 1. uvicorn app.main:app --reload
# 2. app:app seria primer app el directorio y el segundo es el app del fastapi
# 3. para recargar fast api
# 4. 127.0.0.1:8000/docs

# 29
# 1. ls
# 2. dir
# 3. mkdir proyecto
# 4. cd proyecto
# 5. python3 -m venv .venv
# 6. install "requirments.py"


# 28
# 1. La funcion_b es la que tiene mas complejidad
# 2. la funcion_a tiene menos complejidad
# 3. funcion_a = O(n), funcion_b = O(n2)


# 27
# O(n2)

# 26
# 0(n)

# 25
# @app.get("/restaurantes")
# def get_restaurant(db: Session = Depends(get_db)):
#     return db.query(Restaurante).all()

# def test_get_restaurant(client):
#     response= client.get("/restaurantes")
#     assert response.status_code==200
#     assert isinstance(response.json(),list)

# 24
# def crear_edad(edad):
#     if edad < 0:
#         raise ValueError("Edad menor a 0")


# def test_crear_edad():
#     with pytest.raises(ValueError, match="Edad menor a 0"):
#         crear_edad(-1)

# 23
# def calcular_total(precio, cantidad):
#     return precio * cantidad

# carpeta test/test_calc.py
# def test_calcular_total():
#     resultado =calcular_total(20, 3)
#     assert resultado == 60

# 22
# @app.get("/reservas-comensales")
# def consultar_comensales(db: Session = Depends(get_db)):
#     reservas = db.query(Reserva).options(selectinload(Reserva.comensal)).all()
#     return reservas


# @app.get("/reservas-restaurant")
# def consultar_restaurant(db: Session = Depends(get_db)):
#     reservas = db.query(Reserva).options(joinedload(Reserva.restaurante)).all()
#     return reservas

# 21
# @app.get("/reservas-restaurant")
# def consultar_restaurant(db: Session = Depends(get_db)):
#     reservas = db.query(Reserva).options(joinedload(Reserva.restaurante)).all()
#     return reservas


# 20
# 1. Generara muchas consultas
# 2. Por el problema N+1
# 3. la 1ra consulta de reserva luego generara 50 datos de restaurante haciendo 51 consultas

# 19
# select client_id, Count(*) as cantidad_reservas
# from reservas
# group by client_id
# having Count(*) >1;

# 18
# select client_id, Count(*) as cantidad_reservas
# from reservas
# group by client_id;


# 17
# select c.nombre, r.personas
# from clientes c
# inner join reservas r on c.id = r.cliente_id

# 16
# select *
# from reservas
# where estado is "confirmada;"

# 14
# @app.delete("/restaurante/{id_restaurante}")
# def delete_restaurant(id_restaurante: int, db: Session = Depends(get_db)):
#     eliminar = db.query(Restaurante).filter(Restaurante.id == id_restaurante).first()
#     if not eliminar:
#         raise HTTPException(status_code=404, detail={"message": "No encontrado"})
#     db.delete(eliminar)
#     db.commit()

#     return {"message": f"Eliminado {eliminar}"}


# 13
# @app.patch("/reservas/{id_reserva}")
# def cancelar_reserva(id_reserva: int, db: Session = Depends(get_db)):
#     reserva = db.query(Reserva).filter(Reserva.id == id_reserva).first()
#     if not reserva:
#         raise HTTPException(status_code=404, detail={"message": "No encontrado"})
#     reserva.estado = "cancelada"
#     db.commit()
#     db.refresh(reserva)
#     return reserva


# 12
# @app.get("/reserva")
# def mostrar_estado_confir(db: Session = Depends(get_db)):
#     confirmado = db.query(Reserva).filter(Reserva.estado == "confirmada").all()
#     return confirmado


# 11
# @app.post("/cliente")
# def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
#     nuevo_cli = Cliente(**cliente.model_dump())
#     db.add(nuevo_cli)
#     db.commit()
#     db.refresh(nuevo_cli)
#     return nuevo_cli


# 10

# @app.get("/reservas")
# def get_reserva(db: Session = Depends(get_db)):
#     return reserva


# 9
# restaurantes_db = [{"id": 1, "nombre": "resta1", "capacidad": 1}]


# class RestauranteCreate(BaseModel):
#     nombre: str
#     capacidad: int = Field(gt=0)


# @app.put("/restaurant/{id}")
# def actualizar_rest(id: int, restaurant: RestauranteCreate):
#     for r in restaurantes_db:
#         if r["id"] == id:
#             r.update(restaurant.model_dump())
#             return r
#     raise HTTPException(status_code=404, detail="Restaurante no encontrado")


# @app.delete("/restaurant/{id}")
# def eliminar_rest(id: int):
#     for r in restaurantes_db:
#         if r["id"] == id:
#             restaurantes_db.remove(r)
#             return {"message": "Restaurante eliminado", "data": r}
#     raise HTTPException(status_code=404, detail="Restaurante no encontrado")


# 8
# class ReservaCreate(BaseModel):
#     cliente_id: int=Field(gt=0)
#     restaurante_id : int = Field(gt=0)
#     personas:int = Field(ge=1, le=10)

# Cuando alguien pone 0 saldra error 422 datos enviados incorrectos


# 7
# restaurantes_db = []


# class RestauranteCreate(BaseModel):
#     id:int
#     nombre: str
#     capacidad: int = Field(gt=0)


# @app.post("/create-restaurant", status_code=201)
# def create_restaurant(resturant: RestauranteCreate):
#     nuevo_r = resturant.model_dump()

#     restaurantes_db.append(nuevo_r)
#     return nuevo_r


# 6
# Restaurantes = [{"id": 1, "nombre": "La Terraza"}, {"id": 2, "nombre": "Sabor Peruano"}]

# @app.get("/restaurantes")
# def mostrar_restaurant():
#     return Restaurantes


# 5
# def dividir(a, b):
#     try:
#         resultado = a / b
#         return resultado
#     except ZeroDivisionError:
#         return "Error: el divisor no puede ser 0"
#     except TypeError:
#         raise "Error: ingresa solo números"
#     except ValueError:
#         raise "Error de division"


# print(dividir(5, "x"))

# 4
# ventas = [
#     {"producto": "Pizza", "precio": 30, "cantidad": 2},
#     {"producto": "Hamburguesa", "precio": 20, "cantidad": 3},
#     {"producto": "Pasta", "precio": 25, "cantidad": 1},
# ]


# def ingreso_total(ventas):
#     total = 0
#     for venta in ventas:
#         total += venta["precio"] * venta["cantidad"]
#     return total


# def ingreso_por_producto(ventas):
#     ingresos = {}
#     for venta in ventas:
#         producto = venta["producto"]
#         subtotal = venta["precio"] * venta["cantidad"]
#         ingresos[producto] = ingresos.get(producto, 0) + subtotal
#     return ingresos


# print(ingreso_por_producto(ventas))
# print(ingreso_total(ventas))

# 3
# clientes = [
#     {"id": 1, "nombre": "Renato"},
#     {"id": 2, "nombre": "Carlos"},
#     {"id": 3, "nombre": "Maria"},
# ]


# def buscar_cliente(clientes, nombre):
#     for cliente in clientes:
#         if cliente["nombre"] == nombre:
#             return cliente
#     return None


# print(buscar_cliente(clientes, "Carlos"))


# reservas = [
#     {"nombre": "Renato", "personas": 4, "estado": "confirmada"},
#     {"nombre": "Carlos", "personas": 2, "estado": "pendiente"},
#     {"nombre": "Maria", "personas": 5, "estado": "confirmada"},
#     {"nombre": "Pedro", "personas": 3, "estado": "cancelada"},
#     {"nombre": "Ana", "personas": 6, "estado": "confirmada"},
# ]


# 2
# def contar_reservas(reservas):
#     conteo = 0
#     for reserva in reservas:
#         if reserva["estado"] == "confirmada":
#             conteo += 1

#     return conteo


# print(contar_reservas(reservas))


# 1
# def filtrar_reservas(reservas):
#     resultado = []

#     for reserva in reservas:
#         if reserva["estado"] == "confirmada" and reserva["personas"] >= 4:
#             resultado.append(reserva)

#     return resultado
# print(filtrar_reservas(reservas))
