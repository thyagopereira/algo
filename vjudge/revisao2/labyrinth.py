from collections import deque

n, m = map(int, input().split())
grid = []
start = end = None

for i in range(n):
    row = list(input().strip())
    grid.append(row)
    for j in range(m):
        if row[j] == 'A':
            start = (i, j)
        elif row[j] == 'B':
            end = (i, j)

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
mov = ['U', 'D', 'L', 'R']

visited = [[False]*m for _ in range(n)]
parent = [[None]*m for _ in range(n)]
direction = [[None]*m for _ in range(n)]

q = deque()
x0, y0 = start
visited[x0][y0] = True
q.append((x0, y0))
found = False

while q:
    x, y = q.popleft()

    if (x, y) == end:
        found = True
        break

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]

        if 0 <= nx < n and 0 <= ny < m:
            if not visited[nx][ny] and grid[nx][ny] != '#':
                visited[nx][ny] = True
                parent[nx][ny] = (x, y)
                direction[nx][ny] = mov[i]
                q.append((nx, ny))

if found:
    path = []
    x, y = end
    while (x, y) != start:
        path.append(direction[x][y])
        x, y = parent[x][y]
    path.reverse()
    print("YES")
    print(len(path))
    print(''.join(path))
else:
    print("NO")
