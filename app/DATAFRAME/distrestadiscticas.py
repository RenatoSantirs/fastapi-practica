import numpy as np
import matplotlib.pyplot as plt

notas = [50, 55, 65, 70, 80, 90]

plt.hist(notas, bins=5)
plt.title("Distribución de notas")
plt.xlabel("Notas")
plt.ylabel("Frecuencia")
plt.show()
