MOD = 10**9 + 7

n = int(input())
total = n * (n + 1) // 2

if total % 2 != 0:
    print(0)
else:
    target = total // 2
    dp = [0] * (target + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for s in range(target, i - 1, -1):
            dp[s] = (dp[s] + dp[s - i]) % MOD

    inv2 = pow(2, MOD - 2, MOD)
    print((dp[target] * inv2) % MOD)
