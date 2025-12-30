import heapq

t = int(input())

for _ in range(t):
    n = int(input())
    cards = [int(i) for i in str(input()).split()]
    
    max_heap = []
    total_power = 0
    
    for card in cards:
        if card > 0: heapq.heappush(max_heap, -card)
        elif max_heap: total_power -= heapq.heappop(max_heap)
    
    print(total_power)

