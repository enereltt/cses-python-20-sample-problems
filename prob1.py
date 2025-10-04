n = int(input())

dp = [0] * (n + 1)
dp[0] = 1   # base: 1 way to make sum 0

for i in range(1, n + 1):
    for k in range(1, 7):       # dice can be 1..6
        if i - k >= 0:
            dp[i] += dp[i - k]

print(dp[n])

