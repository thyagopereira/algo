from itertools import permutations

n, m = map(int, input().split())
grafo = [[] for _ in range(n + 1)]

for _ in range(m):
    a, b = map(int, input().split())
    grafo[a].append(b)
    grafo[b].append(a)

vertices = list(range(2, n + 1))
total = 0

for perm in permutations(vertices):
    caminho = [1] + list(perm)

    valido = True
    for i in range(n - 1):
        u = caminho[i]
        v = caminho[i + 1]
        if v not in grafo[u]:
            valido = False
            break

    if valido:
        total += 1

print(total)
