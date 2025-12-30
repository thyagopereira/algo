n, q = [ int(i) for i in str(input()).split()]
matrix = [int(i) for i in str(input()).split()]

soma = sum(matrix)
for j in range(q):    
    op, va = [int(i) for i in str(input()).split()]
    i =  va -1
    if op == 1:
        if 1 - matrix[i] == 0:
            soma -= 1
        elif 1 - matrix[i] == 1:
            soma += 1

        matrix[i] = 1 - matrix[i]
    else:
        if va > soma: 
            print("0")
        else:
            print("1")
