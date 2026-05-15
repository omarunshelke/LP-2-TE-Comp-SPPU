# Dijkstra Algorithm

INF = 9999

graph = {
    'A': {'B': 6, 'D': 1},
    'B': {'A': 6, 'C': 5, 'D': 2, 'E': 2},
    'C': {'B': 5, 'E': 5},
    'D': {'A': 1, 'B': 2, 'E': 1},
    'E': {'B': 2, 'C': 5, 'D': 1}
}


def dijkstra(start):

    distances = {}

    for node in graph:
        distances[node] = INF

    distances[start] = 0

    visited = set()

    while len(visited) < len(graph):

        min_node = None

        for node in graph:

            if node not in visited:

                if min_node is None or distances[node] < distances[min_node]:
                    min_node = node

        visited.add(min_node)

        for neighbor, weight in graph[min_node].items():

            new_distance = distances[min_node] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    print("Shortest Distances:")

    for node in distances:
        print(node, "=", distances[node])


dijkstra('A')