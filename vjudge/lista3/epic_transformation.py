from collections import Counter

def tamanho_minimo(t, tests):
    result = []
    for n, arr in tests:
        freq = Counter(arr)
        max_freq = max(freq.values())
        restante = max(n % 2, max_freq - (n - max_freq))
        result.append(restante)

    return result

t = int(input())
tests = []
for _ in range(t):
    n = int(input())
    arr = [int(i) for i in str(input()).split()]
    tests.append((n, arr))


results = tamanho_minimo(t,tests)
[print(a) for a in results]