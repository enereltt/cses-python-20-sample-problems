MOD = 10**9 + 7

# Read input
n, x = map(int, input().split())
coins = list(map(int, input().split()))

# dp[i] = number of ways to make sum i
dp = [0] * (x + 1)
dp[0] = 1  # 1 way to make sum 0: use no coins

# Loop through each coin
for coin in coins:
    for total in range(coin, x + 1):
        dp[total] += dp[total - coin]  # add ways to make remaining sum
        dp[total] %= MOD                # keep number small

# Print number of ways to make sum x
print(dp[x])
