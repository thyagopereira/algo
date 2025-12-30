number, target = [int(x) for x in input().split()]
path = []

while target >= number:
    path.append(target)
    if target == number:
        print("YES")
        print(len(path))
        print(*reversed(path))
        exit()
    elif target % 10 == 1:
        target //= 10
    elif target % 2 == 0:
        target //= 2
    else:
        break

print("NO")


