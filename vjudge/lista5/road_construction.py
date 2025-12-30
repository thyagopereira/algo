def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]  # compressão de caminho dupla
        x = parent[x]
    return x

def union(x, y):
    global components, max_size
    x_root = find(x)
    y_root = find(y)

    if x_root == y_root:
        return

    if size[x_root] < size[y_root]:
        x_root, y_root = y_root, x_root

    parent[y_root] = x_root
    size[x_root] += size[y_root]

    components -= 1
    if size[x_root] > max_size:
        max_size = size[x_root]

n, m = map(int, input().split())
parent = [i for i in range(n + 1)]
size = [1] * (n + 1)

components = n
max_size = 1
for _ in range(m):
    a, b = map(int, input().split())
    union(a, b)
    print(components, max_size)
