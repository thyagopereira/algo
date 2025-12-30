from collections import deque
import math

def bfs(no, lista_adjacencia):
    q = deque()
    distancia = len(lista_adjacencia) * [-1] # Armazena a distancia de cada vertice ao start

    q.append(no)
    distancia[no] = 0

    while len(q) != 0:
        top = q.popleft()
        
        for a in lista_adjacencia[top]:
            distancia[a] = distancia[top] + 1 # Distancia é igual a distancia pro topo + 1
            q.append(a)

    return distancia


def dfs(no, lista_adjacencia):
    

# node é um conjunto chave valor - ( v, [conexões] )
v, a = [int(x) for x in input().split()]
graph = [[] for _ in range(v + 1)] # Lista de adjacencia

for _ in range(a):
    a, b = [int(x) for x in input().split()]
    graph[a].append(b)

distancias = bfs(1, graph)
print(distancias)

