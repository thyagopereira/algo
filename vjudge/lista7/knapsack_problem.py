S, N = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]

dp = [0] * (S + 1)

for peso, valor in items:
    for i in range(S, peso - 1, -1):
        dp[i] = max(dp[i], dp[i - peso] + valor)

print(max(dp))
