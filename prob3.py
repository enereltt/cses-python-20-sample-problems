MOD = 10**9 + 7

# Read input
n, x = map(int, input().split())
coins = list(map(int, input().split()))

# dp[i] = number of ways to make sum i
dp = [0] * (x + 1)
dp[0] = 1  # 1 way to make 0: use no coins

# Go through each sum from 1 to x
for total in range(1, x + 1):
    # Try adding each coin
    for coin in coins:
        if total - coin >= 0:            # only if the coin is not too big
            dp[total] += dp[total - coin]  # add all ways to make (total - coin)
            dp[total] %= MOD             # keep number small

# Print the answer: number of ways to make sum x
print(dp[x])
