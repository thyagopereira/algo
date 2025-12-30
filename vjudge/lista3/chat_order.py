n = int(input())
stack  = []

while (n > 0):
    stack.append(str(input()))
    n -= 1

aux = set()
answer = []
while (len(stack) > 0):
    last = stack.pop()
    if last not in aux:
        aux.add(last)
        answer.append(last)

[print(a) for a in answer ]
