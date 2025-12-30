def generateNickname(full_names):
    nickname = ""
    for name in full_names:
        nickname += name[0]

    return nickname

n = int(input())
aux = {}
while(n > 0):
    entrada = [ i for i in str(input()).split()]
    q, full_names = entrada[0], entrada[1:]

    nickname =  generateNickname(full_names)
    if nickname not in aux:
        aux[nickname] = 1
    else:
        aux[nickname] += 1

    n -= 1

count = 0  
for n in aux:
    if aux[n] == 1: count += 1

print(count)