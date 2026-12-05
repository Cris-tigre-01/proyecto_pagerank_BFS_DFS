import random

def generar_grafo(cantidad_nodos, enlaces_por_nodo=4):
    if cantidad_nodos < 0:
        raise ValueError("La cantidad de nodos no puede ser negativa.")

    if enlaces_por_nodo < 0 or enlaces_por_nodo > max(0, cantidad_nodos - 1):
        raise ValueError("Cantidad de enlaces por nodo no válida.")

    # Semilla fija para generar siempre el mismo grafo y garantizar la reproducibilidad de los experimentos.
    generador = random.Random(42)

    grafo = {
        f"N{i}": []
        for i in range(cantidad_nodos)
    }

    nodos = list(grafo.keys())

    for nodo in nodos:
        # Evita que un nodo genere enlaces hacia sí mismo.
        posibles_destinos = [
            destino
            for destino in nodos
            if destino != nodo
        ]

        grafo[nodo] = generador.sample(
            posibles_destinos,
            enlaces_por_nodo
        )

    return grafo