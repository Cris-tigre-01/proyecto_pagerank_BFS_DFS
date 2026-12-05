from generador_grafos import generar_grafo
from pagerank_mejorado import calcular_pagerank_mejorado

# Evalúa la cantidad de iteraciones necesarias para alcanzar la convergencia en grafos de distintos tamaños.
for cantidad in [100, 200, 400, 800, 1600]:
    grafo = generar_grafo(cantidad)
    resultados, iteraciones = calcular_pagerank_mejorado(grafo, devolver_iteraciones=True)
    print(f"Nodos: {cantidad} | " f"Iteraciones: {iteraciones}")