from collections import deque

# Grafo dirigido representado mediante listas de adyacencia.
grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

# Recorre el grafo por niveles utilizando una cola (BFS).
def busqueda_amplitud(grafo, inicio):
    cola = deque([inicio])
    visitados = {inicio}
    recorrido = []

    while cola:
        nodo = cola.popleft()
        recorrido.append(nodo)

        for vecino in grafo[nodo]:
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)

    return recorrido

# Recorre el grafo siguiendo la rama más profunda disponible antes de retroceder (DFS).
def busqueda_profundidad(grafo, inicio):
    pila = [inicio]
    visitados = {inicio}
    recorrido = []

    while pila:
        nodo = pila.pop()
        recorrido.append(nodo)

        # Mantiene el orden visual esperado del recorrido al utilizar una estructura de pila.
        for vecino in reversed(grafo[nodo]):
            if vecino not in visitados:
                visitados.add(vecino)
                pila.append(vecino)

    return recorrido

if __name__ == "__main__":
    print("===== REPRESENTACION DEL GRAFO =====")

    for nodo, conexiones in grafo.items():
        print(f"{nodo} -> {conexiones}")

    cantidad_vertices = len(grafo)

    cantidad_aristas = sum(
        len(conexiones)
        for conexiones in grafo.values()
    )

    print("\n===== INFORMACION DEL GRAFO =====")
    print("Vertices:", cantidad_vertices)
    print("Aristas:", cantidad_aristas)

    # Ejecutar BFS desde A
    resultado_bfs = busqueda_amplitud(grafo, "A")

    print("\n===== RECORRIDO BFS =====")
    print(" -> ".join(resultado_bfs))

    # Ejecutar DFS desde A
    resultado_dfs = busqueda_profundidad(grafo, "A")

    print("\n===== RECORRIDO DFS =====")
    print(" -> ".join(resultado_dfs))