from Graph import AdjacencyList
from Graph import AdjacencyMatrix
from PriorityQueue import Array2PQ
from PriorityQueue import MinHeap2PQ

# A
# Suppose the input graph G = (V, E) is stored in an adjacency matrix and we
# use an array for the priority queue.
def Dijkstra_A(graph, start):
    dist = [float('inf')] * graph.vertex_number
    dist[start] = 0
    pq = Array2PQ()
    visited = [False] * graph.vertex_number

    pq.push((0, start))

    while not pq.isEmpty():
        d, cur = pq.pop()
        if visited[cur]:
            continue
        visited[cur] = True

        for i in range(graph.vertex_number):
            if graph.matrix[cur][i] != float('inf') and not visited[i]:
                if dist[i] > d + graph.matrix[cur][i]:
                    dist[i] = d + graph.matrix[cur][i]
                    pq.push((dist[i], i))

    return dist

# B
# Suppose the input graph G = (V, E) is stored in an array of adjacency lists and
# we use a minimizing heap for the priority queue.
def Dijkstra_B(graph, start):
    dist = [float('inf')] * graph.vertex_number
    dist[start] = 0
    pq = MinHeap2PQ()
    visited = [False] * graph.vertex_number

    pq.push((0, start))

    while not pq.isEmpty():
        d, cur = pq.pop()
        if visited[cur]:
            continue
        visited[cur] = True

        for neighbor, weight in graph.matrix[cur]:  # 这里的 matrix 实际上是邻接表
            if not visited[neighbor] and dist[neighbor] > d + weight:
                dist[neighbor] = d + weight
                pq.push((dist[neighbor], neighbor))

    return dist