def accSum(lista):
    accsum = []
    for i in range(0, len(lista)):
        if i > 0: accsum.append(accsum[i - 1] + lista[i])
        else: accsum.append(lista[i])

    return accsum

n, q = [ int(i) for i in str(input()).split()]
array = [int(i) for i in str(input()).split()]
accsum = accSum(array)

while (q > 0):
    a, b =  [ int(i) for i in str(input()).split()]
    print(accsum[b - 1] - accsum[a - 1] + array[a - 1])
    q -= 1