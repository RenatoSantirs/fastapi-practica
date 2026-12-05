# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel

# app = FastAPI()


# @app.get("/")
# def inicio():
#     return {"mensaje": "Mi primera API con FastAPI"}


# @app.get("/saludo")
# def saludo():
#     return {"saludo":"Hola que tal"}

# # @app.get("/productos/{id_producto}")
# # def obtener_producto(id_producto: int):
# #     return {"producto_id": id_producto}

# # @app.get("/catalogo")
# # def listar_productos(categoria: str):
# #     return {"categoria": categoria}

# # @app.get("/catalogo")
# # def listar_productos(categoria: str | None = None):
# #     return {"categoria": categoria}

# # @app.get("/productos/{id_producto}")
# # def obtener_producto(
# #     id_producto: int,
# #     descuento: float = 0
# # ):
# #     return {
# #         "producto_id": id_producto,
# #         "descuento": descuento
# #     }

# # @app.get("/productos/{id_producto}")
# # def obtener_prod(id_producto:int):
# #     return {"id_producto":id_producto}

# # @app.get("/buscar")
# # def buscar_categoria(categoria: str):
# #     return {"categoria": categoria}

# # @app.get("/filtro")
# # def filtrar(nombre:str|None=None):
# #     return {
# #         "nombre":nombre
# #     }

# # class Producto(BaseModel):
# #     nombre: str
# #     precio: float
# #     stock: int
# # @app.post("/productos")
# # def crear_producto(producto: Producto):
# #     return {
# #         "mensaje": "Producto registrado correctamente",
# #         "producto": producto
# #     }

# # class Usuario(BaseModel):
# #     nombre : str
# #     correo: str
# #     edad : int

# # @app.post("/usuarios")
# # def crearUser(usuario: Usuario):
# #     return {
# #         "mensaje": "Usuario creado exitosamente",
# #         "usuario": usuario
# #     }

# #CRUD
# # class Producto(BaseModel):
# #     nombre: str
# #     precio: float
# #     stock: int


# # productos = [
# #     {
# #         "id": 1,
# #         "nombre": "Laptop",
# #         "precio": 3500.0,
# #         "stock": 10
# #     },
# #     {
# #         "id": 2,
# #         "nombre": "Mouse",
# #         "precio": 80.0,
# #         "stock": 20
# #     }
# # ]
# # @app.get("/productos")
# # def listar_productos():
# #     return productos

# # @app.post("/productos")
# # def crear_producto(producto: Producto):
# #     nuevo_producto = {
# #         "id": len(productos) + 1,
# #         "nombre": producto.nombre,
# #         "precio": producto.precio,
# #         "stock": producto.stock
# #     }

# #     productos.append(nuevo_producto)

# #     return nuevo_producto

# # @app.get("/productos/{producto_id}")
# # def obtener_producto(producto_id: int):
# #     for producto in productos:
# #         if producto["id"] == producto_id:
# #             return producto

# #     return {"mensaje": "Producto no encontrado"}

# # @app.put("/productos/{producto_id}")
# # def actualizar_producto(producto_id: int, producto_actualizado: Producto):
# #     for producto in productos:
# #         if producto["id"] == producto_id:
# #             producto["nombre"] = producto_actualizado.nombre
# #             producto["precio"] = producto_actualizado.precio
# #             producto["stock"] = producto_actualizado.stock

# #             return producto

# #     return {"mensaje": "Producto no encontrado"}

# # @app.delete("/productos/{producto_id}")
# # def eliminar_producto(producto_id: int):
# #     for indice, producto in enumerate(productos):
# #         if producto["id"] == producto_id:
# #             productos.pop(indice)
# #             return {"mensaje": "Producto eliminado correctamente"}

# #     return {"mensaje": "Producto no encontrado"}

# # class Producto(BaseModel):
# #     nombre:str
# #     precio:float

# # productos = [
# #     {
# #         "id": 1,
# #         "nombre": "Laptop",
# #         "precio": 3500.0,
# #         "stock": 10
# #     },
# #     {
# #         "id": 2,
# #         "nombre": "Mouse",
# #         "precio": 80.0,
# #         "stock": 20
# #     }
# # ]

