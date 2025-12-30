def count_abc(str, i):
    s = 0
    for i in range(max(0, i-2), min(len(str) - 2, i+1)):
        if str[i] == "A" and str[i + 1] == "B" and str[i + 2] == "C":
            s += 1
    return s

n, q = [ int(i) for i in str(input()).split()]
inp = [c for c in input()]
count = sum(1 for i in range(n - 2) if inp[i : i+3] == ["A", "B", "C"])

for j in range(q): 
    i, v = [i for i in str(input()).split()]
    i = int(i) - 1

    
    count -= count_abc(inp, i)
    inp[i] = v
    count += count_abc(inp, i)
    print(count)