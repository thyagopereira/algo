def possible(machines, time, target):

    total = 0
    for m in machines:
        total += (time // m)
        if total >= target:
            return True
        
    return False

n, target = [int(x) for x in input().split()]
machines = [int(x) for x in input().split()]
l, h = 1, max(machines) * target
ans = 0

while (l <= h):
    mid = (l + h) // 2

    if possible(machines, mid, target):
        ans = mid
        h = mid - 1

    else:
        l = mid + 1

print(ans)
