# Read input
n = int(input())

# dp[i] = minimum steps to reduce i to 0
dp = [0] + [float('inf')] * n  # dp[0] = 0, rest = infinity

for i in range(1, n + 1):
    # Check all digits in i
    for digit in str(i):
        d = int(digit)
        if d > 0:
            dp[i] = min(dp[i], dp[i - d] + 1)

# Print minimum steps for n
print(dp[n])
