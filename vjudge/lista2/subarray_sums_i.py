n, target = [ int(i) for i in str(input()).split()]
values  = [int(i) for i in str(input()).split()]

l , r = 0, 0
aux, total = 0, 0

while(r < n):
    
    aux += values[r]
    while l <= r and aux > target :
        aux -= values[l]
        l += 1
    
    if aux == target:
        total += 1
        aux -= values[l]
        l += 1
    
    r += 1
    
print(total)