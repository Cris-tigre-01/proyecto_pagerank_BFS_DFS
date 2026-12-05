from pagerank_mejorado import calcular_pagerank_mejorado

# Ejecuta una batería básica de validaciones sobre el algoritmo.
def ejecutar_prueba(nombre, grafo):
    print(f"\n===== {nombre} =====")

    resultados = calcular_pagerank_mejorado(grafo)

    print("Resultados:", resultados)

    # Verifica que el algoritmo genere un resultado para cada nodo presente en el grafo.
    assert set(resultados) == set(grafo)

    assert all(valor >= 0 for valor in resultados.values())

    # La suma de las probabilidades debe mantenerse aproximadamente igual a 1.
    if grafo:
        suma = sum(resultados.values())
        assert abs(suma - 1.0) < 0.0001

    print("PRUEBA SUPERADA")

grafo_normal = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}

grafo_sin_enlaces = {
    "A": [],
    "B": [],
    "C": []
}

grafo_un_nodo = {
    "A": ["A"]
}

grafo_desconectado = {
    "A": ["B"],
    "B": [],
    "C": ["D"],
    "D": []
}

# Casos de prueba representativos para validar distintos escenarios de funcionamiento.
ejecutar_prueba("GRAFO NORMAL", grafo_normal)
ejecutar_prueba("GRAFO SIN ENLACES", grafo_sin_enlaces)
ejecutar_prueba("UN SOLO NODO", grafo_un_nodo)
ejecutar_prueba("GRAFO DESCONECTADO", grafo_desconectado)
ejecutar_prueba("GRAFO VACÍO", {})