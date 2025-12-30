from bisect import bisect_right

def accSum(lista):
    acc = [0] * len(lista)
    acc[0] = lista[0]
    for i in range(1, len(lista)):
        acc[i] = acc[i - 1] + lista[i]
    return acc


t = int(input())
for _ in range(t):
    n, q = map(int, input().split())
    stairs = list(map(int, input().split()))
    steps = list(map(int, input().split()))

    prefix = accSum(stairs)
    results = []

    for step in steps:
        idx = bisect_right(stairs, step) - 1
        if idx >= 0:
            results.append(prefix[idx])
        else:
            results.append(0)

    print(' '.join(map(str, results)))