# # @app.get("/productos/{id_prod}")
# # def obtener_prod(id_prod:int):
# #     for producto in productos:
# #         if producto["id"]==id_prod:
# #             return producto
# #     return f"no existe {id_prod}"

# # @app.get("/productos/")
# # def listar_pr():
# #     return productos

# # @app.post("/productos/")
# # def crear_prod(producto:Producto):
# #     producto={
# #         "id":len(productos)+1,
# #         "nombre":producto.nombre,
# #         "precio":producto.precio
# #     }
# #     productos.append(producto)
# #     return producto

# # @app.put("/productos/{id_prod}")
# # def actu_prod(id_prod:int, product_n:Producto):
# #     for producto in productos:
# #         if producto["id"]==id_prod:
# #             producto["nombre"]=product_n.nombre
# #             producto["precio"]=product_n.precio
# #             return productos
# #     return f"no existe {id_prod}"

# # @app.delete("/productos/{id_prod}")
# # def elim_prod(id_prod:int):
# #     for indice,producto in enumerate(productos):
# #         if producto ["id"] == id_prod:
# #             prod_elimn = [productos.pop(indice)]
# #             return {
# #                 "mensaje": f"producto eliminado {id_prod}",
# #                 "datos_eliminados": prod_elimn
# #             }

# #     return f"no existe {id_prod}"

# class Producto(BaseModel):
#     nombre:str
#     precio:float
#     stock:int

# productos = [
#     {
#         "id": 1,
#         "nombre": "Laptop",
#         "precio": 3500.0,
#         "stock": 10
#     },
#     {
#         "id": 2,
#         "nombre": "Mouse",
#         "precio": 80.0,
#         "stock": 20
#     }
# ]

# @app.get("/productos/{producto_id}")
# def obtener_producto(producto_id: int):
#     for producto in productos:
#         if producto["id"] == producto_id:
#             return producto

#     raise HTTPException(
#         status_code=404,
#         detail="Producto no encontrado"
#     )

# @app.put("/productos/{producto_id}")
# def actualizar_producto(producto_id: int, producto_actualizado: Producto):
#     for producto in productos:
#         if producto["id"] == producto_id:
#             producto["nombre"] = producto_actualizado.nombre
#             producto["precio"] = producto_actualizado.precio
#             producto["stock"] = producto_actualizado.stock

#             return producto

#     raise HTTPException(
#         status_code=404,
#         detail="Producto no encontrado"
#     )

# @app.delete("/productos/{producto_id}")
# def eliminar_producto(producto_id: int):
#     for indice, producto in enumerate(productos):
#         if producto["id"] == producto_id:
#             producto_eliminado = productos.pop(indice)

#             return {
#                 "mensaje": "Producto eliminado correctamente",
#                 "producto": producto_eliminado
#             }

#     raise HTTPException(
#         status_code=404,
#         detail="Producto no encontrado"
#     )

# @app.post("/productos", status_code=201)
# def crear_producto(producto: Producto):
#     nuevo_producto = {
#         "id": len(productos) + 1,
#         "nombre": producto.nombre,
#         "precio": producto.precio,
#         "stock": producto.stock
#     }

#     productos.append(nuevo_producto)

#     return nuevo_producto


##-------------
##HTTPEXCEPTION
##------------

# class Product(BaseModel):
#     nombre: str


# productos = [{"id": 1, "nombre": "mouse"}]


# @router.get("/{producto_id}")
# def obtener_producto(producto_id: int):
#     for producto in productos:
#         if producto["id"] == producto_id:
#             return producto

#     raise HTTPException(status_code=404, detail=f"No está el producto {producto_id}")


# @router.post("/", status_code=201)
# def crear(produc: Product):
#     nproduc = {"id": len(productos) + 1, "nombre": produc.nombre}
#     productos.append(nproduc)
#     return {"message": "guardado"}


# @router.delete("/{idprod}")
# def eliminar(idprod: int):
#     for indice, producto in enumerate(productos):
#         if producto["id"] == idprod:
#             productos.pop(indice)
#             return {"message": "guardado"}

#     raise HTTPException(status_code=404, detail="Error eliminar")
