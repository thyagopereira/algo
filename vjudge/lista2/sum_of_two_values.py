n, x = map(int, input().split())
a = list(map(int, input().split()))

indexed = [(val, i + 1) for i, val in enumerate(a)]
indexed.sort()

l, r = 0, n - 1

while l < r:
    soma = indexed[l][0] + indexed[r][0]
    if soma == x:
        print(indexed[l][1], indexed[r][1])
        break
    elif soma < x:
        l += 1
    else:
        r -= 1
else:
    print("IMPOSSIBLE")





