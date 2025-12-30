def get_area(hist):
    answer = 0
    n = len(hist)
    
    for i in range(n):
        aux = hist[i]
        
        j = i + 1
        while j < n and hist[j] >= hist[i]:
            aux += hist[i]
            j += 1
        
        answer = max(answer, aux)
    
    return answer

while True: 
    entrada  = [int(i) for i in str(input()).split()]
    n = entrada[0]
    
    if n == 0:
        break
    else:
        
        hist = entrada[1:]
        print(get_area(hist))
