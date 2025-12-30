def print_knapsack_result(chosen_items, total_weight, total_value):
    print("Itens escolhidos:")
    for w, v in chosen_items:
        print(f"  - Peso: {w}, Valor: {v}")
    print(f"Peso total: {total_weight}")
    print(f"Valor total: {total_value}")

def mochila(i, curr_weight, curr_val, curr_itens):
    global best_weight, best_val, best_itens, L , w, v

    if curr_weight > L :
        return
    
    if i == len(w):
        if curr_val > best_val:
            best_val = curr_val
            best_weight = curr_weight
            best_itens = curr_itens[:]
        
        return

    mochila(i + 1, 
            curr_weight + w[i],
            curr_val + v[i],
            curr_itens + [(w[i], v[i])])
    
    mochila(i + 1, curr_weight, curr_val, curr_itens)

N = 4
L = 8  # map(int, input().split())

w = [1, 5, 3, 4] # lista(map(int, input().split()))
v = [15, 10, 9, 5] # list(map(int, input().split()))

best_weight = best_val = 0
best_itens = []

mochila(0, 0, 0, [])
print_knapsack_result(best_itens, best_weight, best_val)

assert sorted(best_itens) == sorted([(1, 15), (3, 9), (4, 5)])
assert best_weight == 8
assert best_val == 29