from collections import deque
from bisect import bisect_right

t = int(input())
results = []

for _ in range(t):
    n, q = map(int, input().split())
    a = list(map(int, input().split()))

    max_value = max(a)
    max_index = a.index(max_value) + 1

    dq = deque(range(1, n + 1))
    ans = [[] for _ in range(n + 1)]

    x = dq.popleft()

    for i in range(1, n + 1):
        if a[x - 1] > a[dq[0] - 1]:
            ans[x].append(i)
            dq.append(dq.popleft())
        else:
            ans[dq[0]].append(i)
            dq.append(x)
            x = dq.popleft()

        if len(ans[x]) >= n:
            break

    for _ in range(q):
        j, k = map(int, input().split())

        idx = bisect_right(ans[j], k)

        if k <= n:
            results.append(idx)
        else:
            if j == max_index:
                results.append(idx + (k - n))
            else:
                results.append(idx)

print("\n".join(map(str, results)))