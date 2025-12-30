import math

def dehasing(r):
    R = r - 1
    for x in range(1, int(math.isqrt(R)) + 1):
        if R % x == 0:
            q = R // x
            y = (q - x - 1) // 2
            if (q - x - 1) % 2 == 0 and y > 0:
                return x, y
            x2 = q
            q2 = x
            y2 = (q2 - x2 - 1) // 2
            if (q2 - x2 - 1) % 2 == 0 and y2 > 0:
                return x2, y2
    return "NO"

r = int(input())
res = dehasing(r)
if res == "NO":
    print("NO")
else:
    print(res[0], res[1])
