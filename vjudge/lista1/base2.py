bits = [ int(x) for x in str(input()).split() ]

result = 0
for i in range(0, len(bits)):
    result += bits[i] * (2 ** i)

print(result)