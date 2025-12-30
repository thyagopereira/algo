n = int(input())
arr = list(map(int, input().split()))

coins = 0
pos = 0

while pos < n:
    if arr[pos] == 0:
        next_pos = pos + 1
        max_power = 0

        while next_pos < n and arr[next_pos] > 0:
            max_power = max(max_power, arr[next_pos])
            next_pos += 1

        coins += 1
        pos = next_pos
        if max_power == 2:
            pos += 1
    else:
        next_pos = pos + 1
        while next_pos < n and arr[next_pos] > 0:
            next_pos += 1
        coins += 1
        pos = next_pos + 1

print(coins)

