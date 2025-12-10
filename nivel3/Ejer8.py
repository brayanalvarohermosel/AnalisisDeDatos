import pandas as pd
import matplotlib.pyplot as plt

years = [2020, 2021, 2022, 2023]
ventas = [40000, 42000, 39500, 45000]

df = pd.DataFrame({
    'Años': years,
    'Ventas': ventas
})

df['Crecimiento'] = df['Ventas'].diff()

print(df)

plt.plot(df["Años"], df["Ventas"], marker='o', color='blue', linewidth=2)
plt.title("Evolución de ventas anuales")
plt.xlabel("Año")
plt.ylabel("Ventas")

plt.show()