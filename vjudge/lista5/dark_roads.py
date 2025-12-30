import heapq

def prim(n, adj):
    visited = [False] * n
    min_heap = []
    visited[0] = True
    mst_cost = 0
    count = 1

    for v, w in adj[0]:
        heapq.heappush(min_heap, (w, v))

    while min_heap and count < n:
        w, u = heapq.heappop(min_heap)
        if visited[u]:
            continue
        visited[u] = True
        mst_cost += w
        count += 1
        for v, cost in adj[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (cost, v))

    return mst_cost


while True:
    m, n = map(int, input().split())
    if m == 0 and n == 0:
        break

    adj = [[] for _ in range(m)]
    total_cost = 0

    for _ in range(n):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))
        adj[v].append((u, w))
        total_cost += w

    mst_cost = prim(m, adj)
    print(total_cost - mst_cost)

