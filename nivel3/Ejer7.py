import pandas as pd
import matplotlib.pyplot as plt

dades = {
    "Edad": [18, 19, 20, 21, 22, 23, 24, 25],
    "Altura": [160, 162, 165, 168, 170, 172, 175, 178]
}

df = pd.DataFrame(dades)

plt.scatter(df["Edad"], df["Altura"], color="green")
plt.title("Edad vs Altura de los deportistas")
plt.xlabel("Edad")
plt.ylabel("Altura (cm)")
plt.show()

correlacion = df["Edad"].corr(df["Altura"])
print(f"Coeficiente de correlación: {correlacion:.2f}")

if correlacion > 0:
    tipo = "positiva"
elif correlacion < 0:
    tipo = "negativa"
else:
    tipo = "nula"
print(f"Existe una correlación {tipo} entre la edad y la altura.")