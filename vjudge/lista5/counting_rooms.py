import sys
from collections import deque

sys.setrecursionlimit(10**6)

def is_valid(x, y, n, m, vis):
    return 0 <= x < n and 0 <= y < m and not vis[x][y]

def bfs(i, j, n, m, vis, moves):
    queue = deque([(i, j)])
    vis[i][j] = True
    while queue:
        x, y = queue.popleft()
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny, n, m, vis):
                vis[nx][ny] = True
                queue.append((nx, ny))

def connected_components(n, m, vis):
    rooms = 0
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for i in range(n):
        for j in range(m):
            if not vis[i][j]:
                bfs(i, j, n, m, vis, moves)
                rooms += 1
    
    return rooms

n, m = map(int, input().split())
vis = [[False] * m for _ in range(n)]

for i in range(n):
    row = input().strip()
    for j in range(m):
        if row[j] == '#':
            vis[i][j] = True

print(connected_components(n, m, vis))
