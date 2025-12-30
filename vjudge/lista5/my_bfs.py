from collections import deque
import math

def bfs(no, lista_adjacencia):
    q = deque()
    visitados = len(lista_adjacencia) * [False] # Armazena os vértices visitados.
    distancia = len(lista_adjacencia) * [math.inf] # Armazena a distancia de cada vertice ao start

    q.append(no)
    visitados[no] = True
    distancia[no] = 0

    while len(q) != 0:
        top = q.popleft()
        
        for a in lista_adjacencia[top]:
            if not visitados[a]:
                visitados[a] = True
                distancia[a] = distancia[top] + 1 # Distancia é igual a distancia pro topo + 1
                q.append(a)

    return distancia