import math
n, k = [int(i) for i in str(input()).split()]

divisores = []
for i in range(1, int(math.sqrt(n)) + 1):
    if (n % i) == 0 :
        divisores.append(i)
        if i != math.sqrt(n) :
            divisores.append(n // i)


divisores.sort()

if k > len(divisores): print(-1)
else: print(divisores[k - 1])