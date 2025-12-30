N = int(input())
k = 0
while (1 << (k + 1)) <= N:
    k += 1

print(k)