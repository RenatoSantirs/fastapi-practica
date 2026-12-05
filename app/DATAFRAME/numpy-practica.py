# import numpy as np

# lista = [10, 20, 30, 40]

# array = np.array([10, 20, 30, 40])

# print(lista * 2)
# print(array * 2)

# import numpy as np

# datos = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# print(datos.ndim)   # Dimensiones
# print(datos.shape)  # Forma
# print(datos.size)   # Cantidad de elementos
# print(datos.dtype)  # Tipo de datos

# import numpy as np

# datos = np.array([5, 10, 15, 20, 25])

# datos2 = np.array([[1, 2, 3], [4, 5, 6]])
# print(datos * 3)
# print(datos2.ndim)
# print(datos2.shape)
# print(datos2.size)
# import numpy as np

# ventas = np.array([120, 150, 90, 200, 180, 110])
# # Multiplica todas las ventas por 2.
# print(ventas * 2)
# # Muestra la tercera venta.
# print(ventas[2])
# # Selecciona las primeras tres ventas.
# print(ventas[:3])
# # Calcula el promedio.
# print(np.mean(ventas))
# # Encuentra la venta más alta y la más baja.
# print(np.max(ventas))
# # Calcula la suma total.
# print(np.sum(ventas))

# ----------------
# RESHAPE 2 FILAS 3 COLUMAS 2,3
# -----------------
# import numpy as np

# datos = np.array([1, 2, 3, 4, 5, 6])

# matriz = datos.reshape(2, 3)

# print(matriz)

# ---------
# AXIS - SUMA DE FILAS 1D,COLUMNAS 2D Y BLOQUES 3D
# ---------
# import numpy as np

# datos = np.array([
#     [10, 20, 30],
#     [40, 50, 60]])

# print(np.sum(datos, axis=0))
# print(np.sum(datos, axis=1))

# -------------
# Broadcasting CICLOS ACCIONES REPETITIVAS
# -------------

# import numpy as np

# datos = np.array([[10, 20, 30], [40, 50, 60]])

# incremento_col = np.array([1, 2, 3])  # Forma: (3,)
# incremento_fila = np.array([[1],
#                             [2],
#                             [3]])  # Forma: (3, 1)
# incremento_bloque = np.array([[[1]],
#                               [[2]]])  # Forma: (2, 1, 1) - (para 2 bloques)
# print(datos + incremento)
import numpy as np

datos = np.array([10, 20, 30, 40, 50, 60])

# 1. Convierte datos en una matriz de 2 filas y 3 columnas.
matriz = datos.reshape(2, 3)
print(matriz)
# 2. Calcula la suma de cada columna usando axis.
print(np.sum(matriz, axis=0))
# 3. Calcula el promedio de cada fila usando axis.
print(np.sum(matriz, axis=1))
# 4. Suma [1, 2, 3] a toda la matriz usando broadcasting.
sumad = np.array([1, 2, 3])
print(matriz + sumad)
# 5. Muestra la nueva matriz.
print(matriz)
