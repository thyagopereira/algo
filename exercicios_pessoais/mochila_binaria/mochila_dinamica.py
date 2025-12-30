def print_knapsack_result(chosen_items, total_weight, total_value):
    print("Itens escolhidos:")
    for w, v in chosen_items:
        print(f"  - Peso: {w}, Valor: {v}")
    print(f"Peso total: {total_weight}")
    print(f"Valor total: {total_value}")

N = 4
L = 8  # map(int, input().split())
w = [1, 5, 3, 4] # lista(map(int, input().split()))
v = [15, 10, 9, 5] # list(map(int, input().split()))

dp = [ [0 for _ in range(L + 1) ] for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(L + 1):
        if w[i - 1] <= j:
            dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i -1]] + v[i - 1])
        else:
            dp [i][j] = dp[i -1][j]


j = L
chosed_items = []
for i in range(N, 0 , -1):
    if dp[i][j] != dp[i - 1][j]:
        chosed_items.append((w[i -1], v[i -1]))
        j -= w[i -1]

total_weight = sum(item[0] for item in chosed_items)
total_value = sum(item[1] for item in chosed_items)

print_knapsack_result(chosed_items, total_weight, total_value)

assert sorted(chosed_items) == sorted([(1, 15), (3, 9), (4, 5)])
assert total_weight == 8
assert total_value == 29