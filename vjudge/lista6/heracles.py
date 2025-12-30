t = int(input())

for _ in range(t):
    n = int(input())
    weights = list(map(int, input().split()))
    degree = [0] * n
    
    for _ in range(n - 1):
        u, v = map(int, input().split())
        degree[u - 1] += 1
        degree[v - 1] += 1

    total = sum(weights)
    result = [total]

    extra_values = []
    for i in range(n):
        for _ in range(degree[i] - 1):
            extra_values.append(weights[i])

    extra_values.sort(reverse=True)

    for i in range(n - 2):
        total += extra_values[i]
        result.append(total)

    print(' '.join(map(str, result)))
