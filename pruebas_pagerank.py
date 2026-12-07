from grafo import busqueda_amplitud, busqueda_profundidad
from pagerank import calcular_pagerank
from pagerank_mejorado import calcular_pagerank_mejorado
from math import isfinite

# Verifica el comportamiento de BFS y DFS en grafos normales, con ciclos y con componentes desconectados.
def probar_recorridos():
    print("\n===== PRUEBAS BFS Y DFS =====")

    grafo_normal = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": [],
        "F": []
    }

    bfs = busqueda_amplitud(grafo_normal, "A")
    dfs = busqueda_profundidad(grafo_normal, "A")

    assert bfs == ["A", "B", "C", "D", "E", "F"]
    assert dfs == ["A", "B", "D", "E", "C", "F"]

    print("BFS normal: PRUEBA SUPERADA")
    print("DFS normal: PRUEBA SUPERADA")

    # Comprueba que los ciclos no provoquen visitas repetidas.
    grafo_ciclo = {
        "A": ["B"],
        "B": ["C"],
        "C": ["A"]
    }

    bfs = busqueda_amplitud(grafo_ciclo, "A")
    dfs = busqueda_profundidad(grafo_ciclo, "A")

    assert len(bfs) == 3
    assert len(set(bfs)) == 3
    assert len(dfs) == 3
    assert len(set(dfs)) == 3

    print("BFS con ciclo: PRUEBA SUPERADA")
    print("DFS con ciclo: PRUEBA SUPERADA")

    # Comprueba que solo se recorran los nodos alcanzables desde el nodo inicial.
    grafo_desconectado = {
        "A": ["B"],
        "B": [],
        "C": ["D"],
        "D": []
    }

    assert busqueda_amplitud(grafo_desconectado, "A") == ["A", "B"]
    assert busqueda_profundidad(grafo_desconectado, "A") == ["A", "B"]

    print("BFS y DFS en grafo desconectado: PRUEBA SUPERADA")

# Verifica que la implementación original de PageRank genere resultados válidos para distintos tipos de grafos.
def probar_pagerank_original():
    print("\n===== PRUEBAS PAGERANK ORIGINAL =====")

    casos = {
        "GRAFO NORMAL": {
            "A": ["B", "C"],
            "B": ["D", "E"],
            "C": ["F"],
            "D": [],
            "E": [],
            "F": []
        },
        "GRAFO SIN ENLACES": {
            "A": [],
            "B": [],
            "C": []
        },
        "UN SOLO NODO": {
            "A": ["A"]
        },
        "GRAFO DESCONECTADO": {
            "A": ["B"],
            "B": [],
            "C": ["D"],
            "D": []
        },
        "GRAFO VACÍO": {}
    }

    for nombre, grafo in casos.items():
        resultados = calcular_pagerank(grafo)

        # Verifica que se genere un valor de PageRank para cada nodo del grafo.
        assert set(resultados) == set(grafo)
        # Comprueba que los valores obtenidos sean finitos y no negativos.
        assert all(
            isfinite(valor) and valor >= 0
            for valor in resultados.values()
        )

        print(nombre + ": PRUEBA SUPERADA")

# Verifica que la versión mejorada de PageRank produzca valores válidos y correctamente normalizados.
def probar_pagerank_mejorado():
    print("\n===== PRUEBAS PAGERANK MEJORADO =====")

    casos = {
        "GRAFO NORMAL": {
            "A": ["B", "C"],
            "B": ["D", "E"],
            "C": ["F"],
            "D": [],
            "E": [],
            "F": []
        },
        "GRAFO SIN ENLACES": {
            "A": [],
            "B": [],
            "C": []
        },
        "UN SOLO NODO": {
            "A": ["A"]
        },
        "GRAFO DESCONECTADO": {
            "A": ["B"],
            "B": [],
            "C": ["D"],
            "D": []
        },
        "GRAFO VACÍO": {}
    }

    for nombre, grafo in casos.items():
        resultados = calcular_pagerank_mejorado(grafo)

        assert set(resultados) == set(grafo)
        # Comprueba que todos los valores sean válidos.
        assert all(
            isfinite(valor) and valor >= 0
            for valor in resultados.values()
        )

        # En una distribución PageRank válida, la suma de los valores debe ser aproximadamente 1.
        if grafo:
            assert abs(sum(resultados.values()) - 1.0) < 0.0001

        print(nombre + ": PRUEBA SUPERADA")


if __name__ == "__main__":
    probar_recorridos()
    probar_pagerank_original()
    probar_pagerank_mejorado()

    print("\n===== TODAS LAS PRUEBAS FINALIZADAS =====")