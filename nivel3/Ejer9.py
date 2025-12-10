import pandas as pd
import matplotlib.pyplot as plt

dades = {
    "Dias": ["Dl","Dl","Dt","Dt","Dc","Dc","Dj","Dj"],
    "Visitas": [120, 150, 130, 160, 140, 170, 110, 180]
}

df = pd.DataFrame(dades)

media = df.groupby('Dias')['Visitas'].mean().reset_index()
print("Media de visitas por día:")

print(media)

plt.bar(media["Dias"], media["Visitas"], color="skyblue")
plt.title("Media de visitas por día")
plt.xlabel("Días")
plt.ylabel("Visitas promedio")
plt.ylim(0, max(media["Visitas"])+20)

plt.show()