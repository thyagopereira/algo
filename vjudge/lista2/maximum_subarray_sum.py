n = int(input())
lista = [int(i) for i in str(input()).split()]

maxSum = lista[0]
curSum = 0

for num in lista: 
    if curSum < 0:
        curSum = 0
    curSum += num
    maxSum = max(curSum, maxSum)

print(maxSum)
