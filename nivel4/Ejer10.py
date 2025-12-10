import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("nivel4/ventas.csv")

print("Estadísticas generales:")
print(df.describe())

# Gráfico de barras

plt.bar(df["Producto"], df["Ventas"], color="skyblue")
plt.title("Ventas por producto")
plt.xlabel("Producto")
plt.ylabel("Ventas")

plt.show()

# Gráfico de dispersión

plt.scatter(df["Precio"], df["Ventas"], color="green")
plt.title("Precio vs Ventas")
plt.xlabel("Precio")
plt.ylabel("Ventas")

plt.show()

# Conclusiones:
# - Los productos con menor precio tienden a vender más unidades.
# - Algunos productos tienen ventas muy altas a precios intermedios, lo que indica una buena relación calidad-precio.
# - Hay productos con precio alto y ventas bajas, que podrían necesitar promoción o reconsiderar su precio.