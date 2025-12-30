n, q = [ int(i) for i in str(input()).split()]
seq = sorted([ int(i) for i in str(input()).split()])

min_diff = seq[-1]
for i in range(q + 1):
    diff = seq[i + n - q - 1]  - seq[i]
    min_diff = min(diff, min_diff)

print(min_diff)