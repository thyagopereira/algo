n, t = map(int, input().split())
tempos = list(map(int, input().split()))

total = 0
fim_atual = 0

for time in tempos:
    fim = time + t
    if time >= fim_atual:
        total += t
    else:
        total += fim - fim_atual
    fim_atual = fim

print(total)
