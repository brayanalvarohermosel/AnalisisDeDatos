import pandas as pd
import matplotlib.pyplot as plt

categorias = ["Menjar", "Transport", "Oci", "Altres"]
gastos = [300, 70, 120, 50]

plt.pie(gastos, labels = categorias, autopct='%1.1f%%', startangle=90)
plt.title('Distribucion del gasto mensual')

plt.show()