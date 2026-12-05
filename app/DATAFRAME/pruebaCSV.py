import pandas as pd


# Lea el archivo CSV.
df = pd.read_csv("ventas.csv")
# Muestre las primeras filas.
print(df.head(3))
# Filtre los productos con precio superior a 100.
print(df[df["precio"] > 100])
# Calcule el precio promedio.
print(df["precio"].mean())
# Agrupe por categoría y calcule el promedio de precios.
print(df.groupby("categoria")["precio"].mean())
# Ordene los productos por stock de mayor a menor.
print(df.sort_values(by="stock", ascending=False))
# Exporte el DataFrame a ventas_procesadas.csv.
df.to_csv("ventas_procesadas.csv", index=False)

# exportar un DataFrame
# df.to_csv("ventas_limpias.csv", index=False)
# print("1========")
# # Contar registros
# print(df.count())
# print("2========")
# # Contar valores únicos
# print(df["producto"].nunique())
# print("3========")
# # Obtener valores únicos
# print(df["producto"].unique())
# print("4========")
# # Agrupar y calcular promedio
# print(df.groupby("producto")["precio"].mean())

# %%
