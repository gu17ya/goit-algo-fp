import heapq

def dijkstra(graph, start):
    # Ініціалізація відстаней
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    
    # Купа з початковою вершиною
    heap = [(0, start)]
    
    visited = set()  # щоб не обробляти вершини двічі

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        if current_vertex in visited:
            continue
        visited.add(current_vertex)

        # Переглядаємо сусідів
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances


# Тестовий граф
graph = {
    'A': {'B': 7, 'C': 9, 'F': 14},
    'B': {'A': 7, 'C': 10, 'D': 15},
    'C': {'A': 9, 'B': 10, 'D': 11, 'F': 2},
    'D': {'B': 15, 'C': 11, 'E': 6},
    'E': {'D': 6, 'F': 9, 'G': 7},
    'F': {'A': 14, 'C': 2, 'E': 9},
    'G': {'E': 7, 'H': 5, 'I': 11},
    'H': {'G': 5, 'I': 6, 'J': 4},
    'I': {'G': 11, 'H': 6, 'J': 10, 'K': 7},
    'J': {'H': 4, 'I': 10, 'K': 6, 'L': 12},
    'K': {'I': 7, 'J': 6, 'L': 8},
    'L': {'J': 12, 'K': 8}
}

print(dijkstra(graph, 'A'))
