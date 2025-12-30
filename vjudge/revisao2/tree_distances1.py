from collections import deque

def bfs(start, adj, n):
    dist = [-1] * (n + 1)
    dist[start] = 0
    fila = deque([start])
    while fila:
        atual = fila.popleft()
        for vizinho in adj[atual]:
            if dist[vizinho] == -1:
                dist[vizinho] = dist[atual] + 1
                fila.append(vizinho)
    return dist

n = int(input())
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    adj[a].append(b)
    adj[b].append(a)

dist0 = bfs(1, adj, n)
A = max(enumerate(dist0), key=lambda x: x[1])[0]

distA = bfs(A, adj, n)
B = max(enumerate(distA), key=lambda x: x[1])[0]

distB = bfs(B, adj, n)
resposta = [max(distA[i], distB[i]) for i in range(1, n + 1)]
print(*resposta)
