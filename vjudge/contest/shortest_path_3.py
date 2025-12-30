import heapq

def dijkstra_com_peso_de_vertices(n, grafo, A):
    dist = [float('inf')] * n
    dist[0] = A[0]
    heap = [(A[0], 0)]

    while heap:
        custo_atual, u = heapq.heappop(heap)
        if custo_atual > dist[u]:
            continue

        for v, b in grafo[u]:
            custo = custo_atual + b + A[v]
            if custo < dist[v]:
                dist[v] = custo
                heapq.heappush(heap, (custo, v))

    return dist

n, m = map(int, input().split())
A = list(map(int, input().split()))

grafo = [[] for _ in range(n)]

for _ in range(m):
    u, v, b = map(int, input().split())
    u -= 1
    v -= 1
    grafo[u].append((v, b))
    grafo[v].append((u, b))

distancias = dijkstra_com_peso_de_vertices(n, grafo, A)
print(' '.join(str(distancias[i]) for i in range(1, n)))
