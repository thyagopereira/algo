from collections import defaultdict

def dfs(u, p):
    visitado[u] = True
    for v in grafo[u]:
        if v == p:
            continue
        if visitado[v]:
            caminho = []
            atual = u
            while atual != v:
                caminho.append(atual)
                atual = pai[atual]
            caminho.append(v)
            caminho.append(u)
            if len(caminho) >= 4:
                ciclo.extend(caminho[::-1])
                return True
        else:
            pai[v] = u
            if dfs(v, u):
                return True
    return False

n, m = map(int, input().split())
grafo = defaultdict(list)

for _ in range(m):
    a, b = map(int, input().split())
    grafo[a].append(b)
    grafo[b].append(a)

visitado = [False] * (n + 1)
pai = [0] * (n + 1)
ciclo = []

achou = False
for i in range(1, n + 1):
    if not visitado[i]:
        if dfs(i, -1):
            achou = True
            break

if not achou:
    print("IMPOSSÍVEL")
else:
    print(len(ciclo))
    print(*ciclo)
