import time
import tracemalloc
import statistics
import gc
import io
import csv

from contextlib import redirect_stdout
from generador_grafos import generar_grafo
from pagerank import calcular_pagerank
from pagerank_mejorado import calcular_pagerank_mejorado

TAMANOS = [100, 200, 400, 800, 1600]
REPETICIONES = 5

# Ejecuta varias veces un algoritmo y obtiene su tiempo promedio para reducir variaciones producidas por el sistema operativo.
def medir_tiempo(funcion, grafo):
    tiempos = []

    for _ in range(REPETICIONES):
        inicio = time.perf_counter()
        funcion(grafo)
        fin = time.perf_counter()
        tiempos.append(fin - inicio)

    return statistics.mean(tiempos)

# Mide el consumo máximo de memoria durante la ejecución y calcula un promedio entre varias pruebas.
def medir_memoria(funcion, grafo):
    mediciones = []

    for _ in range(REPETICIONES):
        gc.collect()
        tracemalloc.start()

        funcion(grafo)

        memoria_actual, memoria_maxima = (tracemalloc.get_traced_memory())

        tracemalloc.stop()

        mediciones.append(memoria_maxima / 1024)

    return statistics.mean(mediciones)

# Oculta la salida de convergencia para que no afecte la ejecución masiva de los experimentos.
def ejecutar_mejorado(grafo):
    with redirect_stdout(io.StringIO()):
        return calcular_pagerank_mejorado(grafo)

resultados = []

# Evalúa ambos algoritmos con grafos de tamaños crecientes para analizar su comportamiento escalable.
for cantidad_nodos in TAMANOS:
    print(f"\nProcesando grafo de {cantidad_nodos} nodos...")

    grafo = generar_grafo(cantidad_nodos)

    cantidad_enlaces = sum(len(enlaces)
        for enlaces in grafo.values()
    )

    # Medir tiempos
    tiempo_original = medir_tiempo(calcular_pagerank, grafo)

    tiempo_mejorado = medir_tiempo(ejecutar_mejorado, grafo)

    # Medir memoria
    memoria_original = medir_memoria(calcular_pagerank, grafo)

    memoria_mejorada = medir_memoria(ejecutar_mejorado, grafo)

    fila = {
        "nodos": cantidad_nodos,
        "enlaces": cantidad_enlaces,
        "tiempo_original": tiempo_original,
        "tiempo_mejorado": tiempo_mejorado,
        "memoria_original_kb": memoria_original,
        "memoria_mejorada_kb": memoria_mejorada
    }

    resultados.append(fila)

    print(f"Original: {tiempo_original:.6f} segundos")
    print(f"Mejorado: {tiempo_mejorado:.6f} segundos")
    print(f"Memoria original: {memoria_original:.2f} KB")
    print(f"Memoria mejorada: {memoria_mejorada:.2f} KB")

# Exporta los resultados obtenidos para su posterior análisis.
with open(
    "resultados_experimentos.csv",
    "w",
    newline="",
    encoding="utf-8"
) as archivo:

    campos = resultados[0].keys()

    escritor = csv.DictWriter(
        archivo,
        fieldnames=campos
    )

    escritor.writeheader()
    escritor.writerows(resultados)

print("\nEXPERIMENTOS TERMINADOS")
print("Resultados guardados en resultados_experimentos.csv")