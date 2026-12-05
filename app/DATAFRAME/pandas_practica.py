import pandas as pd

datos = {
    "producto": ["Laptop", "Mouse", "Teclado", "Monitor", "Audifonos"],
    "precio": [3500, 50, 80, 600, None],
    "stock": [10, 50, None, 15, 25],
}

df = pd.DataFrame(datos)

# Filtra los productos con precio mayor a 100.
print(df[df["precio"] > 100])
# Filtra productos con stock mayor a 20.
print(df[df["stock"] > 20])
# Detecta los valores nulos.
print(df.isnull().sum())
# Reemplaza los precios nulos por el promedio de la columna.
df["precio"] = df["precio"].fillna(df["precio"].mean())
print(df["precio"])
# Elimina las filas que todavía tengan valores nulos.
df = df.dropna()
print(df.dropna())
# Ordena los productos por precio de mayor a menor.
print(df.sort_values(by="precio", ascending=False))

# # Ordenar por precio ascendente
# print(df.sort_values(by="precio"))
# print("-----")
# # Ordenar de mayor a menor
# print(df.sort_values(by="precio", ascending=False))

# AGREGAR NULOS DATOS
# df["precio"] = df["precio"].fillna(0)
# print(df)

# BORRAR DATOS NULOS
# df_limpio = df.dropna()
# print(df_limpio)

# VER CUALES SON NULL
# print(df.isnull())
# print(df.isnull().sum())
# # Precio mayor a 100 Y stock mayor a 10
# print(df[(df["precio"] > 100) & (df["stock"] > 10)])

# Productos con precio mayor a 100
# print(df[df["precio"] > 100])

# Muestra todo el DataFrame.
# print(df)
# # Muestra solamente la columna precio.
# print(df["producto"])
# # Muestra las columnas producto y stock.
# print(df[["producto", "stock"]])
# # Muestra la tercera fila usando iloc.
# print(df.iloc[2])
# # Muestra las dimensiones usando shape.
# print(df.shape)
# # Muestra las estadísticas con describe()
# print(df.describe())

# print(df.loc[0, "producto"])
# print(df.iloc[0])
# print("---------")  # Primera fila
# print(df.iloc[0, 1])  # Primera fila, segunda columna
# print(df)
# print("\nPrimeras 3 filas:")
# print(df.head(3))

# print("\nÚltimas 3 filas:")
# print(df.tail(3))

# print("\nFilas y columnas:")
# print(df.shape)

# print("\nNombres de columnas:")
# print(df.columns)

# print("\nTipos y valores no nulos:")
# df.info()

# print("\nEstadísticas numéricas:")
# print(df.describe())
# print(df["producto"])
# print(df[["producto", "precio"]])
