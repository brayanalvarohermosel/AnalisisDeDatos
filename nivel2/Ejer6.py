import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
notas = np.random.randint(0, 11, 30)

plt.hist(notas, bins=11, range=(0,10), edgecolor = 'black', color='blue')
plt.title("Distribución de las notas del examen")
plt.xlabel("Nota")
plt.ylabel("Número de alumnos")
plt.xticks(range(0,11))

conteos, bin_edges = np.histogram(notas, bins=11, range=(0,10))

max_alumnos = max(conteos)
indices_max = [i for i, c in enumerate(conteos) if c == max_alumnos]

print(f"Máximo número de alumnos en un rango: {max_alumnos}")
for i in indices_max:
    print(f"Rango de nota con más alumnos: {bin_edges[i]} - {bin_edges[i+1]}")

plt.show()