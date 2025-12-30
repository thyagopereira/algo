n, m = map(int, input().split())
a = [input() for _ in range(n)]
b = [input() for _ in range(m)]

found = False
for i in range(n - m + 1): 
    for j in range(n - m + 1): 
        is_match = True
        for x in range(m):
            for y in range(m):
                if a[i + x][j + y] != b[x][y]: 
                    is_match = False
                    break
            if not is_match:
                break
        if is_match:
            found = True

if found:
    print("Yes")
else:
    print("No")
