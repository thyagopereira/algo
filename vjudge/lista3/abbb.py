t = int(input())

while (t > 0):
    s = str(input())
    
    stack = []
    for c in s:
        if len(stack) == 0: stack.append(c)
        elif c == 'B' and (stack[-1] == 'A' or stack[-1] == "B"): stack.pop()
        else : stack.append(c)
    t -= 1

    print(len(stack))