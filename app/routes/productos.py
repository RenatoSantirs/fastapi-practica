from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Producto
from app.schemas import ProductoResponse, ProductoCreate, ProductoUpdate, ProductoPatch

router = APIRouter()


# class Product(BaseModel):
#     nombre: str
#     stock: int


# @router.post("/db", status_code=201)
# def crear_db(produc: Product, db: Session = Depends(get_db)):
#     nuevo_producto = Producto(nombre=produc.nombre)

#     db.add(nuevo_producto)
#     db.commit()
#     db.refresh(nuevo_producto)

#     return nuevo_producto


# @router.put("/db/{id_prod}")
# def actualizar_prod(id_prod: int, prod: Product, db: Session = Depends(get_db)):
#     producto = db.query(Producto).filter(Producto.id == id_prod).first()

#     if producto is None:
#         raise HTTPException(status_code=404, detail="Producto no encontrado")

#     producto.nombre = prod.nombre

#     db.commit()
#     db.refresh(producto)

#     return producto


@router.get("/db")
def listar_db(db: Session = Depends(get_db)):
    return db.query(Producto).all()


@router.get("/db/{producto_id}")
def obtener_producto_db(producto_id: int, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == producto_id).first()

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto


@router.delete("/db/{id_prod}")
def elimi_prod(id_prod: int, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id_prod).first()

    if producto is None:
        raise HTTPException(status_code=404, detail="No se encontro ID")

    db.delete(producto)
    db.commit()

    return {"message": "Producto Eliminado"}


# @router.post("/db", status_code=201)
# def guardar_con_stock(prod: Producto, db: Session = Depends(get_db)):
#     prod = Producto(nombre=prod.nombre, stock=prod.stock)

#     db.add(prod)
#     db.commit()
#     db.refresh(prod)

#     return prod


from app.schemas import ProductoResponse


# producto responde lo que en schema se dicta que mostrar
@router.get("/db", response_model=list[ProductoResponse])
def listar_prod(db: Session = Depends(get_db)):
    return db.query(Producto).all()


@router.get("/db/{id_prod}", response_model=ProductoResponse)
def buscar_prod(id_prod: int, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id_prod).first()

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto


@router.post("/db", response_model=ProductoResponse, status_code=201)
def guardar_con_stock(prod: ProductoCreate, db: Session = Depends(get_db)):
    nuevo_producto = Producto(nombre=prod.nombre, stock=prod.stock)

    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)

    return nuevo_producto


@router.put("/db/{id_pr}", response_model=ProductoResponse)
def actual_prod_stock(id_pr: int, prod: ProductoUpdate, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id_pr).first()

    if producto is None:
        raise HTTPException(status_code=404, detail="no en db")

    producto.nombre = prod.nombre
    producto.stock = prod.stock

    db.commit()
    db.refresh(producto)
    return producto


@router.patch("/id/{id_pr}", response_model=ProductoResponse)
def edit_patch(id_pr: int, prodc: ProductoPatch, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id_pr).first()
    if producto is None:
        raise HTTPException(status_code=404, detail="No se encuentra el ID")

    datos = prodc.model_dump(exclude_unset=True)

    for campo, valor in datos.items():
        setattr(producto, campo, valor)

    db.commit()
    db.refresh(producto)
    return producto
