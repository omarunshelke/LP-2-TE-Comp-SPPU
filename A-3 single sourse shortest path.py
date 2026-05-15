INF = 9999
V = 6


def min_distance(dist, visited):

    minimum = INF
    min_index = -1

    for i in range(V):

        if not visited[i] and dist[i] < minimum:
            minimum = dist[i]
            min_index = i

    return min_index


def dijkstra(graph, src):

    dist = [INF] * V
    visited = [False] * V

    dist[src] = 0

    for _ in range(V):

        u = min_distance(dist, visited)

        visited[u] = True

        for v in range(V):

            if (graph[u][v] > 0 and
                not visited[v] and
                dist[v] > dist[u] + graph[u][v]):

                dist[v] = dist[u] + graph[u][v]

    print("Vertex\tDistance")

    for i in range(V):
        print(i, "\t", dist[i])


graph = [
    [0, 4, 0, 0, 0, 0],
    [4, 0, 8, 0, 0, 0],
    [0, 8, 0, 7, 2, 4],
    [0, 0, 7, 0, 9, 14],
    [0, 0, 2, 9, 0, 10],
    [0, 0, 4, 14, 10, 0]
]

dijkstra(graph, 0)