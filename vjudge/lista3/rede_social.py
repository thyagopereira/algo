from collections import deque

n, k = [int(i) for i in str(input()).split()]
mensagens = [ int (i) for i in str(input()).split()]

aux = set()
screen = deque()

for m in mensagens:
    if m not in aux:
        if (len(aux)) == k:
            removed = screen.pop()
            aux.remove(removed)
        
        screen.appendleft(m)
        aux.add(m)

print(len(screen))
print(*screen)
