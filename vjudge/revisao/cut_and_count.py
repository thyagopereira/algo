n = int(input())
s = input()

max_len = 0
for i in range(len(s)):
    x = set(s[:i])
    y = set(s[i:])

    max_len = max(max_len,len(x & y))

print(max_len)
