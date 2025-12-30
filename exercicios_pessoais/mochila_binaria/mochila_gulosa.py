def print_knapsack_result(chosen_items, total_weight, total_value):
    print("Itens escolhidos:")
    for w, v in chosen_items:
        print(f"  - Peso: {w}, Valor: {v}")
    print(f"Peso total: {total_weight}")
    print(f"Valor total: {total_value}")


# N, L  = map(int, input().split())
# w = list(map(int, input().split()))
# v = list(map(int, input().split()))

# ENTRADA FIXA de teste.
N = 4
L = 8
w = [1, 5, 3, 4]
v = [15, 10, 9, 5]

itens  = list(zip(w, v))
itens.sort(key= lambda x: x[1])

value = weight = 0
chosed_itens = []

while(weight < L and len(itens) > 0):

    item = itens.pop()
    if weight + item[0] <= L:
        chosed_itens.append(item)
        value += item[1]
        weight += item[0]

print_knapsack_result(chosed_itens, weight, value)
assert sorted(chosed_itens) == sorted([(1, 15), (5, 10)])
assert weight == 6
assert value == 25