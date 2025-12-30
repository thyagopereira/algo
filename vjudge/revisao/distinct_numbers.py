n = int(input())
numbers = [ int(i) for i in str(input()).split()]
numbers.sort()

ans = 0
for i in range(1, n):
    if numbers[i] != numbers[i - 1]:
        ans += 1

print(ans + 1)