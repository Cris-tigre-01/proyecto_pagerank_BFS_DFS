grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

def calcular_pagerank(grafo, d = 0.85, iteraciones = 100):
    if not grafo:
        return {}

    cantidad_nodos = len(grafo)

    # Inicializa todos los nodos con la misma importancia.
    rango = {
        nodo: 1 / cantidad_nodos
        for nodo in grafo
    }

    for _ in range(iteraciones):
        nuevo_rango = {}

        for nodo in grafo:
            suma = 0

            # Busca en todo el grafo los nodos que apuntan al nodo actual para calcular su contribución.
            for origen in grafo:
                if nodo in grafo[origen]:
                    enlaces = len(grafo[origen])

                    if enlaces > 0:
                        suma += rango[origen] / enlaces

            nuevo_rango[nodo] = (
                (1 - d) / cantidad_nodos
                + d * suma
            )

        rango = nuevo_rango

    return rango

if __name__ == "__main__":
    resultados = calcular_pagerank(grafo)

    print("\n===== PAGERANK ORIGINAL =====")

    # Muestra los nodos ordenados de mayor a menor importancia.
    for nodo, puntuacion in sorted(
        resultados.items(),
        key = lambda elemento: elemento[1],
        reverse = True
    ):
        print(f"{nodo}: {puntuacion:.6f}")