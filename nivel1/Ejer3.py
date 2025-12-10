import pandas as pd
import matplotlib.pyplot as plt

temperaturas = [12, 13, 11, 15, 16, 14, 10]

media = sum(temperaturas) / len(temperaturas)
maximo = max(temperaturas)
minimo = min(temperaturas)

print(f'Media:   {media}')
print(f'Maximo:  {maximo}')
print(f'Minimo:  {minimo}')

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

plt.plot(dias, temperaturas, marker='o', color='blue', linewidth=2)
plt.title("Temperaturas semanales")
plt.xlabel("Día de la semana")
plt.ylabel("Temperatura (°C)")
plt.grid(True)
plt.show()