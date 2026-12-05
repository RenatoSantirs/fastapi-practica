from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models_cliente import Cliente, Pedido
from app.schemas import ClienteCreate, PedidoCreate

router = APIRouter()


@router.post("/")
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    nuevo_cliente = Cliente(nombre=cliente.nombre)

    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)

    return nuevo_cliente


@router.post("/{cliente_id}/pedidos")
def crear_pedido(cliente_id: int, pedido: PedidoCreate, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()

    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    nuevo_pedido = Pedido(producto=pedido.producto, cliente_id=cliente.id)

    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)

    return nuevo_pedido


@router.get("/{cliente_id}/pedidos")
def obt_pedido_clie(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    return cliente.pedidos


@router.get("/pedidos/{pedido_id}")
def obtener_pedido(pedido_id: int, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()

    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    return {
        "id": pedido.id,
        "producto": pedido.producto,
        "cliente": pedido.cliente.nombre,
    }
