t = int(input())

while t > 0:
    n = int(input())
    x, y = 1, n - 1

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            x = max(x, max(i, n // i))
            y = n - x
    
    print(x, y)
    t -= 1


