import numpy as np

horas = np.array([1, 2, 3, 4, 5, 6])
notas = np.array([50, 55, 65, 70, 80, 90])

# 1. Calcula la media de las notas.
print(np.mean(horas))
# 2. Calcula la varianza.
print(np.var(horas))
# 3. Calcula la desviación estándar.
print(np.std(horas))
# 4. Calcula la correlación entre horas y notas.
print(np.corrcoef(horas, notas))
# 5. Explica si la relación es positiva o negativa.

# region CORRELACION VARIANZA Y DESVIACION ESTANDAR
# import numpy as np

# horas_estudio = np.array([1, 2, 3, 4, 5])
# calificaciones = np.array([50, 60, 70, 80, 90])

# correlacion = np.corrcoef(horas_estudio, calificaciones)

# print(correlacion)

# print(np.var(datos_a))
# print(np.var(datos_b))

# import numpy as np

# datos_a = np.array([10, 11, 12])
# datos_b = np.array([2, 11, 20])

# print(np.std(datos_a))
# print(np.std(datos_b))
# endregion

# region MEDIA MODA Y MEDIANA
# print(np.mean(ventas))
# print(np.median(ventas))
# print(stats.mode(ventas))
# import numpy as np
# from scipy import stats

# ventas = np.array([10, 20, 20, 30, 40])
# # La media.
# print(np.mean(ventas))
# # La mediana.
# print(np.median(ventas))
# # La moda (puedes utilizar scipy.stats.mode).
# print(stats.mode(ventas))
# endregion
