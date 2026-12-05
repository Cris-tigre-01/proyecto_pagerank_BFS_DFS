import csv
import matplotlib.pyplot as plt

# Carga los resultados obtenidos durante los experimentos.
with open(
    "resultados_experimentos.csv",
    "r",
    encoding="utf-8"
) as archivo:
    datos = list(csv.DictReader(archivo))

nodos = [int(fila["nodos"]) for fila in datos]
enlaces = [int(fila["enlaces"]) for fila in datos]

tiempo_original = [
    float(fila["tiempo_original"])
    for fila in datos
]

tiempo_mejorado = [
    float(fila["tiempo_mejorado"])
    for fila in datos
]

memoria_original = [
    float(fila["memoria_original_kb"])
    for fila in datos
]

memoria_mejorada = [
    float(fila["memoria_mejorada_kb"])
    for fila in datos
]

# Genera curvas teóricas normalizadas para contrastar el comportamiento experimental con la complejidad esperada.
# Original: O(V² + VE)
# Mejorado: O(I(V + E)), suponiendo I constante
curva_original = [
    tiempo_original[0] *
    ((v**2 + v*e) / (nodos[0]**2 + nodos[0]*enlaces[0]))
    for v, e in zip(nodos, enlaces)
]

curva_mejorada = [
    tiempo_mejorado[0] *
    ((v + e) / (nodos[0] + enlaces[0]))
    for v, e in zip(nodos, enlaces)
]

# Compara los tiempos medidos con las tendencias teóricas para verificar si el crecimiento observado coincide con el análisis de complejidad.
plt.figure(figsize=(10, 6))

plt.plot(nodos, tiempo_original, marker="o", label="PageRank original (medido)")

plt.plot(nodos, tiempo_mejorado, marker="o", label="PageRank mejorado (medido)")

plt.plot(nodos, curva_original, linestyle="--", label="Tendencia teórica original")

plt.plot(nodos, curva_mejorada, linestyle="--", label="Tendencia teórica mejorada")

# Facilita la visualización cuando existen diferencias de varias magnitudes entre los tiempos medidos.
plt.yscale("log")
plt.xlabel("Cantidad de nodos")
plt.ylabel("Tiempo de ejecución (segundos)")
plt.title("Comparación de rendimiento de PageRank")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica_tiempos.png", dpi=300)
plt.show()

# Analiza cómo crece el consumo de memoria a medida que aumenta el tamaño del grafo.
plt.figure(figsize=(10, 6))

plt.plot(nodos, memoria_original, marker="o", label="PageRank original")

plt.plot(nodos, memoria_mejorada, marker="o", label="PageRank mejorado")

plt.xlabel("Cantidad de nodos")
plt.ylabel("Memoria máxima auxiliar (KB)")
plt.title("Comparación de memoria de PageRank")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica_memoria.png", dpi=300)
plt.show()

print("GRÁFICAS GENERADAS CORRECTAMENTE")