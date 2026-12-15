from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload, selectinload

from app.database import get_db
from app.models_reservas import Comensal, Reserva, Restaurante
from app.schemas_reservas import (
    ComensalCreate,
    ComensalResponse,
    ReservaCompletResponse,
    ReservaConRestauranteResponse,
    ReservaCreate,
    ReservaResponse,
    RestauranteCreate,
    RestauranteResponse,
)

router = APIRouter(prefix="/reservas", tags=["Reservas"])


@router.post("/", response_model=ReservaResponse, status_code=201)
def crear_reserva(datos: ReservaCreate, db: Session = Depends(get_db)):
    reserva = Reserva(**datos.model_dump())

    db.add(reserva)
    db.commit()
    db.refresh(reserva)

    return reserva


@router.post("/restaurantes", response_model=RestauranteResponse, status_code=201)
def crear_restaurante(datos: RestauranteCreate, db: Session = Depends(get_db)):
    restaurante = Restaurante(**datos.model_dump())

    db.add(restaurante)
    db.commit()
    db.refresh(restaurante)

    return restaurante


@router.post("/comensales", response_model=ComensalResponse, status_code=201)
def crear_comensal(datos: ComensalCreate, db: Session = Depends(get_db)):
    comensal = Comensal(**datos.model_dump())

    db.add(comensal)
    db.commit()
    db.refresh(comensal)

    return comensal


# LAZY LOAD CARGA PEREZOSA
@router.get("/n1")
def listar_reservas_n1(db: Session = Depends(get_db)):

    reservas = db.query(Reserva).all()

    resultado = []

    for reserva in reservas:
        resultado.append(
            {
                "id": reserva.id,
                "fecha": reserva.fecha,
                "numero_personas": reserva.numero_personas,
                "restaurante": reserva.restaurante.nombre,
            }
        )

    return resultado


# SELECTION LOAD
# @router.get("/optimizado")
# def listar_reservas_optimizado(db: Session = Depends(get_db)):

#     reservas = db.query(Reserva).options(selectinload(Reserva.restaurante)).all()

#     resultado = []

#     for reserva in reservas:
#         resultado.append(
#             {
#                 "reserva_id": reserva.id,
#                 "restaurante_id": reserva.restaurante_id,
#                 "restaurante": reserva.restaurante.nombre,
#             }
#         )

#     return resultado


# JOINED LOAD
# @router.get("/joined")
# def listar_reservas_joined(db: Session = Depends(get_db)):

#     reservas = db.query(Reserva).options(joinedload(Reserva.restaurante)).all()

#     resultado = []

#     for reserva in reservas:
#         resultado.append(
#             {
#                 "reserva_id": reserva.id,
#                 "restaurante_id": reserva.restaurante_id,
#                 "restaurante": reserva.restaurante.nombre,
#             }
#         )

#     return resultado


# joinedloadoptimzado #tambien selectinload
@router.get("/reservas", response_model=list[ReservaConRestauranteResponse])
def listar_reservas(db: Session = Depends(get_db)):

    reservas = db.query(Reserva).options(joinedload(Reserva.restaurante)).all()

    return reservas


@router.get("/completas", response_model=list[ReservaCompletResponse])
def listar_reservas_completas(db: Session = Depends(get_db)):

    reservas = (
        db.query(Reserva)
        .options(joinedload(Reserva.restaurante), joinedload(Reserva.comensal))
        .all()
    )

    return reservas


@router.get("/completas-selectin", response_model=list[ReservaCompletResponse])
def listar_reservas_completas_selectin(db: Session = Depends(get_db)):
    reservas = (
        db.query(Reserva)
        .options(joinedload(Reserva.restaurante), joinedload(Reserva.comensal))
        .all()
    )

    return reservas
