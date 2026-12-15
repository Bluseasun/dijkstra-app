import heapq
import time
from typing import Dict

def dijkstra(graph: Dict[str, Dict[str, float]], start: str, end: str) -> dict:
    start_time = time.perf_counter()
    
    # Validar que no existan pesos negativos
    for u in graph:
        for v, w in graph[u].items():
            if w < 0:
                return {"error": "Dijkstra no admite pesos negativos (violación de optimalidad voraz)."}

    distances = {node: float('infinity') for node in graph}
    previous_nodes = {node: None for node in graph}
    distances[start] = 0
    
    pq = [(0, start)]
    visited_order = []
    relaxations = 0
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        if current_node in visited_order:
            continue
        visited_order.append(current_node)
        
        if current_node == end:
            break
            
        if current_distance > distances[current_node]:
            continue
            
        for neighbor, weight in graph.get(current_node, {}).items():
            relaxations += 1
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
                
    path = []
    current = end
    while current is not None:
        path.insert(0, current)
        current = previous_nodes[current]
        
    execution_time_ms = (time.perf_counter() - start_time) * 1000
    
    if distances.get(end, float('infinity')) == float('infinity'):
        return {"error": "No existe ruta entre los nodos seleccionados"}

    return {
        "algorithm": "Dijkstra (Min-Heap)",
        "complexity": "O((V + E) log V)",
        "path": path,
        "total_cost": distances[end],
        "visited_nodes": visited_order,
        "operations_count": relaxations,
        "execution_time_ms": round(execution_time_ms, 5)
    }

def bellman_ford(graph: Dict[str, Dict[str, float]], start: str, end: str) -> dict:
    start_time = time.perf_counter()
    nodes = list(graph.keys())
    distances = {node: float('infinity') for node in nodes}
    previous_nodes = {node: None for node in nodes}
    distances[start] = 0
    
    edges = []
    for u in graph:
        for v, w in graph[u].items():
            edges.append((u, v, w))
            
    relaxations = 0
    # Relajar todas las aristas |V| - 1 veces
    for _ in range(len(nodes) - 1):
        updated = False
        for u, v, w in edges:
            relaxations += 1
            if distances[u] != float('infinity') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w
                previous_nodes[v] = u
                updated = True
        if not updated:
            break

    # Verificar ciclos negativos
    for u, v, w in edges:
        if distances[u] != float('infinity') and distances[u] + w < distances[v]:
            return {"error": "El grafo contiene un ciclo de peso negativo."}

    path = []
    current = end
    while current is not None:
        path.insert(0, current)
        current = previous_nodes[current]

    execution_time_ms = (time.perf_counter() - start_time) * 1000

    if distances.get(end, float('infinity')) == float('infinity'):
        return {"error": "No existe ruta entre los nodos seleccionados"}

    return {
        "algorithm": "Bellman-Ford",
        "complexity": "O(V · E)",
        "path": path,
        "total_cost": distances[end],
        "operations_count": relaxations,
        "execution_time_ms": round(execution_time_ms, 5)
    }
