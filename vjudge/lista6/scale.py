t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    grid = [input().strip() for _ in range(n)]

    new_n = n // k
    reduced = []

    for i in range(0, n, k):
        row = ''
        for j in range(0, n, k):
            row += grid[i][j]
        reduced.append(row)

    for r in reduced:
        print(r)
