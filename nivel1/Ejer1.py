import pandas as pd

nombres = ["Anna", "Jordi", "Marta", "Pol", "Laia"]
notas = [7.5, 8.0, 6.0, 5.5, 9.0]

df = pd.DataFrame({
    'Nombre': nombres,
    'Nota': notas
})

print("Las 3 primeras filas:")
print(df.head(3))

nota_maxima = df["Nota"].max()
nota_minima = df["Nota"].min()
print(f"\nNota máxima: {nota_maxima}")
print(f"Nota mínima: {nota_minima}")