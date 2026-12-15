from fastapi import FastAPI

from app.database import Base, engine
from app.routes.clientes import router as clientes_router
from app.routes.productos import router as productos_router
from app.routes.usuarios import router as usuarios_router
from app.routes.usuarios import router_protegido as usarios_protegidos

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(productos_router, prefix="/productos", tags=["Productos"])

app.include_router(clientes_router, prefix="/clientes", tags=["Clientes"])

app.include_router(usuarios_router, prefix="/usuarios", tags=["Usuarios"])

app.include_router(
    usarios_protegidos, prefix="/usuariosprotegidos", tags=["UsuariosProtegidos"]
)


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}
