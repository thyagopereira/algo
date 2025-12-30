MOD = 10**9 + 7

n, x = map(int, input().split())
moedas = list(map(int, input().split()))
moedas = [m for m in moedas if m <= x]

dp = [0] * (x + 1)
dp[0] = 1

for i in range(1, x + 1):
    for m in moedas:
        if i >= m:
            dp[i] = (dp[i] + dp[i - m]) % MOD

print(dp[x])



