# Arquitectura Técnica y Contrato de API REST

Este documento describe la arquitectura interna de **GraphPath**, el flujo de ejecución de los algoritmos de caminos mínimos, el esquema de representación de grafos y el contrato HTTP/JSON del servicio.

---

## 1. Diagrama de Secuencia de Procesamiento

```mermaid
sequenceDiagram
    actor Usuario as Usuario (Web / Móvil)
    participant UI as Frontend Vis.js (index.html)
    participant API as Backend FastAPI (main.py)
    participant Algo as Motor Algorítmico (algorithms.py)

    Usuario->>UI: Define nodos/aristas y presiona "Calcular y Comparar"
    UI->>API: POST /api/solve {graph, start, end}
    API->>API: Validación de tipos con Pydantic (GraphRequest)
    
    API->>Algo: dijkstra(graph, start, end)
    alt Peso negativo detectado (w < 0)
        Algo-->>API: {"error": "Dijkstra no admite pesos negativos..."}
    else Pesos válidos (w >= 0)
        Algo->>Algo: Inicializa Min-Heap (heapq) y relaja aristas hasta destino
        Algo-->>API: {path, total_cost, operations_count, execution_time_ms}
    end

    API->>Algo: bellman_ford(graph, start, end)
    Algo->>Algo: Relaja todas las aristas |V| - 1 veces y verifica ciclos negativos
    Algo-->>API: {path, total_cost, operations_count, execution_time_ms}

    API-->>UI: 200 OK JSON {dijkstra, bellman_ford}
    UI->>UI: Resalta ruta óptima en rojo y renderiza tabla comparativa
    UI-->>Usuario: Muestra grafo actualizado y métricas de rendimiento

flowchart LR
    A["Grafo Ponderado\nG = (V, E, w)"] --> B{"¿Existe w(u,v) < 0?"}
    B -- Sí --> C["Rechazo en Dijkstra\n(Violación optimalidad voraz)"]
    B -- No --> D["Ejecución Dijkstra\nCola de Prioridad O((V+E) log V)"]
    A --> E["Ejecución Bellman-Ford\nProgramación Dinámica O(V·E)"]
    D --> F["Tabla Comparativa\nCosto, Relajaciones y Tiempo (ms)"]
    E --> F
{
  "graph": {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8, "E": 10},
    "D": {"B": 5, "C": 8, "E": 2},
    "E": {"C": 10, "D": 2}
  },
  "start": "A",
  "end": "E"
}

{
  "dijkstra": {
    "algorithm": "Dijkstra (Min-Heap)",
    "complexity": "O((V + E) log V)",
    "path": ["A", "C", "B", "D", "E"],
    "total_cost": 10.0,
    "visited_nodes": ["A", "C", "B", "D", "E"],
    "operations_count": 12,
    "execution_time_ms": 0.0241
  },
  "bellman_ford": {
    "algorithm": "Bellman-Ford",
    "complexity": "O(V · E)",
    "path": ["A", "C", "B", "D", "E"],
    "total_cost": 10.0,
    "operations_count": 40,
    "execution_time_ms": 0.0418
  }
}
