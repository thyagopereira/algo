import heapq

def dijkstra(n, adj, start):
    dist = [float('inf')] * n
    dist[start] = 0

    pq = [(0, start)]
    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        if curr_dist > dist[curr_node]:
            continue

        for v, w in adj[curr_node]:
            if dist[curr_node] + w < dist[v]:
                dist[v] = dist[curr_node] + w
                heapq.heappush(pq, (dist[v], v))

    return dist



graph = {
    0: [(1, 2), (2, 4)],
    1: [(0, 2), (3, 7)],
    2: [(0, 4), (4, 1)],
    3: [(1, 7), (4, 2)],
    4: [(2, 1), (3, 2)]
}

n = 5
start = 0
distances = dijkstra(n, graph, start)
assert distances == [0, 2, 4, 7, 5], f"Resultado incorreto: {distances}"