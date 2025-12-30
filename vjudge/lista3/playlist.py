n = int(input())
musics = [int(i) for i in str(input()).split()]

if len(musics) > 1:
    l, r  = 0, 1
    count = 0
    aux = set()

    aux.add(musics[l])
    while r < len(musics): 
        if musics[r] not in aux:
            aux.add(musics[r])
            count = max(len(aux), count)
            r += 1
        else:
            aux.remove(musics[l])
            l += 1
            
    print(count)
else: 
    print(len(musics))