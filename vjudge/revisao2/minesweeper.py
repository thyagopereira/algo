
def count_bomb(i, j, grid):
    dirs = [(-1, -1), (-1, 0), (-1, 1),( 0, -1),( 0, 1),
            ( 1, -1), ( 1, 0), ( 1, 1)]
    count = 0
    for dx, dy in dirs:
        ni, nj = i + dx, j + dy
        if 0 <= ni < h and 0 <= nj < w and grid[ni][nj] == '#':
            count += 1
    return count

h, w = map(int, input().split())
grid = [input() for _ in range(h)]
result = []

for i in range(h):
    row = ''
    for j in range(w):
        if grid[i][j] == '#':
            row += '#'
        else:
            row += str(count_bomb(i, j, grid))
    result.append(row)

for line in result:
    print(line)