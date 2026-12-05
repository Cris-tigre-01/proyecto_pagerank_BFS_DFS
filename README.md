# PageRank y recorridos BFS/DFS en grafos masivos

## 1. Descripción del proyecto

Proyecto individual de Análisis de Algoritmos que implementa y compara los algoritmos PageRank, BFS y DFS utilizando Python.

Se estudia su funcionamiento, complejidad temporal y espacial, rendimiento experimental y una propuesta de mejora para PageRank.

## 2. Tecnologías utilizadas

- Python 3
- Visual Studio Code
- Matplotlib
- Git y GitHub

## 3. Algoritmos implementados

### BFS
Recorrido de grafos en amplitud utilizando una cola.

### DFS
Recorrido de grafos en profundidad utilizando una pila.

### PageRank original
Implementación desde cero del algoritmo PageRank con un número fijo de iteraciones.

### PageRank mejorado
Implementación que utiliza listas de enlaces entrantes, redistribución de importancia de nodos sin enlaces salientes y criterio de convergencia.

## 4. Estructura del proyecto

```text
proyecto_pagerank_BFS_DFS/
├── grafo.py
├── pagerank.py
├── pagerank_mejorado.py
├── generador_grafos.py
├── experimentos.py
├── pruebas_pagerank.py
├── probar_iteraciones.py
├── graficas.py
├── resultados_experimentos.csv
├── grafica_tiempos.png
├── grafica_memoria.png
└── README.md
```

## 5. Instalación

Instalar Python 3 y Matplotlib:

```bash
python -m pip install matplotlib
```

## 6. Ejecución

Ejecutar las pruebas de corrección:

```bash
python pruebas_pagerank.py
```

Ejecutar los experimentos:

```bash
python experimentos.py
```

Generar las gráficas:

```bash
python graficas.py
```

Comprobar las iteraciones de convergencia:

```bash
python probar_iteraciones.py
```

Ejecutar BFS y DFS desde:

```bash
python grafo.py
```

## 7. Experimentos

Se realizaron mediciones con cinco tamaños de grafos:

- 100 nodos.
- 200 nodos.
- 400 nodos.
- 800 nodos.
- 1600 nodos.

Cada medición se repitió cinco veces y se calculó el promedio.

Se registraron tiempos de ejecución y memoria auxiliar para las dos implementaciones de PageRank.

Los resultados se almacenaron en un archivo CSV y se generaron gráficas comparativas.

Los tiempos obtenidos dependen del hardware y del entorno de ejecución.

## 8. Resultados generados

- resultados_experimentos.csv
- grafica_tiempos.png
- grafica_memoria.png

## 9. Pruebas

Se realizaron pruebas con:

- Grafo normal.
- Grafo sin enlaces.
- Grafo de un solo nodo.
- Grafo desconectado.
- Grafo vacío.

Todas las pruebas ejecutadas finalizaron correctamente.

## 10. Autoría

Proyecto académico individual.

Asignatura: Análisis de Algoritmos.
Carrera: Ingeniería en Sistemas Computacionales.
