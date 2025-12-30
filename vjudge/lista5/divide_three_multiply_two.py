n = int(input())
x = list(map(int, input().split()))

s = set(x)
mp = {num: (-1, -1) for num in x}

for num in x:
    m, k = num, num * 3
    
    if k in s:
        mp[m], mp[k] = (k, mp[m][1]), (mp[k][0], m)
    elif m % 2 == 0 and (k := m // 2) in s:
        mp[m], mp[k] = (k, mp[m][1]), (mp[k][0], m)

k = next(num for num in x if mp[num][0] == -1)

while k != -1:
    print(k, end=' ')
    k = mp[k][1]