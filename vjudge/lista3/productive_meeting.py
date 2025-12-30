from collections import Counter
from heapq import heappop, heappush

def solve():
    n = int(input())
    sociability = list(map(int, input().split()))
    heap = []
    for i in range(n):
        if sociability[i] > 0:
            heappush(heap, (-sociability[i], i + 1))
    conversations = []
    while len(heap) > 1:
        top1 = heappop(heap)
        top2 = heappop(heap)
        conversations.append((top1[1], top2[1]))
        if top1[0] + 1 < 0:
            heappush(heap, (top1[0] + 1, top1[1]))
        if top2[0] + 1 < 0:
            heappush(heap, (top2[0] + 1, top2[1]))
    print(len(conversations))
    for x, y in conversations:
        print(x, y)

t = int(input())
for _ in range(t):
    solve()
