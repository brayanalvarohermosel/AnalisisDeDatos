import pandas as pd
import matplotlib.pyplot as plt

nombres = ["Anna", "Jordi", "Marta", "Pol", "Laia"]
notas = [7.5, 8.0, 6.0, 5.5, 9.0]

df = pd.DataFrame({
    'Nombre': nombres,
    'Nota': notas
})

plt.bar(df["Nombre"], df["Nota"], color = "blue")

plt.title('Notas de los Alumnos')
plt.xlabel('Alumno')
plt.ylabel('Nota')

plt.ylim(0, 10)
plt.show()