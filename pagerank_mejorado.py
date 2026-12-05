grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

def calcular_pagerank_mejorado(grafo, d = 0.85, tolerancia = 0.000001, max_iteraciones = 1000, devolver_iteraciones = False, mostrar_mensaje = False):
    if not grafo:
        return {}
    
    cantidad_nodos = len(grafo)

    # Precalcula los enlaces entrantes para evitar recorrer todo el grafo en cada actualización de PageRank.
    entrantes = {
        nodo: []
        for nodo in grafo
    }

    for origen in grafo:
        for destino in grafo[origen]:
            entrantes[destino].append(origen)

    # Inicializa todos los nodos con la misma importancia.
    rango = {
        nodo: 1 / cantidad_nodos
        for nodo in grafo
    }

    for iteracion in range(max_iteraciones):

        # Acumula la importancia de los nodos sin enlaces salientes para redistribuirla entre todo el grafo.
        importancia_perdida = sum(
            rango[nodo]
            for nodo in grafo
            if len(grafo[nodo]) == 0
        )

        nuevo_rango = {}

        for nodo in grafo:

            suma = sum(
                rango[origen] / len(grafo[origen])
                for origen in entrantes[nodo]
                if len(grafo[origen]) > 0
            )

            nuevo_rango[nodo] = (
                (1 - d) / cantidad_nodos
                + d * (
                    suma
                    + importancia_perdida / cantidad_nodos
                )
            )

        # Calcula la variación total entre iteraciones para determinar si el algoritmo ha convergido.
        diferencia = sum(
            abs(nuevo_rango[nodo] - rango[nodo])
            for nodo in grafo
        )

        rango = nuevo_rango

        if diferencia < tolerancia:
            if mostrar_mensaje:
                print(f"Convergencia en la iteración {iteracion + 1}")
            break

    if devolver_iteraciones:
        return rango, iteracion + 1
    
    return rango

if __name__ == "__main__":
    resultados = calcular_pagerank_mejorado(grafo)

    print("\n===== PAGERANK MEJORADO =====")

    # Muestra los nodos ordenados de mayor a menor importancia.
    for nodo, puntuacion in sorted(
        resultados.items(),
        key = lambda elemento: elemento[1],
        reverse = True
    ):
        print(f"{nodo}: {puntuacion:.6f}")