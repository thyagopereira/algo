t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    g = 10**(c - 1)
    x = g * 10**(a - c)
    y = g * (10**(b - c) + 1)
    print(x, y)