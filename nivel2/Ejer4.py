import pandas as pd
import matplotlib.pyplot as plt

productos = ["Cafè", "Té", "Sandvitx", "Galeta", "Suc"]
ventas = [120, 85, 45, 60, 95]

df = pd.DataFrame({
    'Productos': productos,
    'Ventas': ventas
})

filtro = df[df["Ventas"] > 80]

print("Productos con más de 80 unidades vendidas:")
print(filtro)

plt.bar(filtro['Productos'], filtro['Ventas'], color = 'blue')
plt.title('Nº de Ventas superiores a 80')
plt.xlabel('Productos')
plt.ylabel('Ventas')

plt.show()